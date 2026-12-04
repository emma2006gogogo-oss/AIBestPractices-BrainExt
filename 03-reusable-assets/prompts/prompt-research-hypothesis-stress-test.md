---
id: prompt-research-hypothesis-stress-test
title: 元提示词：芯片与算法科研假设压力测试
layer: reusable-assets
doc_type: prompt
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - scientific-research
tools:
  - antigravity
  - codex
models:
  - gpt-and-codex
  - gemini
tags:
  - prompt
  - scientific-research
  - ai-chips
  - roofline
summary: 面向 AI 芯片微架构与算法创新的严密反驳与定量边界核查提示词，防伪创新与盲目调参。
derived_from:
  - raw-chip-ai-systems-reading-list
---

# 元提示词：芯片与算法科研假设压力测试

## 核心结论

- 在写一行算子或跑一组训练前，先用物理极限（Roofline / SRAM / 信息论下界）与最强简单基线拷问假设是否成立。

## 可直接复制使用的 Prompt

```text
请以苛刻的顶会审稿人与芯片架构师视角，对我的研究假设执行压力测试：

<research_hypothesis>
[在此填入：研究问题、拟提出机制、预期收益及硬件/数据前提]
</research_hypothesis>

请直接指出：
1. 【物理与理论瓶颈】：按 Roofline 算术强度、片上 SRAM/带宽占用或渐近复杂度估算，该方案是否真的打在当前主瓶颈上？
2. 【最强简单基线（Strongest Simple Baseline）】：如果不引入这个复杂机制，仅用已有简单工程优化能达到多少预期收益？
3. 【失败证伪实验】：设计 2 个最容易推翻该假设的消融实验（Killer Ablations），并给出明确的“通过/放弃”定量阈值。
```
