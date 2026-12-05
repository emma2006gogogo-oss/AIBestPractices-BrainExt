---
id: raw-antigravity-app-core-workflows
title: Antigravity 官方指南：App 核心交互、上下文引用、Artifacts 与变更审阅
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
tags:
  - official-docs
  - antigravity
  - app
  - artifacts
  - at-mentions
  - review-changes
  - settings
summary: 依据 Google Antigravity 官方文档整理 App 端 @ 引用与文本摘引、Projects 多目录与 Worktree 隔离、Artifacts 与 Plan 审批、Git Review 面板及分层设置体系。
source_url: https://antigravity.google/docs/artifacts.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: ce23b7680d6b6ac1da4532cb18b947aae1d8b969abb874f2f10bfd51f07350d3
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：App 核心交互、上下文引用、Artifacts 与变更审阅

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-killer-workflows|Antigravity 杀手工作流]]。

## 核心结论

- **`@` 引用传递路径而非全文，避免上下文膨胀**：无论 App 还是 CLI，`@` 文件/目录/行范围仅向 Agent 传递路径或行号区间，由 Agent 按需读取；而 `@rules:` 与 **Quote**（`Cmd+L`/`Cmd+I` 或 `Ctrl+L`/`Ctrl+I`）则直接附上对应规则或选中片段文本。
- **Project 抽象解除单仓库绑定**：单个 Project 可绑定多个本地文件夹（如前后端多仓协同），同时拥有独立隔离的 Settings 与 Permissions；Git 仓库支持 **Local mode**（直接改本地工作目录）与 **New worktree mode**（独立 Git worktree 防止并行冲突）。
- **Artifacts 支撑异步里程碑协同**：通过 **Implementation Plan**（计划审批与行内批注）、**Walkthrough**（完成摘要与浏览器截图/录屏）、Diff 与交互式 HTML 组件，用户无需盯紧每步工具调用即可在关键检查点把关纠偏。
- **内置 Git Review 与分层设置**：App 的 **Review** 面板支持按 **Uncommitted / Branch / Agent Edits** 与单轮变更审查 Diff、行内批注反馈并直接 Commit/Amend/Push；个人账号还可在 **Knowledge Work** 与 **Software Engineering** 两种界面布局间无缝切换。

## 1. `@` 上下文引用与 Quote 摘引机制

### 1.1 App 与 CLI 能力对照

| 上下文类型 | Antigravity App | Antigravity CLI | Agent 实际接收内容 |
| :--- | :--- | :--- | :--- |
| **文件与目录** | 输入 `@` 模糊搜索（或点 `+` → **Mentions**），也匹配当前会话 Artifact | 输入 `@` 模糊检索相对路径；工作区外以 `~/` 或 `/` 开头（仍受权限限制） | **完整路径**（不直接粘贴全文，Agent 按需读取） |
| **文件/Diff 选区** | 在侧栏文件或 Diff 选中行，点 **Quote**（`Cmd+L`/`Cmd+I` 或 `Ctrl+L`/`Ctrl+I`） | 不可用 | **文件路径 + 行号区间**（如 `bookmarks.js #L13-17`） |
| **Rules 规则** | `@rules:` 列出全部工作区与全局规则（含 `manual` 规则） | 不可用 | **规则全文** |
| **历史对话** | `@conversation:<关键词>` 按标题与内容搜索并引用 | 不可用 | **对话标题与 ID**（Agent 按需读取保存记录） |
| **回复/Artifact/网页/PDF 文本** | 选中文本后点 **Quote**（`Cmd+L` / `Ctrl+L`） | 不可用 | **所选完整文本** |
| **集成终端输出** | 选中终端输出点 **Quote** | 不可用 | **选中输出（最多末尾 8 KB）+ 终端名** |
| **向 Subagent 发消息** | 点击对应 Subagent 在其专属输入框发送（不可 `@` 选中，不可向已 Killed 者发送） | 以 `@<type>:<role> <消息>` 开头直接指令子 Agent（已结束的也可唤醒续接） | **直接路由至对应 Subagent 上下文** |

## 2. Projects 多目录工作区与隔离模型

1. **Workspace 与 Project 的演进差异**：旧 Workspace 强绑定单一本地仓库且共享全局设置；**Project** 支持同时绑定**多个本地文件夹或 Git Checkout**，并拥有独立隔离的 Settings、Permissions 与本地对话作用域（在 Remote Agents 中则改为绑定 GitHub 仓库、Google Drive 与上传文件）。
2. **Worktree 工作模式选型**：
   - **Local mode**：直接在当前工作目录修改，适合快速交互编辑或需要多 Agent 共享同一工作树的场景。
   - **New worktree mode**：为当前会话创建独立 Git worktree（混合本地目录与 Git 仓时，Git 仓建 worktree、非 Git 文件夹直接本地运行），适合复杂任务与并发 Agent 隔离，避免互相覆盖（注：**Knowledge Work** 界面布局默认直接在文件夹运行，不弹出 worktree 选择器）。
3. **CLI 项目参数**：默认归入 `default-cli-project`；支持 `agy --project=<project_id>`、`agy --new-project`、`--conversation=<conv_id>` 延续原项目，或会话内运行 `/fork <project_id>` 跨项目复制会话。

## 3. Artifacts 交付物与 Plan Review 审批流

1. **核心 Artifact 类型**：
   - **Implementation Plan**：规划阶段产出的技术改造蓝图，展示目标、拟修改文件与方案；支持选中任意段落点击 **Comment** 添加行内批注（顶部生成 `N Comments` 胶囊），既可带批注直接点 **Proceed**，也可发送消息要求先修订计划。
   - **Walkthrough**：任务完成后的交付摘要，列出 **Changes Made** 与 **Validation Results**（测试输出）；涉及浏览器或使用 `/plan` 时可内嵌截图与录屏。
   - **其他交付物**：Code Diffs、架构图、图片、浏览器录屏，以及 `/generative_ui` 生成的交互式 HTML 面板。
2. **Artifact Review Policy（Plan 审批策略）**：
   - **Request review（Settings 中显示为 `Always Ask`，推荐，CLI 为 `asks-for-review`）**：生成计划或 Diff 时暂停并请求人工审批与批注。
   - **Always proceed（CLI 为 `always-proceed`）**：允许连续执行，但**当显式使用 `/plan` 时，无论设置如何，Agent 始终会停下等待批准**。

## 4. Review Changes 变更审阅与 Git 内置流

### 4.1 App **Review** 面板

- **打开方式**：在 **Overview** 面板（`Cmd+Option+O` / `Ctrl+Alt+O`）点击 **Review**，或点击某轮回复下的 `N files changed` → **Review**（仅看该轮 **For Turn** 改动）。侧栏状态字母含义：`M`（Modified）、`A`（Added/Staged）、`U`（Untracked）、`D`（Deleted）、`R`（Renamed）。
- **三种对比视图**：**Uncommitted**（默认，分 **Staged Changes** 与 **Changes**，支持逐文件 Stage/Unstage/Discard；注意 **Discard unstaged changes 会立即生效且删除未跟踪文件**）、**Branch**（相对基线分支的全部改动）、**Agent Edits**（本会话 Agent 修改的所有文件，无论是否已提交）。
- **Diff 视图与行内反馈**：支持 Split/Stacked 切换、隐藏空白变更、搜索；悬停行点 `+` 或框选点 **Comment** 可附加行号反馈至下条消息（`Cmd+L`/`Ctrl+L` 仅引用行号）。
- **Git 提交与推送**：顶部 **Commit** 弹窗可勾选 **Include unstaged changes**，留空提交说明时自动生成 Commit Message；下拉菜单提供 **Amend** 与 **Push**（不执行强制推送）。

### 4.2 CLI `/diff` 查看器

- 运行 `/diff` 打开全屏查看器，左右键切换 **All Changes**、**Per Turn** 与 **Commit Tree**；光标定位代码行按 `c` 添加批注并回车，退出时按 `y` 将未发送批注作为下一条提示发给 Agent。

## 5. App / CLI / IDE 分层设置与界面布局

1. **App 四类设置作用域**（`Cmd+,` 或左下角 **Settings**；点击扩展/技能/MCP 请进左侧 **Customizations**）：
   - **Global settings**：**Interface Layout**、账号与遥测开关（**Enable Telemetry**）、**Global Permissions**（个人账号含 **Request Review / Default / Auto / Turbo** 预设；企业账号沿用旧版三段式设置）、**Appearance**、**Browser**（链接打开方式、下载路径、Actuation Rules）、**Models**（配额与 **Orchestrator Settings**）。
   - **Project settings**：绑定文件夹、Project 级权限预设覆盖（默认 **Inherit Global**）、积累的项目级持久化权限与本地 Customizations。
   - **Standalone conversations**：项目外会话在本地 scratch 目录运行，拥有独立设置与权限。
2. **两种 Interface Layout（`v2.30.0+` 个人账号可用，企业账号固定 Software Engineering）**：
   - **Software Engineering**：展示 Git worktree/分支、Review 面板、集成终端、Subagent 卡片、详细工具步骤与开发者设置项。
   - **Knowledge Work**：聚焦对话、文档、Artifacts 与文件夹输出，隐藏 Git/终端/代码 Diff 控件，权限提示转为自然语言摘要；两者底层共享完全相同的 Agent、模型、Skills、MCP 与 Plugins。
3. **Antigravity IDE 专属设置**：支持 **Terminal command auto execution**（`Request Review` / `Always Proceed`）、**Non-workspace file access**（默认仅项目目录与 `~/.gemini/antigravity-ide/`）、**Strict mode**（强制遵守 `.gitignore`、禁用工作区外访问、强制 URL 白名单/黑名单、强制开启终端沙箱并断网）与 macOS/Linux **Terminal sandboxing**。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Mentions and quoting | `https://antigravity.google/docs/at-mentions.md` | `@` 引用对象、Quote 文本/行号摘引与 Subagent 直连对话 |
| Projects | `https://antigravity.google/docs/projects.md` | Project 多目录绑定、Local vs Worktree 模式与 CLI 项目参数 |
| Artifacts | `https://antigravity.google/docs/artifacts.md` | Artifacts 类型、跨端审阅与人机交互纠偏机制 |
| Implementation plan | `https://antigravity.google/docs/implementation-plan.md` | 实施计划生成、行内批注与 Proceed 审批流 |
| Walkthrough | `https://antigravity.google/docs/walkthrough.md` | 任务完成 Walkthrough 摘要与内嵌浏览器截图/录屏 |
| Artifact review | `https://antigravity.google/docs/artifact-review.md` | Planning vs Fast 模式及 Plan Review Policy 策略 |
| Review changes | `https://antigravity.google/docs/review-changes.md` | App Review 面板（Uncommitted/Branch/Agent Edits/Commit）与 CLI `/diff` |
| Agent settings | `https://antigravity.google/docs/agent-settings.md` | Permission Presets（Request Review/Default/Auto/Turbo）与企业版旧策略对照 |
| Settings | `https://antigravity.google/docs/settings.md` | Global/Project/Standalone 分层、Interface Layout 对比、CLI `settings.json` 与 IDE Strict mode |
