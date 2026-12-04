---
id: sop-intake-and-curation
title: SOP：日常随手记入库与知识精炼流程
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
  - inbox
  - curation
summary: 规范如何将日常灵感从 00-inbox 快速收集并提炼晋升为结构化的 proven 文档及可执行资产。
---

# SOP：日常随手记入库与知识精炼流程

## 核心结论

- **先落袋后分类**：日常踩坑第一时间记录到 [[quick-notes|随手记收件箱]] 或 [[changelog-radar|特性雷达]]，避免打断主线工作。
- **双轨对照来源**：凡涉及官方特性或论文结论，必须先在 `01-raw-sources/` 建立只读溯源卡，再用 `derived_from` 向上挂载。
- **改完必编译**：任何晋升或修订操作完成后，必须运行 `validate_kb.py` 与 `build_ai_layer.py` 同步刷新 `04-ai-data/`。

## 标准操作步骤

1. **零摩擦收集（Draft）**：在 `02-curated-knowledge/00-inbox/quick-notes.md` 写入“场景 + 现象 + 临时解法 + 日期”。
2. **周度提炼（Experimental）**：使用 `[[skill-kb-steward|知识库管家 Skill]]` 将 Inbox 条目拆解并合入对应工具、模型或 Playbook 文档；若新开独立文档，使用全局唯一小写 `kebab-case` 命名。
3. **实战验证晋升（Proven）**：经过 >= 2 次真实任务验证后，将 `status` 提升为 `proven`，更新 `last_verified` 并补充 `## 反模式与避坑`。
4. **资产化提取（Implements）**：将高频使用的规则或提示词沉淀到 `03-reusable-assets/`，在 Playbook 中通过 `implements` 关联。
5. **校验与编译**：执行 `python3 00-governance/scripts/validate_kb.py && python3 00-governance/scripts/build_ai_layer.py`。

## 反模式与避坑

- 直接将未经验证的一句话随手记标记为 `proven`，污染 AI 默认检索池。
- 把官方原文整段复制进个人心得并混改，破坏 `01-raw-sources/` 的只读锚点契约。
