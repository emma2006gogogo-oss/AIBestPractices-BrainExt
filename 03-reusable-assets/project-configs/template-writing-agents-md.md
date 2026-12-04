---
id: template-writing-agents-md
title: 项目配置模板：深度调研与长文写作仓库（AGENTS.md）
layer: reusable-assets
doc_type: project-config
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - research-and-writing
tools:
  - antigravity
  - grok
  - notebooklm
tags:
  - template
  - research-and-writing
  - citations
summary: 面向长篇行业/技术研报与综述写作仓库的 AGENTS.md 模板，约束信源目录隔离、长上下文全量引用与去 AI 腔风格要求。
derived_from:
  - raw-google-antigravity-and-gemini-guide
---

# 项目配置模板：深度调研与长文写作仓库

## 核心结论

- **原始资料（`sources/`）与成稿（`drafts/`）物理分离**：确保任何论断都能回溯到一手信源、日期与原始数据。

## 可复用 `AGENTS.md` 模板

```markdown
# AGENTS.md (Research & Long-Form Writing)

## 1. Directory Contract
- `sources/`: Immutable primary reports, paper cards, and dated Grok/web intelligence notes.
- `drafts/`: Outlines, consensus/conflict matrices, and iterative article drafts.
- `published/`: Final reviewed pieces.

## 2. Writing & Citation Rules
- Prefer Google Antigravity full-context loading of `sources/` over fragmented chunk guessing.
- Every quantitative claim, benchmark number, or quote MUST cite a dated primary source from `sources/` or `citation-checker`.
- Strip generic AI filler phrases ("总而言之", "值得注意的是", "不仅如此", "赋能") before finalizing.
```
