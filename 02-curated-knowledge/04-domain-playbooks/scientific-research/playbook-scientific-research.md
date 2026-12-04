---
id: playbook-scientific-research
title: 工作域 Playbook：科学研究（AI 芯片架构与前沿算法）
layer: curated-knowledge
doc_type: domain-playbook
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - scientific-research
tools:
  - antigravity
  - claude-code
  - codex
models:
  - gemini
  - gpt-and-codex
  - claude
  - open-weights
tags:
  - playbook
  - scientific-research
  - ai-chips
  - algorithms
  - boost
  - goal
summary: 深度融入 Google Antigravity 科研能力（Science 插件生态、/boost、/goal、run_workflow、超长多模态上下文）与高阶推理模型，结合 Claude Code / Codex 完成芯片微架构与 AI 算法科研闭环。
derived_from:
  - raw-chip-ai-systems-reading-list
  - raw-google-antigravity-and-gemini-guide
  - raw-openai-codex-and-reasoning-guide
implements:
  - template-research-agents-md
  - prompt-research-hypothesis-stress-test
  - checklist-experiment-rigor
---

# 工作域 Playbook：科学研究（AI 芯片架构与前沿算法）

## 核心结论

- **Google Antigravity 科研能力全开**：以 **Scientific Literature** 插件检索合成文献并抽取实验数据，使用 **`/boost`** 做多视角科学推演，用 **`/goal`** 驱动长程/过夜自治探索，用 **`run_workflow` / `/swarm`** 并行筛选多组假设，并利用**超长多模态上下文**同时装载芯片微架构 Spec（ISA/内存层次）、算子论文与波形/实验曲线联合推理。
- **高阶推理模型守住理论底线**：在芯片面积/功耗/吞吐（PPA）权衡、Roofline 算术强度界限与算法收敛性推导上，使用高阶推理模型（GPT 推理系列 / Gemini 深度推演）做量化演算与红队反驳。
- **实验工程双保险**：**Claude Code（主力）** 编写算子（Triton/CUDA）、RTL 验证框架与训练/仿真脚本；**Codex** 在隔离环境批量跑消融实验与回归测试；全程严守 [[checklist-experiment-rigor|科研实验严谨性清单]]。

## 科研全周期工作流

| 科研阶段 | 主导工具与能力 | 具体动作与交付物 |
| :--- | :--- | :--- |
| **1. 文献综述与空白定位** | **Antigravity (`Scientific Literature` 插件)** | `literature-search-arxiv` / `openalex` 广度检索 → `paper-finder` + `paper-processing` 拆解 → `dataset-curator` 整理 SOTA 基线与超参表 |
| **2. 假设生成与多视角求证** | **Antigravity (`/boost` + 多模态长上下文)** + **高阶推理模型** | 同屏载入 ISA Spec、Roofline 约束与相关论文，运行 [[prompt-research-hypothesis-stress-test|科研假设压力测试]]；输出可证伪假设与定量预测区间 |
| **3. 多方案并行探索** | **Antigravity (`/goal` + `/swarm` + `run_workflow`)** | 将多组算法变体或硬件 Tile/Buffer 配比编排为并行工作流筛查优劣，并在 Artifacts / `generative_ui` 中维护交互式实验日志 |
| **4. 算子 / RTL / 实验代码实现** | **Claude Code（主力）** | 编写核心 Kernel、仿真测试台与可控随机种子脚本，严禁静默数值降级或硬编码理想假设 |
| **5. 自动化消融与反例审计** | **Codex** + **开源模型对照** | 后台批量运行消融矩阵与多 Seed 统计检验，输出带均值±方差的对比表与失败案例 |
| **6. 引文与结论防幻觉审查** | **Antigravity (`citation-checker` + `citation-check-viewer`)** | 对综述与论文草稿的每条引文与声明做原 PDF 逐句溯源核验 |

## 芯片架构与 AI 算法科研铁律

1. **先算 Roofline，再改算子/架构**：任何硬件或系统加速声称必须给出理论算术强度（FLOPs/Byte）、SRAM 容量边界与实测硬件利用率对比。
2. **数据泄漏与消融严谨性**：实验目录按 [[template-research-agents-md|科研项目 AGENTS.md 模板]] 严格隔离训练/验证/测试划分与配置文件。

## 反模式与避坑

- 让大模型在没有真实仿真/Profile 数据的情况下“脑补加速比或能耗数字”。
- 论文综述阶段未运行 `citation-checker` 就直接引用间接转述的实验指标。
