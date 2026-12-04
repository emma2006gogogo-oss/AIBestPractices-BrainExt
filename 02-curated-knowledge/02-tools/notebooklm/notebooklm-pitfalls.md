---
id: notebooklm-pitfalls
title: NotebookLM 常见踩坑与适用边界说明
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - paper-learning
  - research-and-writing
tools:
  - notebooklm
models:
  - gemini
tags:
  - notebooklm
  - pitfalls
summary: 明确 NotebookLM 的能力边界：非代码 IDE、非实时爬虫、不适合替代原文数学推导与低信噪比二手资料堆砌。
derived_from:
  - raw-google-antigravity-and-gemini-guide
---

# NotebookLM 常见踩坑与适用边界说明

## 核心结论

- **Garbage In, Grounded Garbage Out**：NotebookLM 忠实于你喂入的信源；如果掺入大量未经甄别的二手公众号解读，它会“极其忠实且带引用地”复述二手错误。

## 常见踩坑与边界

1. **信源污染**：严禁把低质量营销号文章与顶会论文混在一个专题库中；只导入一手 ArXiv PDF、官方文档与源码 README。
2. **公式与表格视觉丢失**：部分双栏复杂 LaTeX 公式或密集消融实验表在纯文本抽取时可能丢失对齐关系。应对：关键实验表与架构图必须在 **Antigravity (`paper-processing` + Gemini 原生多模态)** 中核验原图。
3. **试图在 NotebookLM 里写代码或做实时检索**：它既不运行终端测试也不抓取最新推文；实时动态用 [[grok-overview-and-workflows|Grok]]，代码核验用 [[claude-code-killer-workflows|Claude Code]]。

## 反模式与避坑

- 只听完 Audio Overview 就以为已经读懂论文（播客只负责建立宏观地图，不替代公式推导与源码对齐）。
