---
id: raw-antigravity-platform-and-models
title: Antigravity 官方指南：平台形态选型、快速上手与模型策略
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
models:
  - gemini
  - claude
tags:
  - official-docs
  - antigravity
  - overview
  - getting-started
  - models
  - features
summary: 依据 Google Antigravity 官方文档整理五大产品形态选型对比、安装与项目启动流程、核心平台能力支柱、模型矩阵与 Orchestrator 双模型协同策略。
source_url: https://antigravity.google/docs/overview.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: fa412221b0437b21b8a26aa397527c035bb355b9bcfd4d7646f0fbf9245999fb
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：平台形态选型、快速上手与模型策略

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 平台概览]] 与 [[antigravity-killer-workflows|Antigravity 杀手工作流]]。

## 核心结论

- **五大产品形态共用同一套 Agent Harness**：Antigravity App（桌面指挥中心 `v2.5+`）、Antigravity CLI（终端客户端 `agy v1.2+`）、IDE Extensions（覆盖 VS Code、JetBrains、Visual Studio、Zed、Xcode、Eclipse 六大类编辑器）、独立 Antigravity IDE 与 Antigravity Python SDK 共用同一个与 Gemini 协同训练的 Agent 底座与定制体系（Skills/Rules/MCP/Hooks）。
- **模型思考深度可按轮动态调节**：多数可调 Gemini 模型提供 `Low`、`Medium`（默认）、`High` 思考等级；**Gemini 4 Neon**（最高 512K 上下文）与 **Gemini 4 Hydrogen** 额外提供 **`Extra`**（CLI 中为 `xhigh`）深度推理预算。
- **Orchestrator 采用“规划-执行”同回合交接而非静态路由**：规划模型（默认 Gemini 4 Neon，亦可选 Gemini 4 Carbon 或 Claude Opus 5.5）先只读探索并制定方案与重规划条件，再交由执行模型（默认 Gemini 4 Hydrogen，亦可选 Gemini 4 Neon 或 Claude Sonnet 5.5）实施与验证；遇到连续两次失败或未决设计分歧时自动交还规划模型修复。
- **个人与企业双轨安全治理**：默认仅允许读写项目目录且终端命令在沙箱内执行；企业套件支持 Google Cloud SSO/BYOID、US/EU 数据驻留、VPC Service Controls（VPC-SC）、Cloud Audit 全量日志与零模型训练数据保证。

## 1. 产品形态与定位对比

| 产品形态 | 官方定位 | 核心交互与适用场景 | 认证与入口 |
| :--- | :--- | :--- | :--- |
| **Antigravity App** (`v2.5+`) | 独立桌面命令中心（由 Agent Manager 演进） | 并行编排多会话/多智能体团队、Visual Diff/Artifact 审阅、内置浏览器、`@` 引用、Voice Mode、Automations 与 SSH 远程窗口 | 个人 Google 账号（含角色引导与 **Knowledge Work** / **Software Engineering** 界面布局切换）或 **Use Business Account** |
| **Antigravity CLI** (`agy v1.2+`) | 键盘优先的终端客户端（TUI + Headless） | 本地 Shell、远程云环境、SSH 会话、CI/CD 管道及 `-p` 无头脚本化调用 | 安装：`~/.local/bin/agy`（macOS/Linux）或 `%LOCALAPPDATA%\agy\bin`（Windows）；支持 `agy -i` / `agy -p` |
| **IDE Extensions** | 原生嵌入主流编辑器的代理扩展 | 支持 VS Code (`1.90+`)、JetBrains (`2026.2.1+`)、Android Studio（ACP）、Visual Studio 2026 (`17.8+`)、Zed (`0.140.0+`)、Xcode (`27 beta 6+`)、Eclipse (`2026-06+`) | 统一使用 `oauth-personal` / `oauth-business` / `gemini-api-key` / `agent-platform` |
| **Antigravity IDE** | 基于 VS Code 的独立 AI-first 编辑器 | 右侧 **Agent** 侧边栏（`Cmd+L` / `Ctrl+L`）、Supercomplete/Tab-to-Jump、交互式计划与行内 Diff | macOS 12+ / Windows 10+ / Linux；独立更新渠道 |
| **Antigravity SDK** | 编程式 Python 3.10+ 运行时 | 将有状态 Agent Harness、声明式安全策略、MCP 工具与异步会话嵌入自建应用或评测管道 | `pip install google-antigravity`；支持 `GEMINI_API_KEY` 或 Vertex AI（`GOOGLE_GENAI_USE_VERTEXAI=True`） |

## 2. 快速上手与项目初始化要点

1. **Antigravity App 首次引导与布局（`v2.30.0+`）**：
   - 个人账号登录后可选择工作角色（Software Engineering、Knowledge Work、Data & Analytics、Science、Design、Other），决定初始 **Interface Layout**（**Software Engineering** 含 Git Worktree、变更审阅、终端与 Subagent 卡片；**Knowledge Work** 聚焦对话、文档、Artifacts 与目录输出，可在 **Settings > General > Interface Layout** 随时切换）。
   - 选择 **Software Engineering** 时，支持一键从 Claude Code、Codex、Cursor 与 Gemini CLI 导入 MCP 服务器、Skills、Rules 与指令文件。
   - App 内创建 **Project** 后可绑定多个本地文件夹，启动对话时在 Software Engineering 布局下可选 **Local mode**（当前目录）或 **New worktree mode**（隔离 Git worktree）；也可在项目外启动临时对话（运行于本地 scratch 目录）。
2. **Antigravity CLI (`agy`) 初始化**：
   - macOS / Linux 安装：`curl -fsSL https://antigravity.google/cli/install.sh | bash`，通过 `agy --version` 验证。
   - 首次启动交互式配置：配色方案、渲染模式（**Alt-Screen** 全屏缓冲或 **Inline** 终端历史流）以及仓库信任确认（Workspace trust）。
   - 未指定项目时运行在 `default-cli-project`；可通过 `--project=<project_id>`、`--new-project`、`/resume` 或 `/fork <project_id>` 管理项目归属。
3. **跨端共享核心特性一览**：
   - **Projects**：定义文件访问范围、项目级安全预设与持久化权限（App 支持多文件夹与 Git worktree）。
   - **Secure by default**：App 默认在 Terminal Sandbox 中无提示执行命令、沙箱外请求确认（**Auto** 预设自动评估安全可逆主机命令）；CLI 默认模式 `request-review`，`auto` 模式自动开启终端沙箱与工作区外只读。
   - **Orchestrator / Subagents / Dynamic Workflows / Swarm / Teamwork**：单会话双模型协同到多文件并行编排的完整梯度。
   - **Browser subagent**：个人账号 App (`v2.30.0+`) 支持内置浏览器并行标签页与人机接管；企业账号与 CLI 通过 `/browser` 驱动本地 Chrome (`v144+`) 的 Chrome DevTools MCP。
   - **Remote Control & Remote Agents**：前者通过浏览器远程控制本地工作站上运行中的 App/CLI 会话；后者将任务托付给 Google 托管的隔离云端环境（`antigravity.google.com`，Google AI Pro/Ultra 个人账号逐步开放）。
   - **扩展与集成**：统一支持 Rules、Skills (`SKILL.md`)、MCP、MCP Apps (SEP-1865)、JSON Hooks 与 Plugins（含 Marketplace 与 **Build with Google** 官方便携包）。

## 3. 模型矩阵、思考等级与 Orchestrator 策略

### 3.1 支持模型与套餐可用性

| 模型 | Free & Plus | Google AI Pro | Google AI Ultra | Enterprise | 核心说明 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Gemini 4 Neon** | ❌ | ✅† | ✅ | ✅ | 默认新对话模型（可用套餐中）；支持 `Low` / `Medium`（默认）/ `High` / `Extra`（CLI `xhigh`），上下文窗口最高 **512K tokens** |
| **Gemini 4 Carbon** | ❌ | ✅† | ✅ | ✅ | 共享 Gemini 配额；适用于需要极高单模型推理深度的复杂架构与跨仓迁移 |
| **Gemini 4 Hydrogen** | ✅ | ✅ | ✅ | ✅ | 全套餐可用，为 Free / Plus / 标准试用默认模型；同样支持 `Extra` (`xhigh`) |
| **Orchestrator** | ❌ | ✅† | ✅ | ✅‡ | 双模型规划-执行协同模式（Enterprise 固定为 Carbon High 规划 + Hydrogen High 执行） |
| **Gemini 4 Argon / 3.8 Flash / 3.7 Flash / 3.6 Flash / 3.1 Pro** | ❌ | ❌ | ❌ | ✅ | 仅企业版提供 |
| **Claude Sonnet 5.5 / Opus 5.5 (thinking)** | ❌ | ✅** | ✅ | ✅ | 仅限非试用期付费 Google AI Pro、Ultra 与 Enterprise |

> 注：`†` 含付费 Pro 及符合条件高端设备试用；`**` 仅限非试用付费 Pro；`‡` Enterprise 中 `gemini-pro-orchestrator` 固定配对且不支持自定义角色选择。此外，图像生成、UI 草图与架构图绘制由不可自定义的 **Nano Banana 2** 负责。

### 3.2 Orchestrator 双模型协同与选型原则

1. **Orchestrator 内部四阶段协作流**：
   - **Planner 只读规划**：每条消息先进入只读探索阶段，理清歧义并产出含重规划触发条件的实施计划（纯问答直接作答，已定小改动直接交接）。
   - **Executor 实施与验证**：由更快执行器（默认 **Gemini 4 Hydrogen**，可选 **Gemini 4 Neon** / **Claude Sonnet 5.5**）负责搜索、改文件、构建与测试。
   - **异常回退 Planner**：若同一验证步骤失败两次、接口行为与预期不符或遇计划未定分歧，执行器自动将控制权交还规划器修补计划。
   - **进度复核**：长任务或执行期间收到用户新消息时，由规划器核对进度并决定收尾或续行。
2. **CLI 选择与限制**：使用 `/model` 选中 **Orchestrator**（Pro/Ultra 可用左右键设 Planner、Tab 设 Executor 及其 effort），或启动时传 `--model "Orchestrator (Neon)"` / `agy models` 查看全部分辨符；因角色等级已在 `/model` 内配置，独立 `--effort` 与 `/effort` 不适用于 Orchestrator。
3. **官方场景选型建议**：
   - **Orchestrator（日常推荐默认）**：功能开发、Bug 修复、重构、多文件调试——兼顾顶级规划质量与更低延迟/Token 消耗。
   - **Gemini 4 Neon / Carbon（单模型全程高推理）**：从零设计复杂分布式系统、排查并发竞态条件、跨仓库大型迁移等每一步都需最高推理深度的场景。
   - **Gemini 4 Hydrogen（极速日常维护）**：依赖升级、代码去重、样板脚手架、明确函数的单元测试、文档更新与快速脚本。

## 4. Build with Google 官方插件套件概览

官方在 `antigravity-plugins-official` 货架与 `Build with Google` 中提供与 Google 各产品团队共建的集成插件（Bundled Skills + MCP + Rules），可通过 App **Customizations > Marketplace** 或 `agy plugin install <id>` 一键启用：

- **Cloud & Data**：Firebase Bundle (`firebase`)、Google Cloud Developer (`google-cloud-developer`)、Data Agent Kit Starter Pack (`data-agent-kit-plugin`)、Looker (`looker`)、Google Developer Knowledge (`google-developer-knowledge`)。
- **AI & Science**：Gemini API (`gemini-api`)、Google Antigravity SDK (`google-antigravity-sdk`)、Science 套件（`science-overview`、`genomics`、`structural-biology`、`scientific-literature`、`chemistry`）、Robotics (`robotics`)、Google Health Developer (`google-health-developer`)。
- **Web & Mobile & Workspace**：Chrome DevTools (`chrome-devtools-plugin`)、Modern Web Guidance (`modern-web-guidance-plugin`)、Android CLI (`android-cli-plugin`)、Dart & Flutter (`flutter`)、Google Maps Platform (`google_maps_platform`)、Google Home Developer (`google-home-developer`)，以及 Google Workspace 全家桶（`gdocs`、`gsheets`、`gslides`、`gdrive`、`gcalendar`、`gmail`）。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Choose your Antigravity | `https://antigravity.google/docs/overview.md` | 五大产品形态定位、核心能力支柱、功能对比矩阵与个人/企业部署层级 |
| Get started | `https://antigravity.google/docs/getting-started.md` | App/CLI/IDE/SDK 安装步骤、项目初始化、快捷键与基础命令 |
| Choose a model | `https://antigravity.google/docs/models.md` | 模型支持矩阵、思考等级（`Low`/`Medium`/`High`/`Extra`）、Orchestrator 协同机制与选型建议 |
| Antigravity features | `https://antigravity.google/docs/features.md` | App 与 CLI 共享特性（Projects/Sandbox/Browser/MCP/Plugins）及各端专属特性 |
| Build with Google | `https://antigravity.google/docs/build-with-google.md` | 官方共建生态插件套件清单与启用方式 |
