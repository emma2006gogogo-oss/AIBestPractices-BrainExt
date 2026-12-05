---
id: antigravity-overview-and-setup
title: Google Antigravity：平台定位、四大界面与核心配置架构
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - product-design
  - research-and-writing
  - data-analysis
tools:
  - antigravity
models:
  - gemini
  - claude
tags:
  - antigravity
  - setup
  - skills
  - mcp
  - sandbox
summary: 梳理 Google Antigravity（App/CLI/IDE/SDK）的核心定位、Rules/Skills/Plugins/MCP 定制体系、Terminal Sandbox 与 Plan/Execute 协同架构。
derived_from:
  - raw-google-antigravity-and-gemini-guide
---

# Google Antigravity：平台定位、四大界面与核心配置架构

## 核心结论

- **全栈编排与长程中枢**：Antigravity 在个人工作流中承担 **需求澄清与架构规划、Browser/UI 闭环验证、多 Agent 编排（`/swarm` / `run_workflow`）、科研长程推演及百万级超长上下文调研写作中枢**。
- **扩展分层清晰**：`Rules` 管常驻行为边界，`Skills` 按需渐进加载领域流程，`Plugins` 打包分发（如 **Scientific Literature**），`MCP` 连接外部工具，`Sidecars` 提供交互式辅助面板。
- **官方 `.md` 直查**：查询 Antigravity 自身最新能力时，优先访问 `https://antigravity.google/llms.txt` 并对任意文档 URL 追加 `.md` 获取轻量纯文本。

## 核心界面与适用分工

| 界面 / 形态 | 适用场景 | 关键能力 |
| :--- | :--- | :--- |
| **Antigravity App (2.0)** | 并行管理多项目会话、定时自动化、可视化检查 Artifacts | 左侧项目切换、Scheduled Tasks、`generative_ui` 与 Sidecar 视图 |
| **Antigravity IDE** | 边看代码边用侧栏对话与行内 Code Lens 快速迭代 | 编辑器上下文紧耦合、文件 Diff 预览 |
| **Antigravity CLI (`agy`)** | 终端自动化、脚本化批处理与无头流式任务 | 斜杠命令与权限模式精细控制 |
| **Antigravity Python SDK** | 自定义编排、Agent 租赁与程序化工具暴露 | `antigravity-sdk-python` |

## 推荐配置基线

1. **项目级权限策略**：开启 Terminal Sandbox（`proceed-in-sandbox`）作为默认安全网；仅对明确需要联网的拉取操作放行。
2. **工作区入口规范**：在仓库根目录维护 `AGENTS.md`（见 [[template-coding-agents-md|工程编码模板]]），明确检索优先顺序与校验命令。中大规模或多 AI 共存仓库改用独立 `GEMINI.md` + `.agents/` 分层并严格只读外部 AI 文件（详见 [[antigravity-large-codebase-context-guide|Antigravity 中大项目上下文治理指南]]）。
3. **内置科研插件栈**：在科研与论文场景下安装并启用 `Scientific Literature` 插件（以及按需配合 `Science Overview`）。

## 反模式与避坑

- 把 Antigravity 当成普通单轮聊天框，直接把全仓文件塞入第一轮提示（应使用 `04-ai-data/` 或让 `research` subagent 精准探测）。
- 忽略项目命名规范在路径中留空格（详见 [[antigravity-pitfalls|Antigravity 避坑指南]]）。
