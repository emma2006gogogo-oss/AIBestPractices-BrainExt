---
id: model-gemini-best-practices
title: Gemini 系列模型最佳实践卡（超长上下文与原生多模态）
layer: curated-knowledge
doc_type: model-card
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - paper-learning
  - scientific-research
  - product-design
  - research-and-writing
  - software-engineering
tools:
  - antigravity
  - notebooklm
models:
  - gemini
tags:
  - gemini
  - long-context
  - multimodal
  - scientific-research
summary: 沉淀 Gemini 系列在百万级长上下文统合、原生多模态（论文架构图/波形/芯片 Spec）与科研多视角推演中的调优方法。
derived_from:
  - raw-google-antigravity-and-gemini-guide
---

# Gemini 系列模型最佳实践卡（超长上下文与原生多模态）

## 核心结论

- **百万级上下文优先于碎片 RAG**：面对数十份报告、整本芯片微架构手册或 5~10 篇关联论文，直接全量装入 Gemini 超长上下文能完整保留跨章节公式、图表与上下文因果，是 [[playbook-research-and-writing|深度调研写作]] 与 [[playbook-paper-learning|科技论文学习]] 的核心优势。
- **原生多模态联合推演**：可直接同时阅读芯片版图/波形截图、论文架构框图与实验曲线，无需先转 OCR 文本。
- **超长文本指令位置心法**：在数十万 Token 背景资料之后，于**提示词最末尾重申关键约束与输出结构**，防止长上下文稀释要求。

## 长上下文与多模态实战清单

1. **结构化包裹长输入**：为每篇装入的论文或报告加上显式标签（如 `<doc id="paper_a" title="...">...</doc>`），并要求输出时**必须标注来源 `doc_id` 与章节/页码**。
2. **先做全局骨架，再做局部精挖**：
   - 第一轮：生成“跨文档核心术语对照表 + 方法演进树 + 冲突矩阵”；
   - 第二轮：针对冲突点要求逐段引用原文核查。
3. **图文混合核验**：把 PDF 里的关键实验表和架构图直接截图或经 `paper-processing` 提取高清图输入，让模型核对正文描述与图例数值是否一致。

## 反模式与避坑

- 一次性喂入 500K Token 后只问一句“帮我总结一下”，必然得到空洞表面摘要（应强制指定对比维度表与证据引用格式）。
- 对需要逐行精准改 20 行代码的常规工程修补，仍硬塞百万上下文（日常局部编码应交由 [[claude-code-overview-and-setup|Claude Code]]）。
