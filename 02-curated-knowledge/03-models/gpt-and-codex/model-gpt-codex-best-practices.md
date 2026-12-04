---
id: model-gpt-codex-best-practices
title: GPT & Codex 推理模型最佳实践卡
layer: curated-knowledge
doc_type: model-card
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - scientific-research
  - data-analysis
tools:
  - codex
  - antigravity
models:
  - gpt-and-codex
tags:
  - gpt
  - codex
  - reasoning-models
  - prompting
summary: 总结 GPT 与 Codex 推理模型的正确打开方式：目标导向提示、定界符隔离上下文、高难度理论推演与代码对抗审计。
derived_from:
  - raw-openai-codex-and-reasoning-guide
supersedes:
  - deprecated-manual-cot-for-reasoning-models
---

# GPT & Codex 推理模型最佳实践卡

## 核心结论

- **目标导向，别教模型思考**：现代推理模型已内置完整内部推理链；只需清晰陈述 **目标、硬性约束、参考上下文与验收标准**，严禁继续使用老式的“请一步一步详细写出你的推理步骤”模板（详见 [[deprecated-manual-cot-for-reasoning-models|已废弃实践]]）。
- **高杠杆定位**：最适合 **算法数学上下界推导、芯片微架构 PPA 定量权衡、深层并发 Bug 定位与对抗式 Code Review**。

## 提示词设计原则

1. **三段式极简结构**：
   - `Goal`：要解决什么问题 / 要输出什么结构；
   - `Constraints`：不能违反哪些硬件、性能或 API 约束；
   - `Context`：用 Markdown 代码块或 XML 定界符严格包住待审代码或公式。
2. **对抗审稿人角色极强**：让它扮演“挑剔的芯片验证工程师 / 红队审稿人”，只找漏洞不写客套话，命中率显著高于让它顺着原思路续写。

## 反模式与避坑

- 对推理模型强塞手动 CoT 脚手架或过碎的 Few-shot 思考示范，造成冗余推理甚至逻辑锁死。
- 用最高推理档位去跑纯文本格式清洗等低复杂度任务。
