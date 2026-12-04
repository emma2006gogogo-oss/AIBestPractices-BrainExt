"""Local progressive-disclosure query CLI for AIBestPractices-BrainExt.

Supports L0/L1/L2 hybrid BM25 search, typed graph traversal, section line lookup,
domain memory pack loading, and staleness inspection. Pure Python 3 stdlib only.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import math
import sys
from collections import Counter
from pathlib import Path
from typing import Any

from kb_common import AI_DATA_DIR, load_taxonomy, tokenize


def _load_json(path: Path) -> Any:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run `python3 00-governance/scripts/build_ai_layer.py` first."
        )
    return json.loads(path.read_text(encoding="utf-8"))


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        raise FileNotFoundError(
            f"Missing {path}. Run `python3 00-governance/scripts/build_ai_layer.py` first."
        )
    rows: list[dict[str, Any]] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def cmd_search(args: argparse.Namespace) -> int:
    chunks = _load_jsonl(AI_DATA_DIR / "chunks" / "chunks.jsonl")
    bm25 = _load_json(AI_DATA_DIR / "vectors" / "bm25-index.json")

    allowed_statuses = (
        {s.strip() for s in args.status.split(",") if s.strip()} if args.status else None
    )
    q_tokens = tokenize(args.query)
    if not q_tokens:
        print("Empty query after tokenization.", file=sys.stderr)
        return 1

    num_chunks = max(1, bm25["num_chunks"])
    avgdl = max(1.0, float(bm25["avgdl"]))
    doc_freq: dict[str, int] = bm25["doc_freq"]
    chunk_stats: dict[str, Any] = bm25["chunks"]

    k1 = 1.5
    b = 0.75
    scored: list[tuple[float, dict[str, Any]]] = []

    for ch in chunks:
        status = ch["status"]
        if not args.include_deprecated and status == "deprecated":
            continue
        if allowed_statuses and status not in allowed_statuses:
            continue
        if args.domain and args.domain not in ch["domains"]:
            continue
        if args.tool and args.tool not in ch["tools"]:
            continue
        if args.model and args.model not in ch["models"]:
            continue
        if args.layer and args.layer != ch["layer"]:
            continue

        stat = chunk_stats.get(ch["chunk_id"], {})
        dl = max(1, int(stat.get("len", 1)))
        tf_map: dict[str, int] = stat.get("tf", {})

        score = 0.0
        for qt in set(q_tokens):
            tf = tf_map.get(qt, 0)
            if tf <= 0:
                continue
            df = doc_freq.get(qt, 0)
            idf = math.log((num_chunks - df + 0.5) / (df + 0.5) + 1.0)
            denom = tf + k1 * (1.0 - b + b * (dl / avgdl))
            score += idf * ((tf * (k1 + 1.0)) / denom)

        if score <= 0:
            continue

        # Subtle status boost so proven guidance ranks above experimental/draft
        if status == "proven":
            score *= 1.15
        elif status == "stale":
            score *= 0.85

        scored.append((round(score, 4), ch))

    scored.sort(key=lambda item: item[0], reverse=True)
    top_results = scored[: args.top_k]

    if args.json:
        payload = [
            {
                "score": sc,
                "chunk_id": ch["chunk_id"],
                "slug": ch["slug"],
                "status": ch["status"],
                "path": ch["path"],
                "start_line": ch["start_line"],
                "end_line": ch["end_line"],
                "breadcrumb": ch["breadcrumb"],
                "snippet": ch["text"][:320],
            }
            for sc, ch in top_results
        ]
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    if not top_results:
        print(f"No matching chunks found for query: {args.query}")
        return 0

    print(f"Top {len(top_results)} results for: {args.query}")
    for rank, (sc, ch) in enumerate(top_results, start=1):
        preview = " ".join(ch["text"].splitlines()[1:4]).strip()
        if len(preview) > 180:
            preview = preview[:177] + "..."
        print(
            f"\n[{rank}] score={sc} | {ch['chunk_id']} ({ch['status']})\n"
            f"    location: {ch['path']}:{ch['start_line']}-{ch['end_line']}\n"
            f"    section : {ch['breadcrumb']}\n"
            f"    preview : {preview}"
        )
    return 0


def cmd_graph(args: argparse.Namespace) -> int:
    nodes = {n["id"]: n for n in _load_jsonl(AI_DATA_DIR / "graph" / "nodes.jsonl")}
    edges = _load_jsonl(AI_DATA_DIR / "graph" / "edges.jsonl")

    if args.slug not in nodes:
        print(f"Slug '{args.slug}' not found in knowledge graph.", file=sys.stderr)
        return 1

    visited: set[str] = {args.slug}
    frontier: set[str] = {args.slug}
    collected: list[dict[str, Any]] = []

    for _ in range(max(1, args.depth)):
        next_frontier: set[str] = set()
        for e in edges:
            if args.edge_type and e["type"] != args.edge_type:
                continue
            matched = False
            if args.direction in ("out", "both") and e["source"] in frontier:
                matched = True
                if e["target"] not in visited:
                    next_frontier.add(e["target"])
            if args.direction in ("in", "both") and e["target"] in frontier:
                matched = True
                if e["source"] not in visited:
                    next_frontier.add(e["source"])
            if matched and e not in collected:
                collected.append(e)
        visited.update(next_frontier)
        frontier = next_frontier
        if not frontier:
            break

    root_node = nodes[args.slug]
    print(f"Graph for `{args.slug}` ({root_node.get('label', '')}, status={root_node.get('status', '')}):")
    if not collected:
        print("  (no matching edges)")
        return 0

    for e in collected:
        src = e["source"]
        dst = e["target"]
        arrow = "-->" if src == args.slug else "<--"
        other = dst if src == args.slug else src
        other_label = nodes.get(other, {}).get("label", other)
        detail = f" ({e['detail']})" if e.get("detail") else ""
        print(f"  {src} --[{e['type']}]--> {dst}  | {other_label}{detail}")
    return 0


def cmd_digest(args: argparse.Namespace) -> int:
    digests = _load_jsonl(AI_DATA_DIR / "digests" / "digests.jsonl")
    match = next((d for d in digests if d["slug"] == args.slug), None)
    if not match:
        print(f"Digest for '{args.slug}' not found.", file=sys.stderr)
        return 1

    print(f"# L1 Digest: {match['title']} (`{match['slug']}`)")
    print(f"Path: {match['path']} | Status: {match['status']}")
    print(f"Summary: {match['summary']}\n")
    print("Key Takeaways:")
    for item in match.get("key_takeaways", []):
        print(f"  - {item}")
    print("\nSection Map (L3 Line-Range Targets):")
    for sec in match.get("section_map", []):
        indent = "  " * max(0, sec["level"] - 1)
        print(
            f"  {indent}- L{sec['start_line']}-L{sec['end_line']} (~{sec['approx_tokens']} tok): {sec['heading']}"
        )
    return 0


def cmd_pack(args: argparse.Namespace) -> int:
    pack_path = AI_DATA_DIR / "memory" / "domain-packs" / f"{args.domain}.pack.md"
    if not pack_path.exists():
        print(f"Domain pack '{args.domain}' not found at {pack_path}.", file=sys.stderr)
        return 1
    print(pack_path.read_text(encoding="utf-8"), end="")
    return 0


def cmd_stale(args: argparse.Namespace) -> int:
    manifest = _load_json(AI_DATA_DIR / "index" / "manifest.json")
    taxonomy = load_taxonomy()
    days = args.days if args.days is not None else int(taxonomy.get("stale_after_days", 90))
    today = dt.date.today()

    stale_items: list[tuple[int, dict[str, Any]]] = []
    for doc in manifest["documents"]:
        if doc["status"] == "deprecated":
            continue
        lv = doc.get("last_verified", "")
        try:
            age = (today - dt.date.fromisoformat(lv)).days
        except ValueError:
            age = 9999
        if doc["status"] == "stale" or age > days:
            stale_items.append((age, doc))

    if not stale_items:
        print(f"No stale documents (threshold={days} days).")
        return 0

    print(f"Found {len(stale_items)} stale document(s) (threshold={days} days):")
    for age, doc in sorted(stale_items, key=lambda x: x[0], reverse=True):
        print(f"  - {doc['slug']} ({doc['status']}, {age}d old, verified={doc['last_verified']}): {doc['path']}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Query AIBestPractices-BrainExt AI data layer.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_search = sub.add_parser("search", help="BM25 + metadata search across L2 semantic chunks")
    p_search.add_argument("query", help="Search keywords (English and/or Chinese)")
    p_search.add_argument("--domain", help="Filter by domain")
    p_search.add_argument("--tool", help="Filter by tool")
    p_search.add_argument("--model", help="Filter by model family")
    p_search.add_argument("--layer", help="Filter by layer")
    p_search.add_argument("--status", help="Comma-separated statuses")
    p_search.add_argument("--include-deprecated", action="store_true", help="Include deprecated docs")
    p_search.add_argument("--top-k", type=int, default=5, help="Max results")
    p_search.add_argument("--json", action="store_true", help="Emit JSON output")
    p_search.set_defaults(func=cmd_search)

    p_graph = sub.add_parser("graph", help="Traverse typed semantic edges around a document slug")
    p_graph.add_argument("slug", help="Document slug")
    p_graph.add_argument("--edge-type", help="Filter by edge type (DERIVED_FROM, IMPLEMENTS, etc.)")
    p_graph.add_argument("--direction", choices=("both", "out", "in"), default="both")
    p_graph.add_argument("--depth", type=int, default=1)
    p_graph.set_defaults(func=cmd_graph)

    p_digest = sub.add_parser("digest", help="Show L1 summary and exact L3 section line map")
    p_digest.add_argument("slug", help="Document slug")
    p_digest.set_defaults(func=cmd_digest)

    p_pack = sub.add_parser("pack", help="Load a high-density domain memory pack")
    p_pack.add_argument("domain", help="Domain slug (e.g. software-engineering, scientific-research)")
    p_pack.set_defaults(func=cmd_pack)

    p_stale = sub.add_parser("stale", help="List documents past verification threshold")
    p_stale.add_argument("--days", type=int, default=None, help="Staleness threshold in days")
    p_stale.set_defaults(func=cmd_stale)

    args = parser.parse_args()
    try:
        return args.func(args)
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
