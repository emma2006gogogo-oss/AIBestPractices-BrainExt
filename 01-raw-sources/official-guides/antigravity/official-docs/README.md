# Antigravity 官方权威文档库（`official-docs/`）

> 本目录属于 `01-raw-sources/` 原始数据层（**只读不可变**），在 `2026-12-05` 基于 Google Antigravity 官网全站索引 [`https://antigravity.google/llms.txt`](https://antigravity.google/llms.txt) 及其纯 Markdown 镜像（`.md` 后缀）完成系统筛选与结构化中文精编（严格忠于原文、零主观改写，全部保留精确命令、配置键与原文出处）。
>
> 人类精炼心得与实战指南请见：[Antigravity 工具精炼目录](../../../../02-curated-knowledge/02-tools/antigravity/README.md)。

---

## 一、入选权威文档清单（12 篇主题文档）

| 主题域 | 文档（相对路径） | 覆盖官方 `.md` 页面 | 核心内容 |
| :--- | :--- | :--- | :--- |
| **平台与模型** | [平台形态选型、快速上手与模型策略](./raw-antigravity-platform-and-models.md) | `docs/overview`, `getting-started`, `models`, `features`, `build-with-google` | 五大形态（App/CLI/IDE/Extensions/SDK）、模型矩阵与 Orchestrator 协同 |
| **工程基石** | [官方最佳实践：提示、上下文、Agent 与护栏](./raw-antigravity-learn-foundations.md) | `docs/learn`, `prompting`, `context-and-tokens`, `how-agents-work`, `verification-and-guardrails` | 提示四要素、20K Token 预算、七类 Agent 模式与四层验证防幻觉 |
| **CLI 工作流** | [CLI（agy）最佳实践、执行模式与无头自动化](./raw-antigravity-cli-best-practices.md) | `docs/cli/best-practices`, `modes`, `headless`, `conversations`, `prompting`, `using`, `reference`, `acp` | 六大 CLI 实践、`auto`/`plan` 模式、`agy -p` 流式协议与 `agy conversations` |
| **App 核心流** | [App 交互、@ 引用、Artifacts 与变更审阅](./raw-antigravity-app-core-workflows.md) | `docs/at-mentions`, `projects`, `artifacts`, `implementation-plan`, `walkthrough`, `artifact-review`, `review-changes`, `agent-settings`, `settings` | `@` 路径引用与 Quote、Worktree、Plan 审批、Git Review 与界面布局 |
| **指令与编排** | [斜杠命令、深度推理与多智能体编排](./raw-antigravity-orchestration-commands.md) | `docs/slash-commands`, `plan`, `boost`, `grill-me`, `goal`, `dynamic-workflows`, `swarm`, `teamwork`, `compact`, `learn`, `schedule`, `automation` | `/grill-me`、`/goal`、`/boost`、`/run-workflow`、`/swarm`、`/teamwork` 与定时任务 |
| **规则与技能** | [定制发现、Rules、Skills 与自定义 Subagents](./raw-antigravity-customization-rules-skills.md) | `docs/customization-discovery`, `rules`, `skills`, `subagents`, `migration/workflows-to-skills` | `.agents/` 一级扫描、Manifests、Rules 触发、Skills 负向触发与旧流迁移 |
| **扩展与协议** | [Hooks、MCP / MCP Apps、Plugins 与 Sidecars](./raw-antigravity-hooks-mcp-plugins.md) | `docs/hooks`, `mcp`, `mcp-apps`, `plugins`, `build-plugins`, `sidecars`, `marketplace` | 六大 Hook 契约、Lazy/Eager MCP、SEP-1865 MCP Apps、插件校验与 Sidecar |
| **权限与沙箱** | [Agent 权限治理与 OS 原生终端沙箱](./raw-antigravity-permissions-and-sandbox.md) | `docs/permissions`, `sandbox` | `Deny > Ask > Allow`、`action(target)` 语法、四档预设与 Linux/macOS/Win 沙箱 |
| **浏览器与 IDE** | [浏览器自动化验证与 IDE 扩展生态](./raw-antigravity-browser-and-ide.md) | `docs/browser`, `ide/browser`, `allowlist-denylist`, `extensions`, `tab`, `agent-side-panel`, `review-changes-editor` | 内置浏览器 vs Chrome MCP、安全护栏、七大编辑器扩展与 Supercomplete |
| **远程开发** | [Remote Agents、Remote Control 与 SSH 开发](./raw-antigravity-remote-and-ssh.md) | `docs/remote-agents`, `remote-control`, `ssh` | 云端托管环境、`/env-setup`、Network Secrets、守护进程与 OpenSSH 排障 |
| **Python SDK** | [Python SDK 编程式 Agent、策略与本地模型](./raw-antigravity-python-sdk.md) | `docs/sdk/overview`, `personas`, `tools`, `mcp`, `policies`, `subagents`, `structured-output`, `lifecycle`, `local-models` | `BuiltinTools`、声明式策略、`response_schema`、十大钩子与 LiteRT/Ollama |
| **迁移指南** | [从 Claude Code、Codex 与 Cursor 迁移配置](./raw-antigravity-migration-guides.md) | `docs/migration/claude-code`, `codex`, `cursor` | `/migrate-agent-settings`、`agy plugin import claude` 与 `.mdc`/TOML 转换规则 |

---

## 二、官方全站筛选与排除记录（基于 `llms.txt`）

为保持知识库高信噪比与长期可维护性，本次从 `https://antigravity.google/llms.txt` 全站索引（含核心页、产品页、用例页与全量文档）中**有意识排除**以下非最佳实践/强时效噪声页面：

- **营销、下载、定价与法务页**：`homepage`、`download`、`pricing`、`newsletter`、`press`、`privacy`、`terms`、`support`、`interest-form`、`product/*`、`use-cases/*` 目录营销页。
- **商业套餐与版本流水账**：`docs/changelog`、`releases`、`docs/plans`、`docs/pay-as-you-go`、`docs/workspace`、`docs/enterprise`、`docs/faq`。
- **单编辑器重复安装步骤与孤立微开关页**：VS Code / Visual Studio / Eclipse / JetBrains / Android Studio / Zed / Xcode 各编辑器独立安装指南、Browser Recordings / Separate Chrome Profile、CLI 单命令碎片页（`/agents`、`/changelog`、`/codesearch`、`/context`、`/credits`、`/diff`、`/effort`、`/permissions`、`/resume`、`/statusline`、`/title`、`/usage`、`/voice`、Vim Mode、CLI Troubleshooting、GCLI Migration）以及单一案例页（`build-3d-browser-world`、`firebase-studio-migration`、`voice-mode`、`jupyter-notebooks`、`screenshots`、`search`、`side-panel`、`remote-control` 细节重复部分等——其中核心规范已并入上表对应主题文档）。
