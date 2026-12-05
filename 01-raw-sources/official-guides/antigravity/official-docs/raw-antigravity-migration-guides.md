---
id: raw-antigravity-migration-guides
title: Antigravity 官方指南：从 Claude Code、Codex 与 Cursor 迁移配置与插件
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - scientific-research
tools:
  - antigravity
models:
  - gemini
  - claude
  - gpt-and-codex
tags:
  - official-docs
  - antigravity
  - migration
  - claude-code
  - codex
  - cursor
summary: 依据 Google Antigravity 官方迁移文档整理从 Claude Code、Codex 与 Cursor 一键非破坏式迁移至 ~/.gemini/config/plugins/ 的规则映射、MCP 转换、CLI 插件导入与不可自动迁移项边界。
source_url: https://antigravity.google/docs/migration/claude-code.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: 2dc627c1ce6bfbd840a6b737b4479aa3ed04509c1d5199149b1367b54d629873
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：从 Claude Code、Codex 与 Cursor 迁移配置与插件

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-large-codebase-context-guide|Antigravity 中大项目上下文治理指南]]。

## 核心结论

- **非破坏式插件化迁移**：Antigravity App 内置 `/migrate-agent-settings` 技能（及新手引导的 **Bring over my setup from other Agentic Developer Tools**）将 Claude Code、Codex、Cursor 配置打包写入 `~/.gemini/config/plugins/<plugin-name>/`（默认 `migrated-settings`），**绝不修改或删除 `~/.claude/`、`~/.codex/` 或 `.cursor/` 原文件**，随时可在 **Customizations > Installed** 或用 `agy plugin disable/uninstall` 停用/回滚。
- **敏感凭据安全隔离**：迁移过程中绝不在对话输出明文密钥或 `Authorization` 头；所有 `${VAR}`、`bearer_token_env_var`、`env_http_headers` 与 `${env:VAR}` 自动转为插件 `mcp_config.json` 的 `variables` 声明并默认保持插件**禁用状态**，待用户于界面填入凭据后再启用。
- **三大共同迁移边界**：旧版 `/sse` MCP（无 Streamable HTTP）不会静默搬运（需升级或改用 `npx -y mcp-remote <url>`）；超过 **24 KB** 的单条规则文件会被上报提示拆分而非静默截断；同名 MCP 或内置 Agent 冲突自动加来源前缀（如 `claude-`、`codex-`）。
- **多工具共存替代方案**：Cursor 用户也可直接安装 Antigravity VS Code 扩展（共享 `~/.gemini/config/` 配置）；Antigravity 原生自动加载项目中的 `AGENTS.md`，无需单独迁移仓库内 `AGENTS.md`。

## 1. 三大工具迁移对照总表

| 源工具 | 触发方式 | 自动迁移来源与目标映射 | 不可自动迁移项 |
| :--- | :--- | :--- | :--- |
| **Claude Code** | App `/migrate-agent-settings`；已装插件用 CLI `agy plugin import claude`（仅用户级） | `~/.claude.json` & `.mcp.json` → `mcp_config.json`；`~/.claude/skills/*/SKILL.md` → `skills/`；`~/.claude/commands/*.md` → `skills/<cmd>/SKILL.md`（重写 `$ARGUMENTS`/`$1`）；`~/.claude/agents/*.md` → `agents/`；`~/.claude/CLAUDE.md` → `rules/claude.md` (`always_on`) | `~/.claude/settings.json` 中的 Hooks 与权限规则（工具名与语法不同）；旧 SSE MCP；`> 24 KB` 指令文件；`~/.claude/plugins/` 下的项目/本地级插件（需传目录路径单独导入） |
| **Codex** | App `/migrate-agent-settings` | `~/.codex/config.toml` (`[mcp_servers.<name>]`) → `mcp_config.json`；`~/.codex/skills/*/SKILL.md` → `skills/`；`~/.codex/prompts/*.md` → `skills/<prompt>/SKILL.md`；`~/.codex/AGENTS.md` → `rules/codex.md` (`always_on`) | 旧 SSE MCP；`> 24 KB` 的 `~/.codex/AGENTS.md`（仓内 `AGENTS.md` 原生支持，无需迁移） |
| **Cursor** | App `/migrate-agent-settings`（打开对应项目以扫描 `.cursor/`） | `~/.cursor/mcp.json` & `<workspace>/.cursor/mcp.json` → `mcp_config.json`；`<workspace>/.cursor/rules/*.mdc` → `rules/<rule>.md` | 仅存在 Cursor 应用 UI 数据库中的用户级全局规则；旧 SSE MCP；`> 24 KB` 的 `.mdc` 文件 |

## 2. 核心转换规则细节

### 2.1 Claude Code 工具与插件转换

- **Subagent 工具映射**：`Read`/`Glob`/`Grep` → `read_file`；`Edit`/`MultiEdit` → `edit_file`；`Write` → `write_file`；`Bash` → `run_command`, `manage_task`；`WebSearch`/`WebFetch` → `search_web`；移除 `model` 与 `color`，设 `subagent: true`、`mainAgent: false`。内置冲突名（`self`、`browser`、`research`、`deepagent`、`review-agent`）加 `claude-` 前缀。
- **CLI 插件导入**：`agy plugin import claude`（支持 `--force` 重导，或 `agy plugin import` 同时导入 Claude Code 与 Gemini CLI，亦可传本地插件目录路径）自动转换 `.claude-plugin/plugin.json`、`skills/`、`commands/*.md`、`.mcp.json`（解析 `${CLAUDE_PLUGIN_ROOT}`）与支持的 Hooks 事件到 `hooks.json`。

### 2.2 Codex `config.toml` MCP 转换

- Stdio 字段（`command`、`args`、`env`、`cwd`，相对或 `~`/`$HOME` 转为绝对路径）与 Remote HTTP（`url`、`http_headers` → `headers`）直接映射。
- `bearer_token_env_var = "API_TOKEN"` 转为 `"Authorization": "Bearer ${API_TOKEN}"` 并在 `variables` 中自动生成对应配置项；`env_http_headers` 同理转为 `${X}` + `variables`。

### 2.3 Cursor `.mdc` 规则触发映射

| Cursor `.mdc` Frontmatter | Antigravity Rule Trigger | 转换规则说明 |
| :--- | :--- | :--- |
| `alwaysApply: true` | `trigger: always_on` | 每轮加载 |
| 非空 `globs` | `trigger: glob` | YAML 数组展平为逗号分隔字符串；展开花括号（如 `**/*.{ts,tsx}`）；相对路径加 `**/` 前缀 |
| 非空 `description`（无 `globs`） | `trigger: model_decision` | 任务匹配时按需加载 |
| 三者均无 | `trigger: manual` | 仅手动引用时触发 |

> 注意：若工作区级的 `.cursor/mcp.json` 或 `.cursor/rules/` 被导入到全局插件 `migrated-settings`，将作用于所有工作区；可在导入确认阶段选择排除并改放到当前仓库 `.agents/rules/`。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Migrate from Claude Code | `https://antigravity.google/docs/migration/claude-code.md` | App 内置迁移、工具名映射、CLI `agy plugin import claude` 与限制 |
| Migrate from Codex | `https://antigravity.google/docs/migration/codex.md` | `config.toml` MCP/凭据转换、Skills/Prompts/`AGENTS.md` 迁移 |
| Migrate from Cursor | `https://antigravity.google/docs/migration/cursor.md` | `.cursor/mcp.json`、`.mdc` 触发器映射与 Cursor 内装扩展方案 |
