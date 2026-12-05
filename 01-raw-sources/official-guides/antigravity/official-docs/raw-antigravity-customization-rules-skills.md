---
id: raw-antigravity-customization-rules-skills
title: Antigravity 官方指南：定制发现机制、Rules 规则、Agent Skills 与自定义 Subagents
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - scientific-research
  - research-and-writing
  - data-analysis
tools:
  - antigravity
models:
  - gemini
tags:
  - official-docs
  - antigravity
  - customization
  - rules
  - skills
  - subagents
summary: 依据 Google Antigravity 官方文档整理定制项作用域与发现优先级（含 Discovery Manifests）、Rules 四种触发与预算约束、Agent Skills 渐进披露与负向触发最佳实践、Custom Subagents 配置及旧 Workflows 迁移规范。
source_url: https://antigravity.google/docs/customization-discovery.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: 0de33b78a4d1ab24675d0d7721ea4d504ba483f4d7672aa4fa4575c9fbbcce3c
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：定制发现机制、Rules 规则、Agent Skills 与自定义 Subagents

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-large-codebase-context-guide|Antigravity 中大项目上下文治理指南]]。

## 核心结论

- **向上遍历 + 一级浅扫描**：Antigravity 从工作区目录向上扫描至仓库根（`.git` 所在目录），加载沿途 `AGENTS.md`、`GEMINI.md` 与 `.agents/`（兼容 `.agent/` / `_agents/`），但**不向下递归子目录**且每个定制目录仅扫描**一级深度**；跨目录或深层目录需借助 `skills.json`/`rules.json`/`agents.json`/`plugins.json` 清单加载。
- **双轨严格预算**：`always_on` 与全局规则共享 **20,000 tokens** 总预算（单文件上限 **24 KB**，超限从大文件起降级为指针）；Skills、Custom Subagents、Workflows 与 MCP 工具共享另一套 **20,000 tokens** 定制预算。
- **Skills 遵循渐进式披露与负向触发**：每轮仅注入 `name` 与 `description`，命中后再读 `SKILL.md`（单次读上限 800 行 / 45 KiB；预加载正文截断上限 24 KB）；当技能库变大时，在 `description` 末尾加入 `"Don't use for..."` 负向触发词防止误激活。
- **Rules 累加、Skills/Agents 按优先级覆盖**：Rules 全部叠加不互替；同名 Skill/Custom Agent 按 `仓库内个人目录 (.gemini/config.json) > 工作区 .agents/ > 个人 ~/.gemini/config/ > 内置` 裁决（CLI 额外读取 `~/.gemini/antigravity-cli/skills/` 与 `~/.gemini/skills/` 且优先级最高）。

## 1. 定制项发现机制与优先级（Customization Discovery）

### 1.1 标准目录布局（工作区 `.agents/` 与全局 `~/.gemini/config/`）

| 定制类型 | `.agents/` 或 `~/.gemini/config/` 内部路径 | 独立根文件（始终常驻） |
| :--- | :--- | :--- |
| **Rules** | `rules/*.md` | `AGENTS.md`、`GEMINI.md`（及 `~/.gemini/AGENTS.md`、`~/.gemini/GEMINI.md`） |
| **Skills** | `skills/<name>/SKILL.md` | — |
| **Custom Agents** | `agents/<name>.md` 或 `agents/<name>/agent.md` | — |
| **Plugins** | `plugins/<plugin-folder>/` | — |
| **Hooks / MCP** | `hooks.json` / `mcp_config.json` | — |

- **向上遍历边界**：从当前工作目录（CLI 的启动目录与 `--add-dir`/`/add-dir`，App 的项目文件夹）向上遍历至仓库根（含 `.git`）；如果不在仓库中，仅检查工作区目录本身。
- **一级深度限制**：例如 `.agents/rules/security/api-keys.md` 或 `.agents/skills/database/migrate-schema/` 会被默认扫描跳过，除非写入 Discovery Manifest。
- **即时生效与重载**：每轮对话前会重读 Rules 与 Skills；CLI 中若需刷新 `/skills` 列表和动态斜杠命令菜单，执行 `/skills reload` 或新建会话。

### 1.2 Discovery Manifests 与共享仓个人目录

- 支持四种清单文件：`skills.json`、`rules.json`、`agents.json`、`plugins.json`（放在 `.agents/` 或 `~/.gemini/config/`，顶层字段为 `entries`、`inherits`、`exclude`）。
- 每个 `entries` / `inherits` 对象支持 `path`（必填，不支持 `~` 展开和通配符 `*`）、`include_only`（可写嵌套相对路径如 `database/migrate-schema`）与 `exclude`（按文件夹名/文件名/相对路径排除）。
- 共享仓库支持在根目录放置 `.gemini/config.json` 配置 `{"personal_customization_dir": "people/{user}"}`（`{user}` 读取 `USER` / `USERNAME`），实现仓内按成员隔离的定制目录且优先级高于工作区 `.agents/`。

## 2. Rules 规则写法、激活模式与包含语法

1. **格式规范**：
   - `AGENTS.md` 与 `GEMINI.md` **不使用** YAML frontmatter，内容视为纯 Markdown 且始终生效。
   - `rules/*.md` **必须**包含有效 YAML frontmatter 与合法 `trigger`（若遗漏或写成驼峰如 `alwaysOn`，将被静默丢弃）。
2. **四种激活模式（`trigger`）**：
   - `always_on`：每轮注入系统提示（无 frontmatter 需求时建议直接写进 `AGENTS.md`）。
   - `model_decision`（推荐用于领域长指南）：需填写 `description`，仅向首轮注入路径与描述，任务匹配时按需读取全文。
   - `glob`：需填写 `globs`（或 `glob`，逗号分隔模式如 `"*.proto, **/*.pb.go"`，以 `*` 开头时需加引号防 YAML 歧义），接触匹配文件时激活。
   - `manual`：永不自动加载，仅在 App 中通过 `@rules:` 显式引用（CLI 暂不支持 `@` 引用规则）。
3. **文件引用语法与体积限制**：
   - `@[label](path)`：在评估体积前**内联展开**目标文件内容（自动剥离被引用文件的 YAML frontmatter）。
   - `@filename`：不内联内容，重写为规范工作区路径 `@/workspace/path` 供按需读取。
   - **24 KB 单文件上限**（展开内联后截断）与 **20,000 tokens 聚合规则预算**（超出时最大文件降级为 `- <path>: <description>` 指针）。

## 3. Agent Skills 开放标准与最佳实践

1. **标准目录解剖**：`<skill-name>/SKILL.md`（必填），可选 `references/`（一级深度参考文档）、`scripts/`（可执行脚本，鼓励让 Agent 先跑 `--help` 当黑盒调用）、`examples/`、`resources/`。
2. **Frontmatter 规范与预算门槛**：
   - `name`（可选，小写连字符，默认目录名，推荐 `<= 64` 字符）与 `description`（必填，第三人称写法，推荐 `<= 1,024` 字符，正文建议 `< 500` 行）。
   - 单次读文件上限 **800 行 / 45 KiB (`46,080` 字节)**；预加载截断上限 **24 KB (`24,000` 字节)**；`name + path + description` 计入 **20,000 tokens 聚合定制预算**，超限按体积从大到小驱逐为仅保留名称的条目。
3. **官方最佳实践**：
   - **单一职责 + 决策树**：每个 Skill 只做好一件事，复杂场景提供决策树引导分支选择。
   - **负向触发（Negative triggers）**：在 `description` 末尾加 `"Don't use for... (use the <other-skill> skill instead)."` 精准防止多技能撞车。
   - **CLI 自动斜杠化**：定义的 Skill 在 CLI 中自动映射为 `/<skill-name>` 命令；App 亦可直接输入 `/<skill-name>` 手动触发。

## 4. Custom Subagents 与旧 Workflows 迁移

### 4.1 内置与自定义 Subagents

- **内置 Subagents**：`research`（只读代码库调研与结构探索）、`browser`（网页操作、截图与 Console/Network 检查）、`self`（克隆当前 Agent 完整指令与工具集）。
- **并发与隔离**：`invoke_subagent` 支持 `inherit` / `branch`（独立 Git worktree）/ `share`；支持 `Running` / `Idle`（可被发消息自动唤醒并保留上下文）/ `Killed`（不可复活并清理临时 worktree）三态；最大嵌套深度严格限制为 **10 层**。Subagent 继承父级权限范围并向主界面冒泡审批。
- **自定义格式**（`.agents/agents/<name>.md` 或 `agents/<name>/agent.md`）：Frontmatter 必填 `name`、`description`，可选 `tools`（**注意已知问题：拼写错误或未映射的工具名可能导致子 Agent 挂起，务必核对精确名称如 `read_file`、`run_command`**）、`mainAgent`、`subagent`、`model`（`inherit`/`flash`/`pro`）、`commandExecutionPolicy`（`off`/`auto`/`eager`/`sandbox`）、`mcpServers`、`skills`/`plugins`。

### 4.2 Legacy Workflows 向 Skills 迁移

- 原 `.agents/workflows/<name>.md`（12,000 字符上限，整体加载）已废弃，新系统拆分为两轨：多步操作指南迁移为 **Agent Skills**（`SKILL.md`），多智能体脚本编排则使用 **Dynamic Workflows（`/run-workflow`）**。
- 在 Antigravity App `2.12.0+` 可直接运行 `/migrate-workflows` 自动扫描全局与工作区目录生成 `SKILL.md` 并将原文件重命名为 `.bak`；同名时 Skill 优先级高于旧 Workflow。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Customization discovery | `https://antigravity.google/docs/customization-discovery.md` | 扫描作用域、一级深度限制、Discovery Manifests 与优先级裁决 |
| Rules | `https://antigravity.google/docs/rules.md` | 存储位置、Frontmatter、`trigger` 激活模式、`@` 包含语法与预算限制 |
| Agent skills | `https://antigravity.google/docs/skills.md` | `SKILL.md` 规范、渐进式披露、Token 预算与负向触发最佳实践 |
| Custom subagents | `https://antigravity.google/docs/subagents.md` | 内置与 Markdown 自定义 Subagent 配置、生命周期状态与 10 层深度限制 |
| Migrate from workflows to skills | `https://antigravity.google/docs/migration/workflows-to-skills.md` | 旧版 Workflows 与 Skills 对比、`/migrate-workflows` 自动及手动迁移步骤 |
