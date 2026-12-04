---
id: sop-deprecation-and-review
title: SOP：知识过期巡检与废弃归档流程
layer: governance
doc_type: sop
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - product-design
  - research-and-writing
  - data-analysis
tools:
  - antigravity
  - claude-code
models:
  - claude
  - gemini
tags:
  - sop
  - deprecation
  - lifecycle
summary: 规范如何定期巡检超过 90 天未验证的文档，并将失效实践安全迁移至 99-deprecated 归档区。
---

# SOP：知识过期巡检与废弃归档流程

## 核心结论

- **90 天防腐阈值**：`last_verified` 超过 90 天未复核的文档通过 `kb_query.py stale` 自动标黄预警。
- **废弃不删除**：失效文档保留在 `02-curated-knowledge/99-deprecated/`，使 AI 既能默认过滤过期做法，又能回答“为什么以前的做法不再推荐”。

## 标准操作步骤

1. **运行巡检**：执行 `python3 00-governance/scripts/kb_query.py stale --days 90` 列出过期候选清单。
2. **人工/AI 复核**：
   - 若实践依然有效：更新实测细节并将 `last_verified` 刷新为当前日期。
   - 若部分内容过期：修订相关章节并同步更新 `last_verified`。
   - 若核心范式已被新版工具或模型淘汰：进入第 3 步废弃流程。
3. **执行废弃迁移**：
   - 将文件移动至 `02-curated-knowledge/99-deprecated/`（保持唯一 `id` 与文件名不变，避免既有引用断链，或使用 `deprecated-*` 新 slug 并在原替代文档声明 `supersedes`）。
   - 将 Frontmatter 改为 `doc_type: deprecated`、`status: deprecated`。
   - 必填 `superseded_by: [<new-slug>]` 与 `deprecation_reason: "..."`。
4. **重编索引**：运行 `validate_kb.py` 与 `build_ai_layer.py`，确认 `kb_query.py search` 默认不再召回该废弃条目。

## 反模式与避坑

- 直接 `rm` 删除旧经验文件，导致其他文档的 `[[WikiLinks]]` 变成死链且丢失反面教训历史。
- 在废弃文档中不填 `superseded_by`，导致后继者或 AI 找不到替代方案。
