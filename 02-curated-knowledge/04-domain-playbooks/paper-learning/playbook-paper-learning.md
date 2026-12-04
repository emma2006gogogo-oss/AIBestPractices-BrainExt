---
id: playbook-paper-learning
title: 工作域 Playbook：科技论文学习（前沿大模型 / 具身智能 / 世界模型）
layer: curated-knowledge
doc_type: domain-playbook
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - paper-learning
tools:
  - grok
  - notebooklm
  - antigravity
  - claude-code
models:
  - gemini
  - claude
  - grok
tags:
  - playbook
  - paper-learning
  - notebooklm
  - scientific-literature
  - world-models
summary: 构建“Grok 抓一手社区情报 -> NotebookLM 零幻觉伴学播客 -> Antigravity Scientific Literature 与百万上下文对比精读 -> Claude Code 源码映射复现”的四阶学习闭环。
derived_from:
  - raw-frontier-llm-reading-list
  - raw-embodied-world-models-reading-list
  - raw-google-antigravity-and-gemini-guide
validated_by:
  - case-multi-paper-world-model-synthesis
implements:
  - skill-paper-deep-dive
  - prompt-paper-critical-reading
---

# 工作域 Playbook：科技论文学习（前沿大模型 / 具身智能 / 世界模型）

## 核心结论

- **四阶递进学习环**：**Grok**（社区一手隐性情报） → **NotebookLM**（严格信源锚定问答、思维导图与 Audio Overview 播客伴学） → **Google Antigravity**（`Scientific Literature` 插件 + Gemini 百万级超长多模态上下文跨篇精读） → **Claude Code**（拉取开源仓库将公式逐行对齐源码）。
- **先建地图、再攻公式、最后代码证伪**：彻底避免一上来死磕单篇 PDF 附录导致只见树木不见森林。

## 四阶协同流水线

| 阶段 | 工具与关键技能 | 核心产出 | 目的 |
| :--- | :--- | :--- | :--- |
| **1. 一手情报侦察** | **Grok** (`grok-overview-and-workflows`) | 作者 X Thread 链接、社区复现吐槽、论文未明写的工程 Trick 清单 | 识别“真创新 vs 刷榜包装” |
| **2. 零幻觉伴学内化** | **NotebookLM** (`notebooklm-overview-and-workflows`) | 专题 Notebook（5~15 篇同方向文献）+ 思维导图 + Audio Overview 深度播客 + 带引用术语对照表 | 零外部幻觉快速建立直觉与问题清单 |
| **3. 全量对比精读** | **Google Antigravity** (`Scientific Literature` 插件 + Gemini 长上下文) | 用 `paper-finder` / `paper-processing` 拆解全文图表与表格；配合 [[prompt-paper-critical-reading|论文批判性精读提示词]] 输出方法演进谱系与推导核查 | 跨论文同屏对比，避免 RAG 切片丢细节 |
| **4. 源码对齐复现** | **Claude Code** (`claude-code-killer-workflows`) | 拉取官方/社区复现代码，核对张量维度、Loss 权重、动作归一化或 Sim2Real 参数 | 验证论文公式与开源实现的真实一致性 |

## 领域专项侧重

- **前沿大模型（RLVR / Agent / 长上下文）**：重点追踪训练稳定性 Trick、Reward Hacking 抑制与评测集污染情况（指针见 [[raw-frontier-llm-reading-list|前沿大模型论文卡]]）。
- **具身智能与世界模型（VLA / Sim2Real / JEPA / Genie / Cosmos）**：重点对比“潜空间预测 vs 像素视频生成”、动作频率解耦与闭环真机成功率（指针见 [[raw-embodied-world-models-reading-list|具身与世界模型论文卡]]）。

## 反模式与避坑

- 不看源码和社区复现反馈，盲信论文摘要里的 SOTA 提升曲线。
- 把所有领域的论文全塞进同一个 NotebookLM 专题库，稀释信源交叉问答质量。
