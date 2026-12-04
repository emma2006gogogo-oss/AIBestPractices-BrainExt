---
id: raw-frontier-llm-reading-list
title: 前沿大模型必读论文与报告元数据卡（LLM / Reasoning / Agents）
layer: raw-sources
doc_type: raw-source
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
  - claude
  - gpt-and-codex
  - gemini
  - open-weights
tags:
  - papers
  - frontier-llms
  - reasoning
  - agents
summary: 整理前沿大模型架构、Scaling Laws、推理强化学习（RLVR）与 Agent 评测的代表性论文元数据卡与公开链接（无全文 PDF）。
source_url: https://arxiv.org/
publisher: arXiv / Research Communities
fetched_at: 2026-12-04
content_sha256: pointer-card
license_note: Metadata and public arXiv/DOI pointers only; full papers remain copyright of their respective authors/publishers.
---

# 前沿大模型必读论文与报告元数据卡（LLM / Reasoning / Agents）

> 只读声明：仅保存论文题目、公开 ArXiv 链接与核心机制客观摘录，精读笔记请见 [[playbook-paper-learning|科技论文学习 Playbook]]。

## 核心结论

- **后训练与可验证奖励（RLVR）**：推理能力正从单纯堆预训练算力转向测试时计算（Test-time Compute）与可验证奖励强化学习。
- **Agent 评估标准**：从静态问答转向真实仓库级问题修复（SWE-bench 系列）与长程工具调用稳定性评估。

## 代表性论文元数据卡

| 方向 | 代表论文 / 报告 | 公开检索指针 | 核心贡献摘要 |
| :--- | :--- | :--- | :--- |
| Scaling Laws | *Training Compute-Optimal Large Language Models* (Chinchilla) | `https://arxiv.org/abs/2203.15556` | 给出固定算力预算下参数量与训练 Token 数的最优配比定律 |
| 长上下文位置编码 | *RoFormer: Enhanced Transformer with Rotary Position Embedding* | `https://arxiv.org/abs/2104.09864` | 提出旋转位置编码（RoPE），成为现代长上下文模型标准基座 |
| Reasoning & RL | *DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via RL* | `https://arxiv.org/abs/2501.12948` | 验证纯 RL 激发长思维链、自反思与蒸馏迁移的可行性 |
| 工具与推理协同 | *ReAct: Synergizing Reasoning and Acting in Language Models* | `https://arxiv.org/abs/2210.03629` | 确立思考轨迹（Thought）与外部动作（Action/Observation）交替范式 |
| 软件工程评测 | *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* | `https://arxiv.org/abs/2310.06770` | 以真实 GitHub Issue + 单元测试作为代码 Agent 基准 |
