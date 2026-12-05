---
id: raw-antigravity-hooks-mcp-plugins
title: Antigravity 官方指南：Hooks 确定性拦截、MCP / MCP Apps、Plugins 与 Sidecars
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - scientific-research
  - product-design
  - data-analysis
tools:
  - antigravity
models:
  - gemini
tags:
  - official-docs
  - antigravity
  - hooks
  - mcp
  - mcp-apps
  - plugins
  - sidecars
  - marketplace
summary: 依据 Google Antigravity 官方文档整理 Hooks 生命周期事件与 stdin/stdout JSON 契约、MCP 配置与 Lazy/Eager 加载及 OAuth 鉴权、MCP Apps (SEP-1865) 宿主扩展、Plugins 打包发布校验与 Sidecars 守护机制。
source_url: https://antigravity.google/docs/hooks.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: e0dae9cc42450f234c49328a1261b7ddff37d8d3a1422d27c7266a287086ac42
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：Hooks 确定性拦截、MCP / MCP Apps、Plugins 与 Sidecars

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-large-codebase-context-guide|Antigravity 中大项目上下文治理指南]]。

## 核心结论

- **Hooks 提供确定性生命周期拦截**：配置于 `.agents/hooks.json`（工作区）或 `~/.gemini/config/hooks.json`（全局），支持 `SessionStart`、`PreToolUse`、`PostToolUse`、`PreInvocation`、`PostInvocation` 与 `Stop` 六大事件；通过 `stdin`/`stdout` JSON 通信，支持硬拦截（`deny`）、重写参数（`overwrite`）与阻止提前结束（`Stop` 返回 `continue`）。
- **MCP 默认 Lazy Loading 省上下文**：连接 MCP 服务器后默认仅将工具列表与磁盘 Schema 路径注入提示词，Agent 按需读取 `<app-data-dir>/mcp/<serverName>/<toolName>.json` 并经 `call_mcp_tool` 调用；仅高频核心工具应配置 `"eager": true`（直接暴露 `mcp_<server>_<tool>`）。远程服务须使用 Streamable HTTP（不支持旧 HTTP+SSE）。
- **MCP Apps 为工具附加隔离交互式 HTML 视图**：基于开放协议 `io.modelcontextprotocol/ui`（SEP-1865）与扩展 `com.google.antigravity/ui`，在 App 端支持对话内联卡片、侧栏 `aux_pane`、全屏 `global` 与自定义文件查看器 `file` 入口，在 CLI/IDE 等无 UI 端自动退化为纯文本 `content`。
- **Plugins 一体化打包与严格校验**：单个插件可打包 Skills、MCP、Subagents、Rules 与 Hooks，使用 `${PLUGIN_ROOT}` / `${PLUGIN_DATA}` 消除绝对路径硬编码，发布前用 `agy plugin validate --strict` 校验并在多工具仓中通过 `--json` 过滤已知的 `.mcp.json` / 根 `AGENTS.md` 告警。

## 1. Hooks 确定性生命周期契约

### 1.1 配置文件位置与匹配规则

- **位置**：工作区 `.agents/hooks.json`、全局 `~/.gemini/config/hooks.json` 或插件 `<plugin-root>/hooks.json`（注：CLI 不会加载 `settings.json` 中的 `hooks` 键；命令钩子工作目录默认为 `<plugin-root>` 或对应环境，超时默认 `30s`）。
- **Matcher 目标**：`PreToolUse` 与 `PostToolUse` 按**现行精确工具名正则**匹配（如 `run_command`、`read_file`、`write_file`、`edit_file`、`call_mcp_tool|mcp_.*`、`browser_.*`），不会重写旧版工具名（如 `view_file`）；`SessionStart`、`PreInvocation`、`PostInvocation`、`Stop` 直接使用扁平处理器数组，忽略 `matcher`。

### 1.2 六大事件与 `stdout` JSON 响应协议（必须退出码 `0`）

| 事件 | 触发时机 | 关键输入字段（`stdin`） | 关键输出字段（`stdout`）与作用 |
| :--- | :--- | :--- | :--- |
| **`SessionStart`** | 会话首次模型调用前 | 通用字段（`conversationId`、`workspacePaths`、`transcriptPath`、`artifactDirectoryPath`、`modelName`、`lastUserInput`、`cwd`） | 可选 `injectSteps`（注入初始 `systemMessage` 等） |
| **`PreToolUse`** | 工具执行前 | `toolCall`（`id`/`name`/`args`）、`stepIdx` | **必填 `decision`**：`allow` / `auto_approve` / `deny` / `ask` / `force_ask` / `deny_unless_prior_grant`；可选 `reason`、`overwrite`（顶层浅合并改写参数）、`permissionOverrides` |
| **`PostToolUse`** | 工具完成后 | `toolCall`、`stepIdx`、`error`（不含工具返回正文） | 返回 `{}`（用于审计日志或后置格式化） |
| **`PreInvocation`** | 每次模型调用前 | `invocationNum`、`initialNumSteps` | `injectSteps`（`systemMessage`/`userMessage`/`errorMessage`）；`terminationBehavior: "terminate"` 可直接拦截本轮（注意重复注入会累积占满上下文） |
| **`PostInvocation`** | 每次模型调用后 | 同 `PreInvocation` | `injectSteps`；`terminationBehavior`（`"force_continue"` / `"terminate"`） |
| **`Stop`** | 执行循环拟结束时 | `executionNum`、`terminationReason`、`fullyIdle`、`continuationActive` | **必填 `decision`**：`"continue"` + `reason` 可阻断结束并重入循环（注意检查 `continuationActive` 防死循环） |

> 注：非 `0` 退出码会被记为 Hook 执行错误并按 Fail-open 忽略，阻断操作必须以退出码 `0` 输出合法 JSON。

## 2. Model Context Protocol（MCP）配置与鉴权

### 2.1 管理入口与 `mcp_config.json` 规范

- **配置文件**：全局 `~/.gemini/config/mcp_config.json`、工作区 `<workspace>/.agents/mcp_config.json`、插件 `<plugin-root>/mcp_config.json`（工作区与全局重名时以已运行服务为准）。
- **CLI 管理**：交互面板 `/mcp` 或终端命令 `agy mcp add|remove|list|enable|disable`（本地 stdio 带连字符参数前加 `--`，如 `agy mcp add -e GITHUB_PERSONAL_ACCESS_TOKEN=ghp_<your-token> github -- npx -y @modelcontextprotocol/server-github`；远程 HTTP 用 `--type http -H "Authorization: Bearer ..."`）。
- **核心属性**（`mcpServers.<name>`）：
  - 传输：`command` + `args` + `env` + `cwd`（本地 stdio）或 `serverUrl` / `url` + `headers`（远程 **Streamable HTTP**，不支持旧 SSE 与 `httpUrl`/`sseUrl`）。
  - 过滤与加载：`disabled`、`enabledTools`、`disabledTools`、`tools.<toolName>.eager`（`true` 时预注册为 `mcp_<server>_<tool>`）、`tools.<toolName>.background`（`"off"`/`"always"`）。
  - 超时：`timeoutSeconds`（默认连接 300s、单次调用 180s；`-1` 关闭限制）。支持服务端 `notifications/tools/list_changed` 动态刷新。

### 2.2 三类官方鉴权机制与权限语法

1. **Google ADC**：`"authProviderType": "google_credentials"`（仅对 `*.googleapis.com`、`*.google.com`、`localhost`、`unix://` 附加本地 `gcloud auth application-default login` 凭据）。
2. **OAuth 2.0 (PKCE)**：按顺序匹配 `oauth.clientId`/`clientSecret` → **CIMD**（`https://antigravity.google/oauth/client-metadata.json`，仅本地端支持，Remote Agents 不支持）→ **DCR**（RFC 7591）。本地端回调 `https://antigravity.google/oauth-callback`（`Google Antigravity`），Remote Agents 回调 `https://antigravity.google.com/oauth/callback`（`Google Antigravity Remote`）。Token 保存在 `~/.gemini/antigravity/mcp_oauth_tokens.json`。
3. **权限控制**：默认 Ask；可在 Permissions 配置 `mcp(server/tool)`、`mcp(server/*)` 或 `mcp(*)`。
4. **Google Developer Knowledge MCP**：官方提供的只读文档检索插件（`search_documents`、`get_documents`、`answer_query`），使用 Google 账号鉴权无需 API Key，可用于实时核查 Google Cloud / Gemini / Antigravity 最新接口。

## 3. MCP Apps（交互式 HTML 扩展）

- **标准与入口**：App (`v2.34.0+`) 广告 `io.modelcontextprotocol/ui` 与 `com.google.antigravity/ui`。在工具 `_meta` 中声明 `ui.resourceUri`（`ui://...` 单文件 HTML）即可渲染内联卡片（高度上限 `800 px`，`100 ms` 无回传高度则回退 `150 px`）；追加 `_meta["com.google.antigravity/ui"].entrypoints` 可配置 `aux_pane`（侧栏）、`global`（左栏全屏）与 `file`（自定义文件后缀查看/编辑器，通过 `antigravity-file://<uuid>/...` 读写且始终对模型隐藏）。
- **宿主边界限制**：HTML 与文件读写上限 **`10 MiB`**，持久化 `CallToolResult` 上限 **`1 MiB`**，单视图并发 `tools/call` 上限 **`4`**，后台隐藏 Frame 最多保留 **`5`** 个（LRU），iframe 默认 CSP 断网且无持久化存储，关闭时不发送 `ui/resource-teardown`（需即时落盘）；非 UI 客户端（CLI/IDE）忽略前端视图并直接消费 `content` 纯文本。

## 4. Plugins 打包、Marketplace 与 Sidecars

### 4.1 Plugins 打包规范与验证（`agy plugin`）

- **结构与清单**：根目录放 `plugin.json`（多工具仓放 `.antigravity-plugin/plugin.json` 优先覆盖），必填 `name`（小写 `kebab-case`；发布 Marketplace 还需 `displayName`、`description`、`version`、`logo` 1:1 图标、`author`，推荐 `suggestedPrompts` 最多 3 条与 `README.md`）。MCP 配置内请用 `${PLUGIN_ROOT}`、`${PLUGIN_DATA}` 与用户配置变量 `${VARIABLE_NAME}`（`mcpServers.<server>.variables`）。
- **管理与导入**：Marketplace 分官方货架 `antigravity-plugins-official` 与合作方 `antigravity-plugins-partners`，App（**Customizations > Marketplace / Installed**）与 CLI（`/plugin` 或 `agy plugin install|enable|disable|uninstall|list|import`）双向同步；本地开发用 `agy plugin validate --strict ./my-plugin` 校验，多工具共仓可用 `agy plugin validate --json` 过滤预期的 `.mcp.json` / 根 `AGENTS.md` 告警。

### 4.2 Sidecars 与后台守护（Antigravity App）

- **发现路径**：`~/.gemini/config/sidecars/<id>/sidecar.json` 或插件内 `sidecars/<name>/sidecar.json`，需在 `~/.gemini/config/config.json` 的 `sidecars.<id>.enabled: true` 显式启用。
- **配置要点**：二选一设置 `command`（配合 `args`、`env`、`restart_policy`: `always`/`on-failure`/`never`）或 `builtin: "schedule"`（Cron 表达式前可加 `CRON_TZ=<IANA zone>`，搭配 `agentapi new-conversation` / `send-message` 驱动 Automations）；运行时数据、日志与事件落盘在 `~/.gemini/antigravity/sidecar_data/<sidecarId>/`。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Hooks | `https://antigravity.google/docs/hooks.md` | `hooks.json` Schema、六大事件与完整 `stdin`/`stdout` JSON 协议 |
| Model Context Protocol (MCP) | `https://antigravity.google/docs/mcp.md` | `mcp_config.json`、`agy mcp`、Lazy/Eager 加载、超时与 OAuth/ADC 鉴权 |
| MCP Apps | `https://antigravity.google/docs/mcp-apps.md` | SEP-1865 协议、`aux_pane`/`global`/`file` 入口与宿主安全限制 |
| Plugins | `https://antigravity.google/docs/plugins.md` | 插件组件能力、`agy plugin` 命令与 App/CLI/IDE 管理流程 |
| Build plugins | `https://antigravity.google/docs/build-plugins.md` | `plugin.json` Schema、环境变量、`agy plugin validate` 与上架清单 |
| Sidecars | `https://antigravity.google/docs/sidecars.md` | `sidecar.json`、`config.json` 启用、`schedule` 内置调度与 `agentapi` |
| Marketplace | `https://antigravity.google/docs/marketplace.md` | Marketplace 浏览、凭据设置、深链接与 `/plugin` 交互操作 |
