---
id: model-capability-matrix
title: 前沿模型家族能力对比与路由矩阵
layer: curated-knowledge
doc_type: model-card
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
  - codex
  - grok
  - notebooklm
models:
  - claude
  - gpt-and-codex
  - gemini
  - grok
  - open-weights
tags:
  - models
  - routing
  - comparison
summary: 对比 Claude、GPT/Codex、Gemini、Grok 与开源权重模型（DeepSeek/Qwen）的核心优势区、上下文特性与典型误区。
---

# 前沿模型家族能力对比与路由矩阵

## 核心结论

- **没有全能第一，只有区间最优**：工程代码质感与指令遵从优先 [[model-claude-best-practices|Claude]]；严密数学推演与异步代码审计优先 [[model-gpt-codex-best-practices|GPT & Codex]]；百万级多模态长上下文统合优先 [[model-gemini-best-practices|Gemini]]；实时社交与全网脉搏优先 [[model-grok-best-practices|Grok]]；本地隐私数据与高频低成本实验优先 [[model-open-weights-best-practices|开源权重模型]]。

## 五大模型家族速查矩阵

| 模型家族 | 最强能力区间 | 上下文与多模态特长 | 提示词核心心法 | 详细模型卡 |
| :--- | :--- | :--- | :--- | :--- |
| **Claude** | 日常主力编码、长程工具调用、架构重构、克制高质感中文写作 | 强代码结构感知与精准局部编辑 | XML 结构分隔、明确边界与成功标准 | [[model-claude-best-practices|Claude 模型卡]] |
| **GPT & Codex** | 高阶数学/算法边界推演、深层 Bug 根因分析、对抗式 Code Review | 自带深度推理预算调控 | 只给目标与约束，**禁用冗长手动 CoT** | [[model-gpt-codex-best-practices|GPT & Codex 模型卡]] |
| **Gemini** | 百万级长上下文全量吞吐、多篇论文/芯片 Spec/图表/音视频联合推理 | 原生多模态统一编码 + 超大窗口 | 关键指令置尾或首尾呼应，结构化分节标记 | [[model-gemini-best-practices|Gemini 模型卡]] |
| **Grok** | 实时 X 舆论、最新论文作者一线讨论、竞品槽点与反共识观点 | 绑定实时 X/Web 流式索引 | 限定时间窗、信源身份与交叉验证要求 | [[model-grok-best-practices|Grok 模型卡]] |
| **Open-Weights** *(DeepSeek / Qwen)* | 隐私敏感代码/数据本地推理、低成本批量数据处理与基准对照 | 开放权重可微调、可本地量化部署 | 严控任务粒度与输出 Schema，配自动化校验 | [[model-open-weights-best-practices|开源权重模型卡]] |

## 反模式与避坑

- 用高推理延迟模型做简单格式转换（杀鸡用牛刀，浪费时间与配额）。
- 在百万上下文中不加目录锚点直接提问“总结亮点”，容易诱发笼统概括（应要求带精确出处与逐章对比表）。
