---
id: antigravity-killer-workflows
title: Google Antigravity 杀手级工作流：科研插件流、超长上下文与多智能体编排
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - product-design
  - research-and-writing
tools:
  - antigravity
models:
  - gemini
  - claude
tags:
  - antigravity
  - scientific-literature
  - swarm
  - boost
  - long-context
summary: 详解 Antigravity 的六大高杠杆工作流，重点包含 Scientific Literature 科研文献全链路、/grill-me、/boost、/goal、/swarm、Browser 验证与百万上下文统筹。
derived_from:
  - raw-google-antigravity-and-gemini-guide
validated_by:
  - case-multi-paper-world-model-synthesis
---

# Google Antigravity 杀手级工作流：科研插件流、超长上下文与多智能体编排

## 核心结论

- **需求压力测试（`/grill-me`）+ 深度推演（`/boost`）**：写代码或做产品/科研方案前先让 `/grill-me` 反问暴露隐含假设；做复杂架构或科研求证时开启 `/boost` 触发多视角深度推演。
- **科研专属闭环（Scientific Literature 插件）**：打通 **arXiv/OpenAlex/Europe PMC 检索 → `paper-finder` 全文拉取 → `paper-processing` 结构化切片与图表拆解 → `dataset-curator` 数据编译 → `citation-checker` 引文幻觉审计**。
- **百万级超长上下文调研中枢**：针对几十份行业白皮书、芯片 ISA 手册与多篇论文，原生一次装入长上下文比碎片化 RAG 更能保住跨文档细节与逻辑连贯。

## 1. Scientific Literature 插件端到端科研工作流

已安装的 `Scientific Literature` 插件为论文精读与芯片/AI 科研提供了完整的工具链与 Sidecar 可视化面板：

1. **多库广度检索**：用 `literature-search-arxiv`、`literature-search-openalex`、`literature-search-europepmc`（或生物/临床场景的 `pubmed-database` / `literature-search-biorxiv`）锁定核心文献与高引谱系。
2. **原文与附件拉取**：用 `paper-finder` 批量下载 PDF、XML、LaTeX 源码或补充材料。
3. **结构化拆解**：用 `paper-processing` 将论文 PDF 与 `.xlsx/.csv` 补充表拆解为带坐标的文本块、高分辨率图表图像与表格 Schema，实现证据溯源高亮。
4. **科学数据编译**：用 `dataset-curator` 把多篇论文的实验超参、芯片 PPA 指标或基准分数抽成严格 JSON/表格，并通过 `scientific-literature_dataset_viewer` 实时追踪进度与导出 CSV/Excel。
5. **引文与事实防幻觉审计**：输出技术报告或论文综述后，必跑 `citation-checker`，再结合 `citation-check-viewer` 在原 PDF 高亮中逐条核验“参考文献元数据是否真实存在 + 论文是否真正支撑该论断”。

## 2. 长程科研与工程编排原语

- **`/goal`（长程/过夜自治探索）**：适合多组对比分析、系统文献梳理或需要反复验证收敛的长期目标。
- **`/swarm` 与 `run_workflow`**：当任务可拆为多个独立子问题（如同时核查 5 个模块、对比 4 种芯片微架构方案）时，通过 Python `run_workflow` 编排 `parallel` / `pipeline` 扇出并行探索并汇总结论。
- **Browser Subagent 真实 UI 验证**：前端页面、VitePress 站点或 `generative_ui` 交互原型完成后，直接委派 `browser` subagent 打开真实渲染页面点击交互并截图验收，严禁用 `curl` 代替浏览器验证。
- **Artifacts + `generative_ui`**：用 Artifacts 维护可执行计划与长篇调研报告；用 `generative_ui` 生成交互式实验对比面板与算法可视化 Walkthrough。

## 3. 超长上下文统合写作流

- 将 `01-raw-sources/` 原始报告指针、完整参考材料与核心图表一次性挂载进 Antigravity 会话；
- 先让模型输出“跨来源共识清单 + 矛盾点矩阵（带原文出处）”，再分章节在 Artifact 中迭代定稿，最后接 [[prompt-de-ai-slop-editor|去 AI 腔精修提示词]]。

## 反模式与避坑

- 未用 `citation-checker` 核验就直接引用模型记忆中的论文页码、数据或 ArXiv ID。
- 用普通 `invoke_subagent` 代替可代码化的 `run_workflow` 做数十个独立文件的机械扇出，导致上下文爆炸。
