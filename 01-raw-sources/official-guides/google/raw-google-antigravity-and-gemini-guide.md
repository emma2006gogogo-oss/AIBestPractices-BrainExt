---
id: raw-google-antigravity-and-gemini-guide
title: Google 官方指南指针：Antigravity、Gemini 长上下文与 NotebookLM
layer: raw-sources
doc_type: raw-source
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
  - notebooklm
models:
  - gemini
tags:
  - official-guide
  - google
  - antigravity
  - notebooklm
  - long-context
summary: 汇总 Google Antigravity 官方文档 Sitemap（llms.txt）、Gemini 长上下文与多模态开发指南及 NotebookLM 官方文档指针。
source_url: https://antigravity.google/llms.txt
publisher: Google
fetched_at: 2026-12-05
content_sha256: pointer-card
license_note: Official public documentation pointer; copyright belongs to Google.
---

# Google 官方指南指针：Antigravity、Gemini 长上下文与 NotebookLM

> 只读声明：本文件仅保存 Google 官方公开文档索引与客观特性摘录，实战心得请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[notebooklm-overview-and-workflows|NotebookLM 伴学指南]]。

## 核心结论

- **Antigravity `.md` 镜像直读**：`https://antigravity.google/llms.txt` 列出全站文档索引，任意官方文档 URL 后缀加 `.md` 即可获取纯 Markdown 轻量版本。
- **模块化扩展体系**：Antigravity 原生支持 Rules、Skills、Hooks、Plugins、MCP、Sidecars、Browser Automation 与 Terminal Sandbox。
- **Gemini 超长与多模态上下文**：支持直接装入整本代码库、长篇 PDF、高分辨率图表、音视频进行全量交叉推理，建议将核心指令置于长上下文末尾或结构化分段中。
- **NotebookLM 严格信源锚定**：所有回答严格基于用户上传的 Notebook 资料库并附带可点击内联引用，支持 Study Guide、Mind Map 与 Audio Overview。

## 官方权威资源索引

| 产品 / 主题 | 官方页面 | 核心内容 |
| :--- | :--- | :--- |
| Antigravity 全站索引 | `https://antigravity.google/llms.txt` | 所有官方文档页面清单（支持 `.md` 后缀镜像） |
| Antigravity Skills / Rules / Plugins | `https://antigravity.google/docs/skills.md` | Skills 渐进加载、Rules 作用域、Plugins 打包与 MCP 集成 |
| Antigravity 权限与沙箱 | `https://antigravity.google/docs/sandbox.md` | Terminal Sandbox 边界与 `permissions.md` 审批模型 |
| Antigravity Python SDK | `https://github.com/google-antigravity/antigravity-sdk-python` | 编程式 Agent 调度、编排 API 与自定义工具暴露 |
| Gemini Long Context & Prompting | `https://ai.google.dev/gemini-api/docs/long-context` | 百万级上下文最佳实践、多模态输入组织与缓存策略 |
| NotebookLM 官方帮助 | `https://support.google.com/notebooklm` | 信源上限、引用溯源机制、Audio Overview 与思维导图 |

## Antigravity 官方权威文档库（`official-docs/`）

基于 `https://antigravity.google/llms.txt` 筛选精编的 12 篇只读权威文档，全部保留原始英文术语、命令参数与出处链接：

- 平台与模型：[[raw-antigravity-platform-and-models|平台形态选型、快速上手与模型策略]]
- 工程基石：[[raw-antigravity-learn-foundations|提示工程、上下文窗口、Agent 机制与验证护栏]]
- CLI 专题：[[raw-antigravity-cli-best-practices|CLI（agy）核心工作流、执行模式与无头自动化]]
- App 专题：[[raw-antigravity-app-core-workflows|App 核心交互、上下文引用、Artifacts 与变更审阅]]
- 命令与编排：[[raw-antigravity-orchestration-commands|斜杠命令、深度推理与多智能体编排]]
- 规则与技能：[[raw-antigravity-customization-rules-skills|定制发现机制、Rules 规则、Agent Skills 与自定义 Subagents]]
- 扩展与协议：[[raw-antigravity-hooks-mcp-plugins|Hooks 确定性拦截、MCP / MCP Apps、Plugins 与 Sidecars]]
- 安全与沙箱：[[raw-antigravity-permissions-and-sandbox|Agent 权限治理与 OS 原生终端沙箱]]
- 浏览器与 IDE：[[raw-antigravity-browser-and-ide|浏览器自动化验证与 IDE 扩展生态]]
- 远程开发：[[raw-antigravity-remote-and-ssh|Remote Agents、Remote Control 与 SSH 远程开发]]
- Python SDK：[[raw-antigravity-python-sdk|Python SDK 编程式 Agent、策略、工具与本地模型]]
- 配置迁移：[[raw-antigravity-migration-guides|从 Claude Code、Codex 与 Cursor 迁移配置与插件]]
