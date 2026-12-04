---
name: kb-steward
description: Maintain and curate AIBestPractices-BrainExt — capture quick notes into 00-inbox, promote or revise curated guides with valid frontmatter and WikiLinks, deprecate outdated practices into 99-deprecated, audit stale entries, generate project AGENTS.md configs, and run validate_kb.py + build_ai_layer.py.
id: skill-kb-steward
title: Skill：AIBestPractices-BrainExt 知识库管家
layer: reusable-assets
doc_type: skill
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
  - codex
models:
  - claude
  - gemini
tags:
  - skill
  - governance
  - maintenance
summary: 知识库日常维护专用 Skill，覆盖口述记入 Inbox、提炼晋升、过期废弃、为新项目生成定制 AGENTS.md 及重编 04-ai-data。
derived_from:
  - constitution
  - sop-intake-and-curation
  - sop-deprecation-and-review
---

# Skill: AIBestPractices-BrainExt 知识库管家 (`kb-steward`)

## 核心结论

- **改库必走闭环**：任何对 `01-raw-sources/`、`02-curated-knowledge/`、`03-reusable-assets/` 的增删改，收尾前**必须**执行 `validate_kb.py` 与 `build_ai_layer.py`。
- **绝对不手改 `04-ai-data/`**：AI 数据层所有 JSON/JSONL/BM25/Pack 文件全部由脚本确定性编译生成。

## 五大高频指令流

### 1. 口述快速记入 Inbox
1. 将用户口述的踩坑或灵感按 `[YYYY-MM-DD] [工具/领域] 现象 -> 解法` 写入 `02-curated-knowledge/00-inbox/quick-notes.md`。
2. 如涉及工具重大特性拐点，同步追加一行到 `02-curated-knowledge/00-inbox/changelog-radar.md`。

### 2. 归档并精炼 Inbox 条目
1. 先运行 `python3 00-governance/scripts/kb_query.py search "<主题>"` 确认已有文档是否已覆盖，优先更新已有文档而非制造碎片新文件。
2. 如需新建文档：严格使用全局唯一小写 `kebab-case` 文件名，对照 `00-governance/templates/` 补全 YAML Frontmatter、`## 核心结论` 与 `## 反模式与避坑`。
3. 涉及官方原则或论文结论时，先确保 `01-raw-sources/` 有只读溯源卡，再用 `derived_from` 关联。

### 3. 废弃旧经验（废弃不删除）
1. 将过时文档移入 `02-curated-knowledge/99-deprecated/`。
2. 修改 Frontmatter：`doc_type: deprecated`、`status: deprecated`，并必填 `superseded_by` 与 `deprecation_reason`。
3. 在替代新文档的 `supersedes` 中双向登记该旧 Slug。

### 4. 过期巡检（>90 天）
1. 运行 `python3 00-governance/scripts/kb_query.py stale --days 90`。
2. 逐条核对是否仍适用：有效则刷新 `last_verified`，过时则触发第 3 步废弃流。

### 5. 为外部新项目生成定制 `AGENTS.md` / `CLAUDE.md`
1. 询问或识别目标项目所属工作域（工程编码 / 科研实验 / 深度写作）。
2. 读取对应模板（[[template-coding-agents-md|工程编码模板]]、[[template-research-agents-md|科研模板]] 或 [[template-writing-agents-md|写作模板]]）并加载对应领域的 `04-ai-data/memory/domain-packs/<domain>.pack.md`，裁剪生成高信噪比配置文件。

## 收尾校验命令

```bash
python3 00-governance/scripts/validate_kb.py
python3 00-governance/scripts/build_ai_layer.py
python3 00-governance/scripts/build_ai_layer.py --check
```
