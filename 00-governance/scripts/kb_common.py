"""Shared utilities for AIBestPractices-BrainExt governance and AI data compilation.

Pure Python 3 standard library only (no PyYAML or third-party dependencies).
"""

from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parents[2]
TAXONOMY_PATH = REPO_ROOT / "00-governance" / "taxonomy.yaml"
AI_DATA_DIR = REPO_ROOT / "04-ai-data"

CONTENT_ROOTS = (
    "01-raw-sources",
    "02-curated-knowledge",
    "03-reusable-assets",
)

EXEMPT_FILENAMES = {
    "README.md",
    "LICENSE",
    "AGENTS.md",
    "CLAUDE.md",
    "SKILL.md",
    "README-AI.md",
}

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
WIKILINK_RE = re.compile(r"\[\[([^\]|#]+)(?:#([^\]|]+))?(?:\|([^\]]+))?\]\]")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
CJK_CHAR_RE = re.compile(r"[\u4e00-\u9fff\u3400-\u4dbf]")
TOKEN_SEGMENT_RE = re.compile(r"[a-z0-9_+-]+|[\u4e00-\u9fff\u3400-\u4dbf]+")


@dataclass
class SectionInfo:
    heading: str
    level: int
    breadcrumb: str
    start_line: int
    end_line: int
    approx_tokens: int
    text: str


@dataclass
class DocRecord:
    path: Path
    rel_path: str
    slug: str
    is_readme: bool
    is_skill: bool
    frontmatter: dict[str, Any] = field(default_factory=dict)
    body: str = ""
    lines: list[str] = field(default_factory=list)
    body_start_line: int = 1
    sections: list[SectionInfo] = field(default_factory=list)
    approx_tokens: int = 0


def _strip_quotes(val: str) -> str:
    val = val.strip()
    if len(val) >= 2 and ((val[0] == '"' and val[-1] == '"') or (val[0] == "'" and val[-1] == "'")):
        return val[1:-1]
    return val


def _parse_scalar(val: str) -> Any:
    raw = val.strip()
    if not raw:
        return ""
    if raw.startswith("[") and raw.endswith("]"):
        inner = raw[1:-1].strip()
        if not inner:
            return []
        return [_strip_quotes(item) for item in inner.split(",") if item.strip()]
    unquoted = _strip_quotes(raw)
    if raw == unquoted:
        if raw.lower() == "true":
            return True
        if raw.lower() == "false":
            return False
        if raw.isdigit():
            return int(raw)
    return unquoted


def parse_simple_yaml(yaml_text: str) -> dict[str, Any]:
    """Parse a clean subset of YAML (scalars, inline lists, and block lists)."""
    data: dict[str, Any] = {}
    current_key: str | None = None

    for raw_line in yaml_text.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        indent = len(raw_line) - len(raw_line.lstrip(" "))
        stripped = raw_line.strip()

        if indent > 0 and stripped.startswith("- ") and current_key is not None:
            if not isinstance(data.get(current_key), list):
                data[current_key] = []
            data[current_key].append(_strip_quotes(stripped[2:].strip()))
            continue

        if ":" in stripped and not stripped.startswith("- "):
            key, val = stripped.split(":", 1)
            key = key.strip()
            val = val.strip()
            current_key = key
            if val == "":
                data[key] = []
            else:
                data[key] = _parse_scalar(val)
    return data


def parse_frontmatter(text: str) -> tuple[dict[str, Any], str, int]:
    """Extract YAML frontmatter, body text, and 1-based body start line."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, text, 1

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break

    if end_idx is None:
        return {}, text, 1

    fm_text = "\n".join(lines[1:end_idx])
    metadata = parse_simple_yaml(fm_text)
    body_lines = lines[end_idx + 1 :]
    body = "\n".join(body_lines)
    return metadata, body, end_idx + 2


def load_taxonomy(path: Path = TAXONOMY_PATH) -> dict[str, Any]:
    return parse_simple_yaml(path.read_text(encoding="utf-8"))


def estimate_tokens(text: str) -> int:
    """Estimate token count with CJK awareness."""
    if not text:
        return 0
    cjk_count = len(CJK_CHAR_RE.findall(text))
    non_cjk_text = CJK_CHAR_RE.sub(" ", text)
    non_cjk_words = len(non_cjk_text.split())
    return max(1, int(cjk_count * 0.75 + non_cjk_words * 1.3))


def tokenize(text: str) -> list[str]:
    """Tokenize mixed English and Chinese text for BM25 indexing and search."""
    lowered = text.lower()
    tokens: list[str] = []
    for seg in TOKEN_SEGMENT_RE.findall(lowered):
        if CJK_CHAR_RE.match(seg):
            if len(seg) == 1:
                tokens.append(seg)
            else:
                for i in range(len(seg) - 1):
                    tokens.append(seg[i : i + 2])
                if len(seg) <= 4:
                    tokens.append(seg)
        else:
            if len(seg) >= 2 or seg.isdigit():
                tokens.append(seg)
    return tokens


def strip_code_spans_and_fences(text: str) -> str:
    """Return text with fenced code blocks and inline code spans removed."""
    kept_lines: list[str] = []
    in_fence = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        cleaned = re.sub(r"`[^`]*`", "", line)
        kept_lines.append(cleaned)
    return "\n".join(kept_lines)


def extract_wikilinks(body: str) -> list[str]:
    """Extract unique target slugs from [[slug]] / [[slug|alias]] outside code."""
    cleaned = strip_code_spans_and_fences(body)
    targets: list[str] = []
    seen: set[str] = set()
    for match in WIKILINK_RE.finditer(cleaned):
        slug = match.group(1).strip()
        if slug and slug not in seen:
            seen.add(slug)
            targets.append(slug)
    return targets


def extract_sections(all_lines: list[str], body_start_line: int, doc_title: str) -> list[SectionInfo]:
    """Split markdown body into heading-scoped sections with exact 1-based line numbers."""
    headings: list[tuple[int, int, str]] = []
    in_fence = False
    for line_no in range(body_start_line, len(all_lines) + 1):
        line = all_lines[line_no - 1]
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        m = HEADING_RE.match(line)
        if m:
            level = len(m.group(1))
            title = m.group(2).strip()
            headings.append((line_no, level, title))

    if not headings:
        body_text = "\n".join(all_lines[body_start_line - 1 :]).strip()
        return [
            SectionInfo(
                heading=doc_title,
                level=1,
                breadcrumb=doc_title,
                start_line=body_start_line,
                end_line=max(body_start_line, len(all_lines)),
                approx_tokens=estimate_tokens(body_text),
                text=body_text,
            )
        ]

    sections: list[SectionInfo] = []
    stack: list[tuple[int, str]] = []
    total_lines = len(all_lines)

    for idx, (start_ln, level, heading_title) in enumerate(headings):
        end_ln = headings[idx + 1][0] - 1 if idx + 1 < len(headings) else total_lines
        while stack and stack[-1][0] >= level:
            stack.pop()
        stack.append((level, heading_title))
        breadcrumb = " > ".join(item[1] for item in stack)
        sec_text = "\n".join(all_lines[start_ln - 1 : end_ln]).strip()
        sections.append(
            SectionInfo(
                heading=heading_title,
                level=level,
                breadcrumb=breadcrumb,
                start_line=start_ln,
                end_line=end_ln,
                approx_tokens=estimate_tokens(sec_text),
                text=sec_text,
            )
        )
    return sections


def iter_kb_docs(
    repo_root: Path = REPO_ROOT,
    include_governance: bool = True,
    include_readmes: bool = False,
) -> list[DocRecord]:
    """Collect knowledge base markdown files in deterministic sorted order."""
    paths: list[Path] = []
    for root_name in CONTENT_ROOTS:
        root_dir = repo_root / root_name
        if root_dir.exists():
            paths.extend(root_dir.rglob("*.md"))

    if include_governance:
        gov_dir = repo_root / "00-governance"
        if gov_dir.exists():
            for md_file in gov_dir.glob("*.md"):
                if md_file.name == "README.md" and not include_readmes:
                    continue
                paths.append(md_file)
        sops_dir = gov_dir / "sops"
        if sops_dir.exists():
            paths.extend(sops_dir.rglob("*.md"))

    records: list[DocRecord] = []
    for p in sorted(set(paths), key=lambda x: x.relative_to(repo_root).as_posix()):
        rel_path = p.relative_to(repo_root).as_posix()
        is_readme = p.name == "README.md"
        if is_readme and not include_readmes:
            continue
        is_skill = p.name == "SKILL.md"
        if is_skill:
            slug = f"skill-{p.parent.name}"
        elif is_readme:
            slug = f"readme-{p.parent.name}"
        else:
            slug = p.stem

        raw_text = p.read_text(encoding="utf-8")
        all_lines = raw_text.splitlines()
        fm, body, body_start_line = parse_frontmatter(raw_text)
        title = str(fm.get("title") or fm.get("name") or slug)
        sections = extract_sections(all_lines, body_start_line, title)
        records.append(
            DocRecord(
                path=p,
                rel_path=rel_path,
                slug=slug,
                is_readme=is_readme,
                is_skill=is_skill,
                frontmatter=fm,
                body=body,
                lines=all_lines,
                body_start_line=body_start_line,
                sections=sections,
                approx_tokens=estimate_tokens(body),
            )
        )
    return records


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def ensure_list(value: Any) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    if isinstance(value, str) and value.strip():
        return [value.strip()]
    return []
