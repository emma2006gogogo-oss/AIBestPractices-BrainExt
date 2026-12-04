---
id: tool-task-routing-matrix
title: 全局路由决策矩阵：六大工作域 × 五大核心工具（v2.1）
layer: curated-knowledge
doc_type: routing-matrix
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
  - routing
  - decision-matrix
  - workflow
summary: v2.1 全局任务路由总表，明确 Claude Code 为日常主力编码引擎、NotebookLM 负责论文伴学、Antigravity 主导科研与超长上下文写作、Codex 负责异步验证审计、Grok 负责实时情报。
derived_from:
  - raw-anthropic-claude-code-guide
  - raw-openai-codex-and-reasoning-guide
  - raw-google-antigravity-and-gemini-guide
  - raw-xai-grok-guide
---

# 全局路由决策矩阵：六大工作域 × 五大核心工具（v2.1）

## 核心结论

- **编码主力归位**：**Claude Code** 是软件研发/工程编码的日常主力（Primary Workhorse）；**Antigravity** 承担规划澄清、Browser/UI 验证与多智能体编排；**Codex** 承担异步单测闭环与异构交叉 Code Review。
- **论文学习四阶环**：Grok（社区一线动态与隐藏 Trick） → **NotebookLM**（零幻觉信源问答/思维导图/播客伴学） → **Antigravity + Scientific Literature & Gemini 长上下文**（多篇对比精读与数学拆解） → **Claude Code**（源码对齐复现）。
- **科学研究深度引擎**：芯片架构与 AI 算法科研以 **Google Antigravity**（Science 插件生态、`/boost`、`/goal`、`run_workflow`、多模态超长上下文）结合高阶推理模型为脑，**Claude Code + Codex** 负责算子/RTL 与消融实验落地。
- **调研写作长上下文中枢**：**Google Antigravity** 凭借百万级原生上下文一次吞入全量原始报告与文献，避免传统 RAG 切碎论据。

## 六大日常工作域 × 跨工具黄金协同矩阵

| 日常工作域 | 主导工具与协同分工（v2.1 定稿基线） | 对应 Playbook |
| :--- | :--- | :--- |
| **1. 软件研发 / 工程编码** | **【主力编码】Claude Code**：日常核心代码编写、仓库级重构、终端深潜调试、Hooks 门禁与 Git Worktree 并行。<br>**【规划与 UI 闭环】Google Antigravity**：`/grill-me` 需求澄清、Plan/Execute 架构设计、Browser Subagent 实时网页与 UI 验证、`/swarm` 协同。<br>**【异步验证与异构审计】Codex**：沙箱自治跑单测闭环 + 对 Claude Code 核心变更做跨模型对抗式 Review。 | [[playbook-software-engineering|软件研发 Playbook]] |
| **2. 科技论文学习**<br>*(大模型 / 具身 / 世界模型)* | **Grok**（抓 X 上作者 Thread 与复现吐槽） → **NotebookLM**（建专题 Notebook，严格溯源问答、思维导图与 Audio Overview 播客内化） → **Google Antigravity**（调用 Scientific Literature 插件 + Gemini 百万上下文多篇全文同屏对比） → **Claude Code**（拉取开源仓库逐行核对公式实现）。 | [[playbook-paper-learning|科技论文学习 Playbook]] |
| **3. 科学研究**<br>*(芯片架构 & AI 算法)* | **Google Antigravity**：官方 Science 插件检索/数据提取 + `/boost` 多视角深度推演 + `/goal` 长程自治探索 + `run_workflow` 并行筛选假设 + 多模态长上下文联载 ISA Spec/论文/实验波形。<br>**高阶推理模型**：数学上下界推导与面积/功耗/吞吐（PPA）量化演算。<br>**Claude Code（主力写算子/RTL/实验） + Codex（自动化消融与回归）**。 | [[playbook-scientific-research|科学研究 Playbook]] |
| **4. 产品设计** | **Google Antigravity**（`/grill-me` 压力测试需求与边界条件） → **Grok**（挖掘真实用户槽点与竞品口碑） → **Google Antigravity**（`generative_ui` / Browser 构建可交互 HTML 原型 + 结构化 PRD）。 | [[playbook-product-design|产品设计 Playbook]] |
| **5. 深度调研写作** | **Grok**（实时行业动态） + `01-raw-sources` 一手白皮书（可先用 **NotebookLM** 聚类） → **Google Antigravity（主战场）** 百万级**超长上下文**一次装入全量材料，结合 `/boost` 冲突提炼与 Artifacts 图表/公式/去 AI 腔精修。 | [[playbook-research-and-writing|深度调研写作 Playbook]] |
| **6. 数据分析** | **严禁大模型心算统计量**。由 **Claude Code（主力） / Codex** 在本地沙箱编写可复现 Python / DuckDB 统计检验脚本，结合 **Google Antigravity** 输出交互式图表与异常点归因。 | [[playbook-data-analysis|数据分析 Playbook]] |

## 快速单点选型速查（按任务属性路由）

- 需要**本地仓库多文件精准重构、终端调试、持续写代码** → 首选 [[claude-code-overview-and-setup|Claude Code]]。
- 需要**前端页面点击验证、交互式 UI 原型、多 Agent 编排或科研文献全流程** → 首选 [[antigravity-overview-and-setup|Antigravity]]。
- 需要**给已有 PR 找茬（异构审计）或丢入沙箱长时间自动修测试** → 首选 [[codex-overview-and-setup|Codex]]。
- 需要**过去 24 小时 X 社区一手讨论、论文隐藏复现坑或用户真实抱怨** → 首选 [[grok-overview-and-workflows|Grok]]。
- 需要**只围绕手头十来篇 PDF/文档做零幻觉问答、梳理脉络或通勤听播客** → 首选 [[notebooklm-overview-and-workflows|NotebookLM]]。

## 反模式与避坑

- 用单一工具硬扛所有阶段（例如让纯对话模型手算统计指标，或把需要实时 X 舆情的问题丢给离线模型）。
- 同一模型“既写代码又自己 Review 自己”，形成盲区共振（应利用 Claude Code + Codex 异构交叉验证）。
