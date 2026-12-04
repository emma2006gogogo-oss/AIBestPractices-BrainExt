---
id: prompt-paper-critical-reading
title: 元提示词：科技论文集群批判性精读与谱系对比
layer: reusable-assets
doc_type: prompt
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - paper-learning
  - scientific-research
tools:
  - antigravity
  - notebooklm
models:
  - gemini
  - claude
tags:
  - prompt
  - paper-learning
  - synthesis
summary: 面向 Gemini 超长上下文与 Antigravity Scientific Literature 的多篇论文对比精读、隐藏假设挖掘与公式核查提示词。
derived_from:
  - raw-google-antigravity-and-gemini-guide
---

# 元提示词：科技论文集群批判性精读与谱系对比

## 核心结论

- 强制要求模型把每条论断绑定到具体论文编号与章节，并显式暴露“基准测试是否公平、未披露超参、失败模式”。

## 可直接复制使用的 Prompt

```text
你正在协助我进行前沿论文集群精读。我已提供多篇关联论文全文/结构化拆解及社区复现反馈。

请严格基于提供的材料输出以下 4 部分（每条结论必须标注来源论文 ID 与章节/表号；材料未提及则写“原文未披露”，严禁脑补）：
1. 【方法演进谱系表】：对比每篇的核心问题定义、关键数学目标函数、表征空间、训练/推理开销与核心假设。
2. 【隐含前提与脆弱点】：各方法在什么数据分布、硬件约束或长视距/高频率条件下会失效？
3. 【实验公平性审计】：基线对比是否存在算力/数据量不对等、评测指标偏向或 Cherry-picking 嫌疑？
4. 【源码复现核查清单】：列出 5 个在切入代码仓库时必须逐行对齐的关键实现细节（如归一化、梯度截断、Loss 权重、离散化步长）。
```
