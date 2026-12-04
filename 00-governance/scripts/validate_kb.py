"""Validate AIBestPractices-BrainExt metadata, unique slugs, WikiLinks, and public-repo hygiene."""

from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

from kb_common import (
    DATE_RE,
    EXEMPT_FILENAMES,
    KEBAB_RE,
    REPO_ROOT,
    ensure_list,
    extract_wikilinks,
    iter_kb_docs,
    load_taxonomy,
)

REQUIRED_COMMON_KEYS = (
    "id",
    "title",
    "layer",
    "doc_type",
    "status",
    "confidence",
    "last_verified",
    "domains",
    "tools",
    "tags",
    "summary",
)

RAW_SOURCE_KEYS = (
    "source_url",
    "publisher",
    "fetched_at",
    "license_note",
)

RELATION_KEYS = (
    "derived_from",
    "validated_by",
    "implements",
    "supersedes",
    "superseded_by",
    "conflicts_with",
)

SECRET_PATTERNS = (
    ("OpenAI/API-key-like token", re.compile(r"\bsk-[A-Za-z0-9]{16,}\b")),
    ("GitHub PAT", re.compile(r"\bghp_[A-Za-z0-9]{20,}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_-]{20,}\b")),
    ("AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("macOS absolute user path", re.compile(r"/Users/[A-Za-z0-9._-]+/")),
    ("Linux absolute user path", re.compile(r"/home/[A-Za-z0-9._-]+/")),
    ("Windows absolute user path", re.compile(r"C:\\\\Users\\\\[A-Za-z0-9._-]+\\\\")),
)

TEXT_EXTENSIONS = {".md", ".py", ".ts", ".mts", ".json", ".yaml", ".yml", ".txt"}


def scan_privacy_and_secrets(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skip_dirs = {".git", "node_modules", "04-ai-data", ".vitepress/cache", ".vitepress/dist"}
    self_rel = "00-governance/scripts/validate_kb.py"

    for path in sorted(repo_root.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(repo_root).as_posix()
        if any(rel == d or rel.startswith(d + "/") for d in skip_dirs):
            continue
        if rel == self_rel:
            continue
        if path.suffix.lower() not in TEXT_EXTENSIONS:
            continue

        try:
            content = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        for line_no, line in enumerate(content.splitlines(), start=1):
            for label, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    errors.append(f"[PRIVACY/SECRET] {rel}:{line_no} matched {label}")
    return errors


def validate_kb(strict_stale: bool = False) -> tuple[list[str], list[str], int]:
    taxonomy = load_taxonomy()
    valid_layers = set(ensure_list(taxonomy.get("layers")))
    valid_doc_types = set(ensure_list(taxonomy.get("doc_types")))
    valid_statuses = set(ensure_list(taxonomy.get("statuses")))
    valid_conf = set(ensure_list(taxonomy.get("confidence_levels")))
    valid_tools = set(ensure_list(taxonomy.get("tools")))
    valid_models = set(ensure_list(taxonomy.get("model_families")))
    valid_domains = set(ensure_list(taxonomy.get("domains")))
    stale_days = int(taxonomy.get("stale_after_days", 90))

    docs = iter_kb_docs(include_governance=True, include_readmes=False)
    all_docs_with_readmes = iter_kb_docs(include_governance=True, include_readmes=True)

    errors: list[str] = []
    warnings: list[str] = []
    slug_to_path: dict[str, str] = {}

    # Pass 1: filename, slug uniqueness, frontmatter schema & enums
    today = dt.date.today()
    for doc in docs:
        if doc.path.name not in EXEMPT_FILENAMES and not KEBAB_RE.match(doc.path.stem):
            errors.append(f"[NAMING] {doc.rel_path}: filename must be lowercase kebab-case")

        if doc.slug in slug_to_path:
            errors.append(
                f"[SLUG] Duplicate slug '{doc.slug}' in {doc.rel_path} and {slug_to_path[doc.slug]}"
            )
        else:
            slug_to_path[doc.slug] = doc.rel_path

        fm = doc.frontmatter
        if not fm:
            errors.append(f"[FRONTMATTER] {doc.rel_path}: missing YAML frontmatter")
            continue

        for key in REQUIRED_COMMON_KEYS:
            if key not in fm or fm[key] in ("", None):
                errors.append(f"[FRONTMATTER] {doc.rel_path}: missing required field '{key}'")

        if fm.get("id") != doc.slug:
            errors.append(
                f"[FRONTMATTER] {doc.rel_path}: id '{fm.get('id')}' must match expected slug '{doc.slug}'"
            )

        if doc.is_skill:
            for skey in ("name", "description"):
                if not fm.get(skey):
                    errors.append(f"[SKILL] {doc.rel_path}: missing required Skill field '{skey}'")

        layer = str(fm.get("layer", ""))
        if layer not in valid_layers:
            errors.append(f"[ENUM] {doc.rel_path}: invalid layer '{layer}'")

        doc_type = str(fm.get("doc_type", ""))
        if doc_type not in valid_doc_types:
            errors.append(f"[ENUM] {doc.rel_path}: invalid doc_type '{doc_type}'")

        status = str(fm.get("status", ""))
        if status not in valid_statuses:
            errors.append(f"[ENUM] {doc.rel_path}: invalid status '{status}'")

        confidence = str(fm.get("confidence", ""))
        if confidence not in valid_conf:
            errors.append(f"[ENUM] {doc.rel_path}: invalid confidence '{confidence}'")

        for dom in ensure_list(fm.get("domains")):
            if dom not in valid_domains:
                errors.append(f"[ENUM] {doc.rel_path}: invalid domain '{dom}'")

        for tool in ensure_list(fm.get("tools")):
            if tool not in valid_tools:
                errors.append(f"[ENUM] {doc.rel_path}: invalid tool '{tool}'")

        for model in ensure_list(fm.get("models")):
            if model not in valid_models:
                errors.append(f"[ENUM] {doc.rel_path}: invalid model '{model}'")

        lv = str(fm.get("last_verified", ""))
        if not DATE_RE.match(lv):
            errors.append(f"[DATE] {doc.rel_path}: last_verified '{lv}' must be YYYY-MM-DD")
        else:
            try:
                lv_date = dt.date.fromisoformat(lv)
                age_days = (today - lv_date).days
                if age_days > stale_days and status != "deprecated":
                    msg = f"[STALE] {doc.rel_path}: last_verified {lv} is {age_days}d old (> {stale_days}d)"
                    if strict_stale:
                        errors.append(msg)
                    else:
                        warnings.append(msg)
            except ValueError:
                errors.append(f"[DATE] {doc.rel_path}: invalid calendar date '{lv}'")

        if doc.rel_path.startswith("01-raw-sources/"):
            for rkey in RAW_SOURCE_KEYS:
                if not fm.get(rkey):
                    errors.append(f"[RAW-SOURCE] {doc.rel_path}: missing required field '{rkey}'")

        if status == "deprecated":
            if not fm.get("deprecation_reason"):
                errors.append(f"[DEPRECATED] {doc.rel_path}: missing 'deprecation_reason'")
            if not ensure_list(fm.get("superseded_by")):
                errors.append(f"[DEPRECATED] {doc.rel_path}: missing 'superseded_by'")
            if "99-deprecated/" not in doc.rel_path:
                errors.append(f"[DEPRECATED] {doc.rel_path}: deprecated doc must live under 99-deprecated/")

    # Pass 2: WikiLinks and frontmatter relation integrity
    known_slugs = set(slug_to_path.keys())
    for doc in all_docs_with_readmes:
        for target in extract_wikilinks(doc.body):
            if target not in known_slugs:
                errors.append(f"[DEAD-WIKILINK] {doc.rel_path}: [[{target}]] does not match any doc slug")

        if not doc.is_readme and doc.frontmatter:
            for rkey in RELATION_KEYS:
                for target in ensure_list(doc.frontmatter.get(rkey)):
                    if target not in known_slugs:
                        errors.append(
                            f"[DEAD-RELATION] {doc.rel_path}: {rkey} target '{target}' does not exist"
                        )

    # Pass 3: Privacy & secret scan
    errors.extend(scan_privacy_and_secrets(REPO_ROOT))
    return errors, warnings, len(docs)


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate AIBestPractices-BrainExt knowledge base.")
    parser.add_argument("--strict-stale", action="store_true", help="Fail if any doc exceeds stale_after_days")
    args = parser.parse_args()

    errors, warnings, doc_count = validate_kb(strict_stale=args.strict_stale)
    print(f"Validated {doc_count} content documents.")
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")

    if errors:
        print(f"Validation FAILED with {len(errors)} error(s) and {len(warnings)} warning(s).")
        return 1
    print(f"Validation PASSED (0 errors, {len(warnings)} warning(s)).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
