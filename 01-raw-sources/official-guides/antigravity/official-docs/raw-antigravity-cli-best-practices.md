---
id: raw-antigravity-cli-best-practices
title: Antigravity 官方最佳实践：CLI（agy）核心工作流、执行模式与无头自动化
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - scientific-research
  - data-analysis
tools:
  - antigravity
models:
  - gemini
tags:
  - official-docs
  - antigravity
  - cli
  - best-practices
  - headless
  - modes
  - acp
summary: 依据 Google Antigravity CLI 官方文档整理终端工作流六大最佳实践、四大执行模式切换与持久化、Headless 无头自动化与流式 JSON 协议、会话生命周期管理及 ACP 集成参考。
source_url: https://antigravity.google/docs/cli/best-practices.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: 56cf29ed43420723ff588a3146ee57013c8223808a7594c266160fa5a905c2b8
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方最佳实践：CLI（agy）核心工作流、执行模式与无头自动化

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity CLI 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-killer-workflows|Antigravity 杀手工作流]]。

## 核心结论

- **CLI 最高效实践是建立本地验证闭环（Verification Loops）**：确保工作区存在测试套件（无测试则先让 Agent 编写），并在提示词中要求改动后运行本地测试、构建或格式化脚本，触发“执行 → 读取失败输出 → 自动修复”闭环。
- **复杂任务严格分段为 Explore → Plan → Execute**：先只读探索代码定位接口，再输出 Implementation Plan Artifact 并审批，最后才执行编辑。
- **四种执行模式覆盖不同信任梯度**：`Shift+Tab` 可在 `default`、`accept-edits`、`auto`（自 `v1.5.7` 起在支持平台和个人账号上默认启用，自动开启终端沙箱）与 `plan` 间无缝循环切换。
- **Headless 模式（`agy -p`）原生适配脚本与 CI**：将正文写至 `stdout`、诊断信息写至 `stderr`，支持 `--output-format json` / `stream-json`、`--json-schema` 结构化约束及 `--input-format stream-json` 单进程多轮交互；所有 `permissions` 的 allow/ask/deny 规则在所有模式下保持优先裁决权。

## 1. CLI 官方六大最佳实践

1. **建立本地验证闭环**：提示词中显式附带本地可运行命令（如 `Implement feature X in main.py. Run npm test afterward to verify the build.`），让 Agent 自动观察测试与诊断结果并自愈。
2. **先探索、再规划、最后执行**：在写任何修改前先让 Agent 解释现有路由或接口定义并产出 Implementation Plan Artifact，人工审阅后再授权写入。
3. **高保真上下文指示**：
   - 输入 `@` 自动补全并插入精确文件或目录路径（Agent 只收到路径，按需读取）；以 `@<subagent-name>` 开头可直接向对应子 Agent 发消息。
   - 调试 UI 或渲染缺陷时，用 `Ctrl+V`（或 `Alt+V`）直接粘贴剪贴板截图/录屏（支持 PNG/JPEG/GIF/WebP/BMP/TIFF/SVG 与 MP4/MOV/WebM/AVI）。
   - 多行指令可用 `Shift+Enter`、`Ctrl+J`、行尾 `\` + `Enter`，或空输入框按 `Ctrl+G` 调起 `$EDITOR`。
4. **工作区规则与结构化权限**：
   - 在工作区根目录创建 `GEMINI.md` 或 `AGENTS.md`，写入目录规范、风格与测试命令。
   - 个人可用平台推荐开启 `auto` 模式；否则在 `~/.gemini/antigravity-cli/settings.json` 中按风险级别设定 `toolPermission`（`request-review` / `proceed-in-sandbox` / `strict`）并配合 `"enableTerminalSandbox": true`。
5. **主动管理 TUI 会话**：
   - **尽早打断**：发现跑偏立即按 `Esc` 中断并回到干净提示框。
   - **回滚状态**：用 `/rewind`（`/undo`）选择消息节点回退历史；**注意在 CLI 中 `/rewind` 会同时回退该节点之后的文件改动**（与 App 不同，CLI 无“仅回退对话不还原文件”选项）。
   - **里程碑压缩**：探索结束或阶段完成后执行 `/compact [next-step]` 生成摘要检查点，再继续推进。
   - **安全分支试错**：用 `/fork`（或 `/fork <project_id>`）复制当前对话线程在独立会话中试错（注：`/fork` 克隆会话线程但不克隆 Git 文件系统，隔离文件改用 Git 分支），失败后用打印出的 `/resume <conversation-id>` 切回稳态主线。
6. **脚本化与并发扇出**：日常 Git hook / CI 接入使用 `agy -p`；大规模跨文件扫查委派并发后台 Subagents，通过 `/agents`、`Alt+J`（跳转待批 Subagent）、`Ctrl+K`（原地批准）协作。

## 2. 执行模式对比与配置（Execution Modes）

| 模式 | 行为边界 | 适用场景 | 持久化/参数 |
| :--- | :--- | :--- | :--- |
| **`default`** (`request-review`) | 修改/新建文件前暂停展示高亮 Diff（按 `1`/`2`/`Tab` 反馈/`f` 全屏），执行命令前逐项询问 | 常规开发、高敏代码评审、谨慎重构 | `"agentMode": ""` |
| **`auto`**（可用环境默认 `v1.5.7+`） | 自动批准工作区内文件编辑；支持工作区外文件只读（`v1.5.14+`，工作区外写入仍需确认）；默认在 OS 沙箱内运行命令，沙箱外命令自动安全评估（安全可逆放行，高危/不可逆询问）。**仅限个人账号且依赖 Terminal Sandbox**（macOS/Linux `v1.3.5+`、Windows 11 24H2+ `v1.4.4+`） | 高流畅度日常自治开发，减少安全操作确认打断 | `--mode=auto` / `"agentMode": "auto"` |
| **`accept-edits`** | 自动批准工作区内新建与编辑（含子 Agent 写入），但所有终端命令仍询问 | 信任代码编辑但需逐条审查 Shell 命令 | `--mode=accept-edits` / `"agentMode": "accept-edits"` |
| **`plan`** | 自动在提示词前注入 `/plan`，先只读检索并输出结构化实施大纲待批后再编码 | 陌生架构探索、跨多文件复杂特性设计 | `--mode=plan` / `"agentMode": "plan"` |

> 注意：`permissions` 中的显式 allow/ask/deny 规则、`--dangerously-skip-permissions`（`always-proceed`）与 `strict` 始终优先于执行模式。废弃的 `/planning` 与 `/fast` 命令已在 `1.1.0` 移除；CLI 使用 `--mode` 而非 `--permission-mode`。

## 3. Headless 无头模式与流式协议

### 3.1 基础调用与输出格式

- **单次运行**：`agy -p "<prompt>"`（别名 `--print`、`--prompt`）。默认使用缓存登录态；CI 无终端环境未提前登录会立即以 `authentication required` 失败退出。
- **`--output-format` 三种形态**：
  - `text`（默认）：纯文本响应输出到 `stdout`。
  - `json`：结束时输出单行 JSON 信封，包含 `conversation_id`、`status`（`SUCCESS`/`ERROR`/`CANCELED`/`INTERRUPTED`/`INVALID`/`WAITING`/`RUNNING`）、`response`、`error`、`duration_seconds`、`num_turns`、`usage`（含 `thinking_tokens`、`cache_read_tokens`）及启用 `--json-schema` 时的 `structured_output`。
  - `stream-json`：NDJSON 事件流，依次发射 `init`（`cwd`/`tools`/`permission_mode`/`model`/`agent`）、若干 `step_update`（`ACTIVE`/`DONE`，含 `text_delta`、`tool_info`、`subagent_info`）与最终 `result`。
- **结构化约束与续聊**：`--json-schema` 接受 JSON Schema 字符串、`.json` 文件路径或基本类型名；`--continue` (`-c`) 续接最近会话，`--conversation <id>` 续接指定会话；`--model <slug>` 与 `--effort <level>` 在指定未知模型时直接报错退出（退出码非 0），避免 CI 静默降级。

### 3.2 `--input-format stream-json` 单进程多轮交互

- 必须同时配合 `--output-format stream-json`（**不要**与 `json`/`text` 混用，也**不要**同时传 `-p`，也**不要**向流内发送 `/model` 或 `/usage` 等 TUI 命令）。
- 通过 `stdin` 逐行写入 `{"event":"user","message":{"content":"..."}}`（`content` 支持字符串或 `[{"type":"text","text":"..."}]`），每轮等待收到 `result` 事件后再发下一条；结束时关闭 `stdin` 即可优雅退出（`0`）。
- 注意：`result` 中的 `response` 仅代表当前轮，而 `num_turns`、`usage` 与 `duration_seconds` 为**整个会话累计值**。

### 3.3 无头模式权限策略

- 无头模式下无法交互询问，需要审批的工具操作会被软拒绝（打印提示至 `stderr` 并退出 `0`）。
- 建议在 `~/.gemini/antigravity-cli/settings.json` 的 `permissions.allow` 中用 `action(target)`（如 `command(git)`、`command(regex:npm run (build|lint|test))`、`write_file(/tmp/build-output)`）预先授权；仅在完全受信任的隔离环境下使用 `--dangerously-skip-permissions` 与 `--print-timeout 15m`。

## 4. 会话全生命周期管理（TUI 与 `agy conversations`）

- **工作区隔离**：CLI 按当前工作目录（CWD）自动隔离会话历史，`/resume`（Ctrl+F 可切换平铺或按工作区分组）默认只展示当前仓库关联对话。
- **离线磁盘运维（`agy conversations`）**：
  - `agy conversations list [--sort size|age] [--limit N]`：只读查看已保存会话的 ID、大小（含 SQLite WAL）、状态（`active`/`idle`）与标题。
  - `agy conversations clean [--older-than 30d] [--keep-recent 10] [--min-size 100MB] [--dry-run] [--yes]`：按规则或指定 ID 删除旧对话及其子 Agent 树（自动跳过其他进程中的 `active` 会话，先删子再删父）。
  - `agy conversations compact [--dry-run] [--undo <id>] [--delete-backups]`：离线去重并压缩 `>= 10 MB` 且 10 分钟内未修改的空闲 SQLite 会话，原文件保留在 `conversations_precompact/` 中可随时 `--undo` 恢复，确认无误后再 `--delete-backups`。所有操作均保留用户 Artifacts。

## 5. 常用斜杠命令、快捷键、Flags 与 `settings.json` 速查

- **高频斜杠命令**：`/plan`、`/grill-me`、`/goal`、`/boost`、`/swarm`、`/teamwork`、`/browser`、`/btw`、`/compact`、`/context`、`/codesearch` (`/cs`)、`/diff`、`/effort`、`/model`、`/permissions`、`/plugin`、`/mcp`、`/hooks`、`/skills`、`/learn`、`/schedule`、`/remote-control`、`/agents`、`/tasks`、`/usage`、`/voice`。
- **关键快捷键**：`Esc`（中断/关闭浮层）、`Ctrl+C`（中断当前轮，连按两次退出）、`Ctrl+D`（空输入框退出）、`Shift+Tab`（切换执行模式）、`Ctrl+R`（打开 Artifact Review，面板内 `Shift+A` 全部批准）、`Ctrl+O`（展开/折叠工具轨迹）、`Ctrl+G`（命令审批时编辑命令；空输入时调起外置 `$EDITOR`）、`Alt+J` / `Ctrl+K`（跳转/快速批准子 Agent）、`Alt+S` / `Alt+X`（全屏打开/关闭 Swarm 消息板）、`Ctrl+L`（清屏）、`F5`（语音听写）。
- **常用子命令与 `settings.json` 核心键**：
  - 子命令：`agy acp`、`agy agents`、`agy conversations`、`agy mcp`、`agy plugin`、`agy models`、`agy remote-control`、`agy mic-serve`、`agy update`。
  - `settings.json`（支持 `"$schema": "https://antigravity.google/schemas/v1/settings.json"`）：`agentMode`、`toolPermission`、`enableTerminalSandbox`、`allowNonWorkspaceAccess`、`artifactReviewPolicy`、`colorScheme`、`altScreenMode`、`verbosity`、`editorMode`（`default`/`vim`）、`queuedMessages`（`queue`/`send-immediately`）、`permissions`、`sandboxProxy`、`statusLine`、`title`。
- **ACP 协议（`agy acp`）**：以 JSON-RPC over stdio 启动 ACP 服务，让 Zed、JetBrains IDEs、Android Studio、Xcode 等编辑器在原生聊天面板直接调用与终端完全一致的 `agy` Agent、工具与配置。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| CLI best practices | `https://antigravity.google/docs/cli/best-practices.md` | CLI 六大工程最佳实践（验证闭环、探索规划执行、环境配置与会话控制） |
| Choose an execution mode | `https://antigravity.google/docs/cli/modes.md` | `default` / `accept-edits` / `auto` / `plan` 模式行为、限制与持久化 |
| Headless mode | `https://antigravity.google/docs/cli/headless.md` | `-p` 无头模式、`json`/`stream-json` 协议、`--json-schema` 与 CI 脚本范式 |
| Managing conversations | `https://antigravity.google/docs/cli/conversations.md` | 会话作用域、`/fork`、`/rewind` 与 `agy conversations list/clean/compact` |
| Prompting and interaction | `https://antigravity.google/docs/cli/prompting.md` | 提示框操作、多行输入、`$EDITOR` 编辑与多媒体粘贴 |
| CLI settings and tips | `https://antigravity.google/docs/cli/using.md` | `settings.json`、`/config`、`keybindings.json` 与快捷技巧 |
| CLI commands | `https://antigravity.google/docs/cli/reference.md` | 全量斜杠命令、快捷键、CLI Flags、子命令与 `settings.json` 键表 |
| Agent Client Protocol (ACP) | `https://antigravity.google/docs/cli/acp.md` | `agy acp` 在外部编辑器中的 JSON-RPC 集成方式 |
