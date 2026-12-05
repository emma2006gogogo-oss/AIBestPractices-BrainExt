---
id: raw-antigravity-learn-foundations
title: Antigravity 官方最佳实践：提示工程、上下文窗口、Agent 机制与验证护栏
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
  - best-practices
  - prompting
  - context-window
  - verification
  - guardrails
summary: 依据 Google Antigravity Learn 官方基础指南整理 AI 工程四大基石：提示词四要素与分层指令、上下文工作集管理、Agent 循环与多模式选型、分层验证闭环与防幻觉护栏。
source_url: https://antigravity.google/docs/learn.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: b490612c61b4fd83fe8e0693fb12a31b9d46bd7151b17d1ac4a133971b12d904
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方最佳实践：提示工程、上下文窗口、Agent 机制与验证护栏

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity Learn 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-pitfalls|Antigravity 避坑指南]]。

## 核心结论

- **高效提示的四大要素**：清晰指令应明确 **Goal（精确目标）**、**Scope and inputs（目标文件/模块/日志）**、**Constraints（负向约束与禁止事项）** 与 **Verification（可执行的完成判据）**，避免让模型耗费推理预算猜测意图。
- **把上下文窗口当作 RAM 而非硬盘**：同一窗口由系统指令、工具 Schema、活跃规则、对话历史、文件内容与推理 Token 共享；MCP 工具默认惰性加载（Lazy-loaded），常驻 `always_on` 规则共享 **20,000 tokens** 总预算，超限将自动降级为按需指针。
- **Verification 是提示词的一部分，而非事后补救**：将类型检查/Linter、单元测试、实时浏览器检查（`/browser`）与独立复核（`@verifier` / `/diff`）组合为分层验证闭环。
- **确定性护栏优先于口头约束**：依靠 `Deny > Ask > Allow` 权限优先级、OS 级 Terminal Sandbox（默认阻断出站网络与 `~/.ssh`/`.env` 访问）、确定性 JSON Hooks 与人工 Plan/Diff 审批来保护主机与代码库。

## 1. 提示工程与指令分层（Prompting & Instructions）

### 1.1 高效提示四要素与负向约束

| 要素 | 向 Agent 传递的信息 | 官方建议做法 |
| :--- | :--- | :--- |
| **Goal** | 期望达成的精确结果 | 给出明确端点、组件或行为变化，避免宽泛表述 |
| **Scope and inputs** | 需要关注的目录、文件或报错日志 | 用 `@` 精准指向目标文件与已有可复用 Helper |
| **Constraints** | 边界条件、禁用依赖与风格规范 | 显式写出**负向约束**（如禁止新增依赖、保持数据库迁移或公开函数签名不变）；自定义输出格式直接附一段示例 JSON/日志而非纯文字描述 |
| **Verification** | 如何证明任务完成 | 提示词末尾直接附带可运行验证命令（如 `npm test`、`pytest`）或 `/browser` 视口检查 |

### 1.2 指令四层存放策略

1. **Workspace rules**（`AGENTS.md`、`GEMINI.md` 或 `.agents/rules/*.md`）：团队规范、真实测试命令、禁用库与架构说明；从工作区向上遍历至仓库根目录自动加载。
2. **Global rules**（`~/.gemini/AGENTS.md`、`~/.gemini/GEMINI.md`、`~/.gemini/config/AGENTS.md`、`~/.gemini/config/GEMINI.md` 或 `~/.gemini/config/rules/*.md`）：跨项目个人偏好。独立 `AGENTS.md`/`GEMINI.md` 始终常驻；`rules/*.md` 支持 `always_on`、`glob`、`model_decision`、`manual` 四种触发模式。
3. **Reusable skills**（`SKILL.md`）：按需加载的分步工作流，或通过 `/<skill-name>` 显式触发。
4. **会话纠偏沉淀与前置规划**：纠正 Agent 或解决复杂配置后运行 `/learn` 沉淀为规则或技能；遇到开放权衡时用 `/plan /grill-me <task>` 先追问对齐再出书面计划；发现偏航立即按 `Esc` + `/rewind`（CLI）或 **Stop** + **Revert**（App）尽早止损。

### 1.3 常见提示失效模式对照

| 现象 | 常见缺失 | 官方修复手段 |
| :--- | :--- | :--- |
| Agent 修改无关文件 | 缺少范围界定与负向约束 | 明确列出目标文件与禁止改动清单 |
| Agent 猜测库 API 或参数 | 缺少一手信源锚定 | 指向 `package.json`/`pyproject.toml` 或通过 MCP 查官方文档 |
| Agent 报告完成但实际不可用 | 缺少验证步骤 | 在提示词末尾附加可执行测试命令或 `/browser` 检查 |
| 反复在对话中重复同一纠偏 | 常驻规范仍停留在聊天里 | 沉淀到 `AGENTS.md` 或运行 `/learn` 保存 |

## 2. 上下文窗口与 Token 管理（Context Windows & Tokens）

1. **为什么堆砌上下文会适得其反**：无关日志与旧堆栈会稀释注意力（Diluted attention）、拉高每轮延迟与配额消耗，并保留过时文件快照产生陈旧假设（Stale assumptions）。
2. **三层上下文管理模型**：
   - **Active working set（活跃工作集）**：仅包含当前任务的目标文件、失败测试输出与规格说明；使用 `@` 引用**路径**（不直接塞入整文件原文），App 中可用 **Quote**（`Cmd+L` / `Ctrl+L`）仅引用选中行。
   - **Reference codebase（参考代码库）**：交由 Agent 按需检索与读取，不要整目录粘贴。
   - **Durable rules（持久化规则）**：写入 Rules 与 Skills，避免每次开场长篇大论。
3. **长会话保鲜工具选型表**：

| 场景与目标 | Antigravity 工具 | 对上下文的影响 |
| :--- | :--- | :--- |
| 探索完成或阶段里程碑后的长对话 | `/compact <focus>` | 将历史轮次压缩为检查点并携带 `<focus>` 继续执行（App `v2.21.0+` / CLI `v1.2.15+`） |
| 主任务进行中穿插无关旁路查询 | `/btw <question>` | 在只读旁路标签/浮层回答，**不污染主会话历史** |
| 排查意外高 Token 占用（CLI） | `/context` | 打开可视化 Context Usage 网格，拆解消息、工具、规则、MCP 等占比 |
| 调试走进死胡同 | `/rewind`（CLI）或 **Revert**（App） | 回退失败轮次，清除错误假设 |
| 切换至完全无关的新任务 | `/clear`（CLI）或 **New Conversation**（App） | 开启全新干净上下文 |
| 跨模块/跨文件的并行复杂任务 | Subagents 或 `/swarm` | 为每个 Worker 分配独立的干净上下文窗口 |

> 官方补充技巧：测试尽量只跑单文件或加 `--bail` 避免通过日志刷屏；在 **Customizations > Installed**（App）或 `/mcp`（CLI）关闭闲置 MCP 服务器，仅对几乎每轮都调用的工具设 `"eager": true`。

## 3. Agent 工作循环与编排模式选型（How AI Agents Work）

### 3.1 五步闭环

`Inspect（检查上下文与规则） → Plan（规划下一步修改或诊断） → Call tool（编辑/终端/MCP/浏览器） → Read result（读取诊断、测试断言或截图） → Iterate or finish（修复失败直至验证通过后汇总 Diff）`

### 3.2 工具、MCP 与 Hooks 的边界

- **内置工具**：覆盖本地文件读写、代码检索、终端命令与浏览器检查。
- **MCP**：连接外部系统与文档（全局 `~/.gemini/config/mcp_config.json` 或项目级 `.agents/mcp_config.json`）。
- **JSON Hooks**：配置在 `.agents/hooks.json` 或 `~/.gemini/config/hooks.json`，在 `PreToolUse`、`PostToolUse` 等生命周期确定性运行 Shell 脚本（如自动格式化、拦截危险命令）。

### 3.3 官方 Agent 模式对比矩阵

| 模式 | 工作机制 | 适用场景 | 可用端 | 套餐要求 |
| :--- | :--- | :--- | :--- | :--- |
| **Single agent** | 单会话顺序读取、编辑与验证 | 聚焦型 Bug 修复、单模块改动、快速原型 | 全端 | 全套餐 |
| **Orchestrator** | 同会话内由规划模型与快速执行模型接力协同 | 日常功能开发、多文件调试（更快更省 Token） | App, CLI | 付费 Pro / Ultra / Enterprise |
| **Subagents** | 主 Agent 派发独立上下文的子任务（`research`、`browser` 或 `.agents/agents/*.md`） | 深度代码库调研、浏览器校验、可复用审计角色 | App, CLI, IDE | 全套餐 |
| **Swarm (`/swarm`)** | 协调者在共享消息板上调度命名 Worker 与 `@verifier` | 可按文件或包干净拆分的宽范围并行任务 | App, CLI | 全套餐（Preview） |
| **Dynamic workflows (`/run-workflow`)** | Agent 编写并执行包含 `parallel()` / `pipeline()` 的 Python 编排脚本 | 多文件扇出审计、可重复的多阶段流水线 | App, CLI | 全套餐 |
| **Boost (`/boost`)** | 多 Agent 实施、质疑、修复与复验流水线 | 高难 Bug、竞态条件、复杂算法 | App, CLI | 付费套餐 |
| **Teamwork (`/teamwork`)** | 先访谈定界，再在 `~/teamwork_projects/` 按里程碑由 `Critic`/`Challenger`/`Auditor` 协作 | 多里程碑迁移、仿真与跨天长程项目 | App, CLI | 付费套餐 |

## 4. 分层验证闭环与安全护栏（Verification & Guardrails）

### 4.1 四层验证体系与单元测试盲区

1. **Type checks & linters**（`tsc --noEmit`、`eslint`、`go vet`）：捕获语法、错误导入与类型失配。
2. **Unit tests**（`npm test`、`pytest`）：纯逻辑与 UI 解耦以实现毫秒级回归。
3. **Live browser checks**（`/browser`）：捕获白屏渲染、布局错位、404 资源与控制台报错——这是纯单元测试无法覆盖的真实 DOM/WebGL 运行时缺陷。
4. **Independent review**（`Review` 面板、`/diff`、`@verifier`）：人工或跨模型检查测试文件 Diff，防止 Agent 为求通过而静默弱化或删除断言。

### 4.2 主机与代码库保护机制

- **权限规则优先序**：`Deny > Ask > Allow`，覆盖 `read_file`、`write_file`、`command`、`read_url`、`execute_url`、`download_url` 与 `mcp`。官方推荐常驻 `Deny` 示例包括：`command(rm -rf)`、`command(regex:curl .*)`、`command(sudo)`、`write_file(.git/)`、`write_file(~/.ssh)`。
- **OS 级 Terminal Sandbox**：Linux namespaces、macOS `sandbox-exec`、Windows 11 24H2+ 进程安全环境；默认阻断出站网络（仅放行 `read_url` 白名单域名）并保护 `~/.ssh`、`.env` 等敏感路径。
- **Plan 与 Diff 门禁**：**Artifact Review Policy** 控制计划审批（`Always Ask` / `Always Proceed`，`/plan` 始终暂停待批）；交付前在 App **Review** 面板（**Uncommitted / Branch / Agent Edits**）或 CLI `/diff`（**All Changes / Per Turn / Commit Tree**）逐行批注审阅。
- **防幻觉三原则**：锚定真实文件/Manifest/官方 MCP 文档；同步审阅测试代码 Diff 防止断言被削弱；前端与视觉改动必须经真实浏览器截图验证。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Learn with Antigravity | `https://antigravity.google/docs/learn.md` | AI 工程学习路径总览与基础专题导航 |
| Prompting and instructions | `https://antigravity.google/docs/learn/prompting.md` | 高效提示词四要素、指令分层、负向约束与常见失效模式 |
| Context windows and tokens | `https://antigravity.google/docs/learn/context-and-tokens.md` | Token 共享预算、活跃工作集原则与长会话保鲜工具 |
| How AI agents work | `https://antigravity.google/docs/learn/how-agents-work.md` | 五步 Agent 循环、MCP/Hooks 分工与七类编排模式对比 |
| Verification and guardrails | `https://antigravity.google/docs/learn/verification-and-guardrails.md` | 四层验证闭环、单元测试盲区、权限/沙箱护栏与防幻觉习惯 |
