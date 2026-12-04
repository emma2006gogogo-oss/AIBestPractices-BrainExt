---
id: checklist-experiment-rigor
title: 核查清单：科研实验与数据分析严谨性门禁
layer: reusable-assets
doc_type: checklist
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - scientific-research
  - data-analysis
tools:
  - antigravity
  - claude-code
  - codex
tags:
  - checklist
  - scientific-research
  - data-analysis
  - reproducibility
summary: 防范数值心算幻觉、数据泄漏、基线不公与遗漏失败实验的科研与分析核查清单。
---

# 核查清单：科研实验与数据分析严谨性门禁

## 核心结论

- **所有数据必须落地自可复现脚本**：杜绝任何未经脚本实跑的估算数值、选择性汇报与隐性数据泄漏。

## 实验与分析必查项

- [ ] **零心算确认**：所有统计指标（均值、标准差、置信区间、p-value、加速比）均来自脚本实测输出日志。
- [ ] **数据隔离**：训练/校准/验证/测试划分严格隔离，无跨集归一化或特征泄漏。
- [ ] **多 Seed 与失败记录**：随机性实验至少报告多种子方差，且显式记录发散/NaN/负结果分组。
- [ ] **同口径基线**：与对比方法保持相同硬件、相同算力预算、相同预处理与超时规则。
- [ ] **引文溯源**：综述性引用或相关工作数字已通过 `citation-checker` 与原论文核验。
