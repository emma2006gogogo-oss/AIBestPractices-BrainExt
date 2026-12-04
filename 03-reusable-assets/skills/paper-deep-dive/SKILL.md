---
name: paper-deep-dive
description: Execute the 4-stage AI-assisted paper study workflow — Grok live X author threads & reproduction pitfalls, NotebookLM source-grounded synthesis & audio guide, Antigravity Scientific Literature plugin + Gemini long-context cross-paper comparison, and Claude Code formula-to-source verification.
id: skill-paper-deep-dive
title: Skill：四阶科技论文集群精读流水线
layer: reusable-assets
doc_type: skill
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - paper-learning
  - scientific-research
tools:
  - grok
  - notebooklm
  - antigravity
  - claude-code
models:
  - gemini
  - claude
  - grok
tags:
  - skill
  - paper-learning
  - scientific-literature
summary: 封装前沿大模型、具身智能、世界模型与 AI 芯片论文的四阶伴学精读与源码核验流程。
derived_from:
  - playbook-paper-learning
  - antigravity-killer-workflows
---

# Skill: 四阶科技论文集群精读流水线 (`paper-deep-dive`)

## 核心结论

- **永远不要孤立精读单篇 PDF**：先用 Grok 抓外部真实评价，再通过 NotebookLM 建立直觉，接着在 Antigravity 联合多篇原文对比，最后用 Claude Code 核验开源代码。

## 四阶段执行步骤

1. **Stage 1 — Grok 社区前哨侦察**：
   - 生成检索提示：查找目标论文一作/作者机构在 X 的解读 Thread、独立复现者的 Benchmark 实测对比及隐含工程 Trick。
2. **Stage 2 — NotebookLM 零幻觉专题伴学**：
   - 指导用户将同主题 5~15 篇 PDF 导入同一个 Notebook，生成 Mind Map 并定制 Audio Overview 聚焦“假设分歧、失效边界与训练开销”。
3. **Stage 3 — Antigravity `Scientific Literature` + 长上下文精读**：
   - 使用 `literature-search-arxiv` / `paper-finder` 补全引用谱系，使用 `paper-processing` 拆解图表与补充表格，使用 [[prompt-paper-critical-reading|论文批判性精读提示词]] 输出四维对比表；综述成文时跑 `citation-checker` 防幻觉。
4. **Stage 4 — Claude Code 源码映射核验**：
   - 切入开源代码仓库，将论文核心公式（损失函数、注意力机制、控制头或硬件 Tile 调度）逐行对应到代码实现，记录正文与代码不一致处并沉淀进知识库。
