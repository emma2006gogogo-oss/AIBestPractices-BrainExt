"""Compile Layer 4 (04-ai-data/) deterministic indices, graph, BM25, and domain packs.

Pure Python 3 standard library only.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from kb_common import (
    AI_DATA_DIR,
    REPO_ROOT,
    DocRecord,
    ensure_list,
    estimate_tokens,
    extract_wikilinks,
    iter_kb_docs,
    load_taxonomy,
    sha256_text,
    tokenize,
)

RELATION_EDGE_MAP = (
    ("derived_from", "DERIVED_FROM"),
    ("validated_by", "VALIDATED_BY"),
    ("implements", "IMPLEMENTS"),
    ("supersedes", "SUPERSEDES"),
    ("conflicts_with", "CONFLICTS_WITH"),
)

DOMAIN_TITLES = {
    "software-engineering": "软件研发 / 工程编码 (Software Engineering)",
    "paper-learning": "科技论文学习 (Paper Learning)",
    "scientific-research": "科学研究：芯片与 AI 算法 (Scientific Research)",
    "product-design": "产品设计 (Product Design)",
    "research-and-writing": "深度调研写作 (Research & Writing)",
    "data-analysis": "数据分析 (Data Analysis)",
}


def extract_bullets_under_heading(doc: DocRecord, candidate_headings: tuple[str, ...]) -> list[str]:
    items: list[str] = []
    for sec in doc.sections:
        if any(h in sec.heading for h in candidate_headings):
            for raw_line in sec.text.splitlines()[1:]:
                stripped = raw_line.strip()
                if stripped.startswith("- ") or stripped.startswith("* "):
                    clean = re.sub(r"^[-*]\s+(?:\[\s*[xX ]?\s*\]\s*)?", "", stripped).strip()
                    if clean:
                        items.append(clean)
    return items


def split_section_into_chunks(doc: DocRecord, sec_text: str, breadcrumb: str, start_line: int, end_line: int) -> list[dict[str, Any]]:
    """Split a section into 200-450 token self-contained chunks preserving code fences."""
    max_tokens = 420
    if estimate_tokens(sec_text) <= max_tokens:
        return [
            {
                "breadcrumb": breadcrumb,
                "start_line": start_line,
                "end_line": end_line,
                "text": sec_text,
            }
        ]

    lines = sec_text.splitlines()
    subchunks: list[dict[str, Any]] = []
    buf: list[str] = []
    buf_start = start_line
    in_fence = False

    for offset, line in enumerate(lines):
        curr_line = start_line + offset
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        buf.append(line)

        is_blank = line.strip() == ""
        cur_text = "\n".join(buf).strip()
        if not in_fence and is_blank and estimate_tokens(cur_text) >= 240:
            subchunks.append(
                {
                    "breadcrumb": breadcrumb,
                    "start_line": buf_start,
                    "end_line": curr_line,
                    "text": cur_text,
                }
            )
            buf = []
            buf_start = curr_line + 1

    if buf:
        tail_text = "\n".join(buf).strip()
        if tail_text:
            if subchunks and estimate_tokens(tail_text) < 70:
                subchunks[-1]["text"] = subchunks[-1]["text"] + "\n\n" + tail_text
                subchunks[-1]["end_line"] = end_line
            else:
                subchunks.append(
                    {
                        "breadcrumb": breadcrumb,
                        "start_line": buf_start,
                        "end_line": end_line,
                        "text": tail_text,
                    }
                )
    return subchunks


def build_artifacts() -> dict[Path, str]:
    taxonomy = load_taxonomy()
    domains = ensure_list(taxonomy.get("domains"))
    tools = ensure_list(taxonomy.get("tools"))
    models = ensure_list(taxonomy.get("model_families"))
    docs = iter_kb_docs(include_governance=True, include_readmes=False)
    known_slugs = {d.slug for d in docs}

    manifest_docs: list[dict[str, Any]] = []
    digest_lines: list[str] = []
    chunk_records: list[dict[str, Any]] = []
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    edge_keys: set[tuple[str, str, str]] = set()
    anti_patterns: list[dict[str, Any]] = []
    open_questions: list[dict[str, Any]] = []

    def add_edge(src: str, dst: str, etype: str, detail: str = "") -> None:
        key = (src, dst, etype)
        if key not in edge_keys:
            edge_keys.add(key)
            rec = {"source": src, "target": dst, "type": etype}
            if detail:
                rec["detail"] = detail
            edges.append(rec)

    # Hub nodes for domains, tools, models
    for d in domains:
        nodes.append({"id": f"domain:{d}", "type": "domain", "label": DOMAIN_TITLES.get(d, d)})
    for t in tools:
        nodes.append({"id": f"tool:{t}", "type": "tool", "label": t})
    for m in models:
        nodes.append({"id": f"model:{m}", "type": "model", "label": m})

    for doc in docs:
        fm = doc.frontmatter
        status = str(fm.get("status", "experimental"))
        layer = str(fm.get("layer", "curated-knowledge"))
        doc_type = str(fm.get("doc_type", "tool-guide"))
        confidence = str(fm.get("confidence", "medium"))
        last_verified = str(fm.get("last_verified", ""))
        doc_domains = ensure_list(fm.get("domains"))
        doc_tools = ensure_list(fm.get("tools"))
        doc_models = ensure_list(fm.get("models"))
        doc_tags = ensure_list(fm.get("tags"))
        summary = str(fm.get("summary", ""))
        title = str(fm.get("title") or fm.get("name") or doc.slug)

        manifest_docs.append(
            {
                "id": doc.slug,
                "slug": doc.slug,
                "path": doc.rel_path,
                "title": title,
                "layer": layer,
                "doc_type": doc_type,
                "status": status,
                "confidence": confidence,
                "last_verified": last_verified,
                "domains": doc_domains,
                "tools": doc_tools,
                "models": doc_models,
                "tags": doc_tags,
                "trigger_summary": summary,
                "approx_tokens": doc.approx_tokens,
            }
        )

        key_takeaways = extract_bullets_under_heading(doc, ("核心结论", "TL;DR"))
        if not key_takeaways and summary:
            key_takeaways = [summary]

        section_map = [
            {
                "heading": sec.heading,
                "level": sec.level,
                "start_line": sec.start_line,
                "end_line": sec.end_line,
                "approx_tokens": sec.approx_tokens,
            }
            for sec in doc.sections
        ]
        digest_lines.append(
            json.dumps(
                {
                    "id": doc.slug,
                    "slug": doc.slug,
                    "path": doc.rel_path,
                    "title": title,
                    "status": status,
                    "summary": summary,
                    "key_takeaways": key_takeaways[:6],
                    "section_map": section_map,
                },
                ensure_ascii=False,
            )
        )

        # Build L2 chunks
        chunk_idx = 0
        for sec in doc.sections:
            parts = split_section_into_chunks(
                doc, sec.text, sec.breadcrumb, sec.start_line, sec.end_line
            )
            for part in parts:
                chunk_idx += 1
                chunk_id = f"{doc.slug}#c{chunk_idx:02d}"
                chunk_text = f"[{title} > {part['breadcrumb']}]\n{part['text']}"
                chunk_records.append(
                    {
                        "chunk_id": chunk_id,
                        "doc_id": doc.slug,
                        "slug": doc.slug,
                        "path": doc.rel_path,
                        "title": title,
                        "layer": layer,
                        "doc_type": doc_type,
                        "status": status,
                        "domains": doc_domains,
                        "tools": doc_tools,
                        "models": doc_models,
                        "breadcrumb": part["breadcrumb"],
                        "start_line": part["start_line"],
                        "end_line": part["end_line"],
                        "approx_tokens": estimate_tokens(chunk_text),
                        "sha256": sha256_text(chunk_text),
                        "text": chunk_text,
                    }
                )

        # Graph node
        nodes.append(
            {
                "id": doc.slug,
                "type": "doc",
                "label": title,
                "layer": layer,
                "doc_type": doc_type,
                "status": status,
                "path": doc.rel_path,
            }
        )

        strong_targets: set[str] = set()
        for fm_key, etype in RELATION_EDGE_MAP:
            for target in ensure_list(fm.get(fm_key)):
                if target in known_slugs:
                    add_edge(doc.slug, target, etype)
                    strong_targets.add(target)

        for target in ensure_list(fm.get("superseded_by")):
            if target in known_slugs:
                add_edge(target, doc.slug, "SUPERSEDES", detail="via superseded_by")
                strong_targets.add(target)

        for target in extract_wikilinks(doc.body):
            if target in known_slugs and target != doc.slug and target not in strong_targets:
                add_edge(doc.slug, target, "RELATES_TO")

        # Harvest anti-patterns & open questions
        for idx_ap, ap in enumerate(extract_bullets_under_heading(doc, ("反模式", "避坑")), start=1):
            anti_patterns.append(
                {
                    "id": f"{doc.slug}#ap{idx_ap}",
                    "source_doc": doc.slug,
                    "status": status,
                    "domains": doc_domains,
                    "tools": doc_tools,
                    "pattern": ap,
                }
            )
        for idx_oq, oq in enumerate(extract_bullets_under_heading(doc, ("待验证问题",)), start=1):
            open_questions.append(
                {
                    "id": f"{doc.slug}#oq{idx_oq}",
                    "source_doc": doc.slug,
                    "status": status,
                    "domains": doc_domains,
                    "question": oq,
                }
            )

    for edge in edges:
        if edge["type"] == "CONFLICTS_WITH":
            open_questions.append(
                {
                    "id": f"conflict:{edge['source']}->{edge['target']}",
                    "source_doc": edge["source"],
                    "status": "open-conflict",
                    "domains": [],
                    "question": f"Resolve documented strategy conflict between {edge['source']} and {edge['target']}.",
                }
            )

    # BM25 index & incremental chunk hashes
    chunk_hashes: dict[str, Any] = {}
    doc_freq: Counter[str] = Counter()
    bm25_docs: dict[str, Any] = {}
    total_len = 0

    for ch in chunk_records:
        cid = ch["chunk_id"]
        chunk_hashes[cid] = {
            "sha256": ch["sha256"],
            "doc_id": ch["doc_id"],
            "status": ch["status"],
        }
        toks = tokenize(f"{ch['title']} {ch['breadcrumb']} {' '.join(ch['tools'])} {' '.join(ch['domains'])} {ch['text']}")
        tf = Counter(toks)
        total_len += len(toks)
        for tok in tf.keys():
            doc_freq[tok] += 1
        bm25_docs[cid] = {
            "len": len(toks),
            "tf": dict(sorted(tf.items())),
        }

    avgdl = round(total_len / max(1, len(chunk_records)), 4)

    outputs: dict[Path, str] = {}
    outputs[AI_DATA_DIR / "index" / "manifest.json"] = (
        json.dumps(
            {
                "schema_version": "2.1",
                "doc_count": len(manifest_docs),
                "documents": manifest_docs,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
    outputs[AI_DATA_DIR / "digests" / "digests.jsonl"] = "\n".join(digest_lines) + ("\n" if digest_lines else "")
    outputs[AI_DATA_DIR / "chunks" / "chunks.jsonl"] = (
        "\n".join(json.dumps(c, ensure_ascii=False) for c in chunk_records) + ("\n" if chunk_records else "")
    )
    outputs[AI_DATA_DIR / "graph" / "nodes.jsonl"] = (
        "\n".join(json.dumps(n, ensure_ascii=False) for n in nodes) + ("\n" if nodes else "")
    )
    outputs[AI_DATA_DIR / "graph" / "edges.jsonl"] = (
        "\n".join(json.dumps(e, ensure_ascii=False) for e in edges) + ("\n" if edges else "")
    )
    outputs[AI_DATA_DIR / "vectors" / "chunk-hashes.json"] = (
        json.dumps({"chunk_count": len(chunk_hashes), "chunks": chunk_hashes}, ensure_ascii=False, indent=2) + "\n"
    )
    outputs[AI_DATA_DIR / "vectors" / "bm25-index.json"] = (
        json.dumps(
            {
                "schema_version": "2.1",
                "num_chunks": len(chunk_records),
                "avgdl": avgdl,
                "doc_freq": dict(sorted(doc_freq.items())),
                "chunks": bm25_docs,
            },
            ensure_ascii=False,
        )
        + "\n"
    )
    outputs[AI_DATA_DIR / "memory" / "anti-patterns.jsonl"] = (
        "\n".join(json.dumps(a, ensure_ascii=False) for a in anti_patterns) + ("\n" if anti_patterns else "")
    )
    outputs[AI_DATA_DIR / "memory" / "open-questions.jsonl"] = (
        "\n".join(json.dumps(q, ensure_ascii=False) for q in open_questions) + ("\n" if open_questions else "")
    )

    # Generate 6 compact domain memory packs (~450-800 tokens each)
    digest_by_slug = {json.loads(line)["slug"]: json.loads(line) for line in digest_lines}
    for dom in domains:
        dom_docs = [
            m
            for m in manifest_docs
            if dom in m["domains"] and m["status"] != "deprecated" and m["layer"] != "governance"
        ]
        playbooks = [d for d in dom_docs if d["doc_type"] == "domain-playbook"]
        tools_and_models = sorted(
            [
                d
                for d in dom_docs
                if d["doc_type"] in ("tool-guide", "model-card", "routing-matrix", "case-study")
            ],
            key=lambda d: (len(d["domains"]), 0 if d["status"] == "proven" else 1, d["slug"]),
        )
        assets = sorted(
            [d for d in dom_docs if d["layer"] == "reusable-assets"],
            key=lambda d: (len(d["domains"]), d["slug"]),
        )
        raws = sorted(
            [d for d in dom_docs if d["layer"] == "raw-sources"],
            key=lambda d: (len(d["domains"]), d["slug"]),
        )
        doc_by_slug = {m["slug"]: m for m in manifest_docs}
        dom_aps = sorted(
            [
                ap
                for ap in anti_patterns
                if dom in ap["domains"]
                and ap["status"] in ("proven", "experimental")
                and doc_by_slug.get(ap["source_doc"], {}).get("layer") != "governance"
                and doc_by_slug.get(ap["source_doc"], {}).get("doc_type") != "inbox"
            ],
            key=lambda ap: (
                0 if doc_by_slug.get(ap["source_doc"], {}).get("doc_type") == "domain-playbook" else 1,
                len(ap["domains"]),
                ap["source_doc"],
            ),
        )

        lines: list[str] = [
            f"# Domain Memory Pack: {DOMAIN_TITLES.get(dom, dom)}",
            "",
            f"> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: {dom}`",
            "",
        ]

        if playbooks:
            pb = playbooks[0]
            pb_digest = digest_by_slug.get(pb["slug"], {})
            lines.append(f"## 核心 Playbook：`{pb['slug']}` (`{pb['path']}`)")
            lines.append(f"- **定位**：{pb['trigger_summary']}")
            for tk in pb_digest.get("key_takeaways", [])[:4]:
                lines.append(f"- {tk}")
            lines.append("")

        if tools_and_models:
            lines.append("## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）")
            for item in tools_and_models[:6]:
                lines.append(f"- `{item['slug']}` ({item['status']}, `{item['path']}`): {item['trigger_summary']}")
            lines.append("")

        if assets:
            lines.append("## 可直接调用资产 (`03-reusable-assets/`)")
            for item in assets[:5]:
                lines.append(f"- `{item['slug']}` (`{item['path']}`): {item['trigger_summary']}")
            lines.append("")

        if raws:
            lines.append("## 权威溯源锚点 (`01-raw-sources/`)")
            for item in raws[:3]:
                lines.append(f"- `{item['slug']}` (`{item['path']}`)")
            lines.append("")

        if dom_aps:
            lines.append("## 高频避坑铁律")
            for ap in dom_aps[:5]:
                lines.append(f"- [{ap['source_doc']}] {ap['pattern']}")
            lines.append("")

        outputs[AI_DATA_DIR / "memory" / "domain-packs" / f"{dom}.pack.md"] = "\n".join(lines).rstrip() + "\n"

    return outputs


def write_or_check(outputs: dict[Path, str], check_only: bool) -> int:
    drifted: list[str] = []
    updated = 0
    for target_path, content in sorted(outputs.items()):
        rel = target_path.relative_to(REPO_ROOT).as_posix()
        existing = target_path.read_text(encoding="utf-8") if target_path.exists() else None
        if existing != content:
            if check_only:
                drifted.append(rel)
            else:
                target_path.parent.mkdir(parents=True, exist_ok=True)
                target_path.write_text(content, encoding="utf-8")
                updated += 1

    if check_only:
        if drifted:
            print("AI data layer is OUT OF DATE. Drifted files:")
            for rel in drifted:
                print(f"  - {rel}")
            print("Run: python3 00-governance/scripts/build_ai_layer.py")
            return 1
        print(f"AI data layer check PASSED ({len(outputs)} artifacts up to date).")
        return 0

    print(f"Compiled {len(outputs)} AI data artifacts ({updated} updated).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Build or check 04-ai-data/ artifacts.")
    parser.add_argument("--check", action="store_true", help="Verify generated artifacts match disk without writing")
    parser.add_argument("--embed", action="store_true", help="Optional hook for dense vector generation")
    args = parser.parse_args()

    outputs = build_artifacts()
    rc = write_or_check(outputs, check_only=args.check)
    if args.embed and not args.check:
        endpoint = os.environ.get("EMBEDDING_API_URL", "").strip()
        if not endpoint:
            print("INFO: --embed requested, but EMBEDDING_API_URL is not set. Using deterministic BM25 + SHA-256 chunk hashes.")
        else:
            print(f"INFO: EMBEDDING_API_URL={endpoint} detected; dense vector plug-in hook ready for external embedding sync.")
    return rc


if __name__ == "__main__":
    sys.exit(main())
