---
id: playbook-data-analysis
title: 工作域 Playbook：可复现数据分析与指标归因
layer: curated-knowledge
doc_type: domain-playbook
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - data-analysis
tools:
  - claude-code
  - codex
  - antigravity
models:
  - claude
  - gpt-and-codex
  - gemini
tags:
  - playbook
  - data-analysis
  - reproducibility
  - duckdb
summary: 确立“严禁大模型心算统计量”铁律：由 Claude Code（主力）/ Codex 编写本地可复现 Python/DuckDB 脚本计算统计检验与图表，再由 Antigravity 生成可视化洞察与归因。
derived_from:
  - raw-anthropic-claude-code-guide
  - raw-openai-codex-and-reasoning-guide
implements:
  - checklist-experiment-rigor
---

# 工作域 Playbook：可复现数据分析与指标归因

## 核心结论

- **零心算铁律**：严禁让大模型通过文本推理直接估算均值、方差、分位数、相关系数或 p-value；所有数字必须由本地 Python / DuckDB / SQL 脚本实际运行输出。
- **脚本主力 + 可视化归因**：**Claude Code（主力） / Codex** 负责编写可复现的清洗、统计检验与图表生成脚本；**Google Antigravity** 负责结合图表与日志做异常点归因，并在 Artifacts / `generative_ui` 中呈现结论。

## 标准分析流（EDA → Hypothesis → Verification）

1. **数据体检与 Schema 探测（Claude Code）**：
   - 先写只读探查脚本检查行数、缺失率、时间戳连续性、重复主键与极端离群值，禁止直接按“理想 Schema”假设分析。
2. **可复现统计与可视化脚本（Claude Code / Codex）**：
   - 用 `pandas` / `polars` / `duckdb` + `scipy` 输出明确口径的分组统计、置信区间与显著性检验，并将图表中关键数值同时打印到 stdout。
3. **多维度归因与反事实检查（Antigravity）**：
   - 核查辛普森悖论、样本选择偏差、幸存者偏差与时间窗泄漏；结合图表截图做直观异常归因。

## 反模式与避坑

- 直接把 500 行 CSV 粘贴进聊天框让模型“总结趋势并计算同比增长率”（极易出现计算错误和行对齐幻觉）。
- 只报告平均值而不检查中位数、P95/P99 与样本量。
