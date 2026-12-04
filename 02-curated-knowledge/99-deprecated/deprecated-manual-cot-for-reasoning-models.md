---
id: deprecated-manual-cot-for-reasoning-models
title: 已废弃实践：对现代推理模型使用“一步步思考”手动 CoT 脚手架
layer: curated-knowledge
doc_type: deprecated
status: deprecated
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - scientific-research
tools:
  - codex
  - antigravity
models:
  - gpt-and-codex
  - gemini
tags:
  - deprecated
  - cot
  - reasoning-models
summary: 历史“Let's think step by step”及冗长手写思维链示范在原生推理模型上已成负优化，正式废弃并由目标导向提示规范替代。
superseded_by:
  - model-gpt-codex-best-practices
deprecation_reason: 现代推理模型已在后训练阶段内化深度推理规划；强制塞入冗长外部 CoT 模板会干扰原生推理节奏、增加延迟并引发过度迎合。
---

# 已废弃实践：对现代推理模型使用“一步步思考”手动 CoT 脚手架

## 核心结论

- **正式废弃**：严禁继续在 GPT/Codex 推理模型及同类原生推理档位中使用老式“Please think step by step and output your reasoning process in detail before answering”套模板。
- **替代方案**：请遵循 [[model-gpt-codex-best-practices|GPT & Codex 推理模型最佳实践卡]]，直接陈述目标、硬性约束、定界上下文与验收标准。

## 历史背景与“死因”

- **何时有效**：2023~2024 年早期非推理指令模型缺乏内在验证回溯能力，显式拆步确实能提升数学与代码准确率。
- **为何失效**：新一代推理模型自身在隐藏推理阶段已完成假设生成、试错与剪枝；外部硬塞固定推理步骤反而压缩模型探索更优路径的自由度，甚至导致在简单任务上无谓消耗推理 Token。

## 反模式与避坑

- 把两年前收集的通用 Prompt 模板不加甄别地直接复制给新一代推理模型使用。
