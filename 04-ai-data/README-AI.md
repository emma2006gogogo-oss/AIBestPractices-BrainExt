# 04-ai-data — AI 专用数据层（严禁人工修改）

本目录所有数据文件均由 `python3 00-governance/scripts/build_ai_layer.py` 自动编译生成，仅供 AI Agent 快速检索、降低 Token 消耗与执行图谱穿透，**严禁手工编辑**（VitePress 已通过 `srcExclude` 自动排除本目录）。

## 四级渐进式读取协议

1. **领域极速启动**：先读 `memory/domain-packs/<domain>.pack.md`（约 500–800 Tokens）。
2. **L0 全局路由**：读取 `index/manifest.json` 锁定目标 `slug`，或运行 `python3 00-governance/scripts/kb_query.py search "<query>"`。
3. **L1 导航定位**：运行 `kb_query.py digest <slug>`（源自 `digests/digests.jsonl`），提取 `key_takeaways` 与带精确行号的 `section_map`。
4. **L2 切片 + 图谱穿透 + L3 按行回源**：
   - 语义切片：`chunks/chunks.jsonl`（结合 `vectors/bm25-index.json` 与 `vectors/chunk-hashes.json`）。
   - 有向图谱：`graph/nodes.jsonl` 与 `graph/edges.jsonl`（支持 `DERIVED_FROM` / `VALIDATED_BY` / `IMPLEMENTS` / `SUPERSEDES` / `CONFLICTS_WITH` / `RELATES_TO`）。
   - 长期记忆：`memory/anti-patterns.jsonl` 与 `memory/open-questions.jsonl`。
   - 仅在需要完整模板或核对细节时，按 `section_map` 提供的起止行号读取原始 Markdown 局部片段。
