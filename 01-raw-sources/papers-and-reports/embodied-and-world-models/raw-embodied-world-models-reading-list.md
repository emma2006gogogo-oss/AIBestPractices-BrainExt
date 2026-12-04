---
id: raw-embodied-world-models-reading-list
title: 具身智能与世界模型核心论文元数据卡（VLA / Sim2Real / World Models）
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
  - grok
models:
  - gemini
  - claude
tags:
  - papers
  - embodied-ai
  - world-models
  - vla
summary: 整理具身智能（VLA 策略、双系统控制、Sim2Real）与世界模型（潜空间动力学、交互式视频世界模拟）的公开论文元数据与链接。
source_url: https://arxiv.org/
publisher: arXiv / Research Communities
fetched_at: 2026-12-04
content_sha256: pointer-card
license_note: Metadata and public arXiv/DOI pointers only; full papers remain copyright of their respective authors/publishers.
---

# 具身智能与世界模型核心论文元数据卡（VLA / Sim2Real / World Models）

> 只读声明：仅保存公开论文元数据与客观摘录，跨篇精读方法论见 [[case-multi-paper-world-model-synthesis|世界模型论文集群精读战例]]。

## 核心结论

- **世界模型两条主线**：一条是在潜空间学习紧凑动力学用于规划与强化学习（Dreamer / JEPA 谱系）；另一条是面向交互式动作条件的生成式视频世界模拟器（Genie / Cosmos 谱系）。
- **具身 VLA 分层化**：高层多模态视觉-语言推理（低频语义规划）与底层连续动作扩散/流匹配策略（高频实时控制）解耦正成为主流。

## 代表性论文元数据卡

| 方向 | 代表论文 / 技术报告 | 公开检索指针 | 核心机制摘要 |
| :--- | :--- | :--- | :--- |
| 世界模型基石 | *World Models* (Ha & Schmidhuber) | `https://arxiv.org/abs/1803.10122` | 提出 V（视觉表征）+ M（潜空间动力学记忆）+ C（控制器）三段式范式 |
| 潜空间 RL 世界模型 | *Mastering Diverse Domains through World Models* (DreamerV3) | `https://arxiv.org/abs/2301.04104` | 通过统一归一化与离散潜表示实现跨领域无超参微调想象训练 |
| 联合嵌入预测架构 | *A Path Towards Autonomous Machine Intelligence* (JEPA) | `https://openreview.net/forum?id=BZ5a1r-kVsf` | 主张在抽象表征空间而非像素空间进行世界状态预测 |
| 交互式世界模型 | *Genie: Generative Interactive Environments* | `https://arxiv.org/abs/2402.15391` | 从无标签视频中学习潜动作空间并支持逐帧可控世界生成 |
| 物理 AI 基础模型 | *Cosmos World Foundation Model Platform for Physical AI* | `https://arxiv.org/abs/2501.03575` | 面向自动驾驶与机器人仿真构建物理感知视频世界基础模型 |
| 具身 VLA 范式 | *RT-2: Vision-Language-Action Models Transfer Web Knowledge to Robotic Control* | `https://arxiv.org/abs/2307.15818` | 将机器人动作离散化为文本 Token 接入 VLM 实现语义泛化 |
| 开源 VLA 与高频控制 | *OpenVLA* & *π0: A Vision-Language-Action Flow Model* | `https://arxiv.org/abs/2406.09246` | 结合预训练视觉语言骨干与流匹配/连续动作头提升灵巧操作频率 |
