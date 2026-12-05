---
id: raw-antigravity-orchestration-commands
title: Antigravity 官方指南：斜杠命令、深度推理与多智能体编排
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
  - slash-commands
  - plan
  - boost
  - swarm
  - teamwork
  - run-workflow
  - automation
summary: 依据 Google Antigravity 官方文档整理全站斜杠命令矩阵、/grill-me 与 /plan 规划流、/goal 与 /boost 深度执行、/run-workflow /swarm /teamwork 多智能体编排对比、/compact /learn 与定时自动化。
source_url: https://antigravity.google/docs/slash-commands.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: 859774697891e40e3019144bc9eac1a67b1b5950e5ae8ed6ca7599c09c890825
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：斜杠命令、深度推理与多智能体编排

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-killer-workflows|Antigravity 杀手工作流]]。

## 核心结论

- **先访谈定界再规划编码**：`/grill-me` 逐题单问且附带推荐答案，能直接查代码确定答案的绝不打扰用户；可与 `/plan` 组合为 `/plan /grill-me <task>`，先收敛设计分歧再生成需人工批准的 Implementation Plan。
- **长程自治靠 `/goal`，单点难题靠 `/boost`**：`/goal` 通过 Goal Stop Hook 拦截提前结束、要求证据映射直至目标达成或取消；`/boost`（付费套餐）针对并发竞态、复杂算法或疑难重构启动“实施/根因排查 → 挑战修补 → 主编排器抽检复验”三阶段深思流水线。
- **多智能体三大编排器职责正交**：`/run-workflow` 用 Python 脚本（`parallel()` / `pipeline()`）控制确定性扇出与 JSON Schema 收敛；`/swarm`（Preview）让命名 Worker 与 `@verifier` 在共享消息板上实时协作；`/teamwork`（付费套餐）面向跨天多里程碑项目，在独立目录 `~/teamwork_projects/{PROJECT_NAME}` 下以 `Sentinel`、`Project Orchestrator` 与 `Critic/Challenger/Auditor/Success Auditor` 四重门禁推进。
- **上下文保鲜与经验沉淀**：`/compact <focus>` 压缩历史为检查点但保留活跃 Subagents、Artifacts 与文件状态；`/learn` 基于会话纠偏产出 `learning_proposal.md`，经人工确认后写入 Rules 或 Skills；`/schedule` 管单会话定时器，`/automation` 管跨会话常驻后台任务。

## 1. 官方斜杠命令全景分类

| 类别 | 核心命令 | 功能定位 | 可用端 |
| :--- | :--- | :--- | :--- |
| **规划与定界** | `/plan`、`/grill-me` | 探索代码、苏格拉底式追问并产出可审批实施计划 | App, CLI, IDE Extensions |
| **自治与多智能体** | `/goal`、`/boost`（付费）、`/swarm`、`/teamwork`（付费）、`/run-workflow` | 长程不中断执行、深度推理流水线、消息板蜂群、里程碑团队、脚本化工作流 | App, CLI（部分含 IDE Ext） |
| **实时验证与定时** | `/browser`、`/schedule`、`/automation`（仅 App） | 浏览器 Subagent 验证、单会话定时唤醒、跨会话后台 Cron | App / CLI / IDE Ext |
| **旁路与检索帮助** | `/btw`、`/codesearch`（CLI）、`/voice`（CLI）、`/generative_ui`（App）、`/antigravity-guide` | 只读旁路提问、代码搜索、语音交互、交互式 HTML 组件、查官方文档 | 各对应端 |
| **会话与定制管理** | `/compact`、`/learn`、`/agy-customizations`、`/mcp-app-development`（App）、`/plugin`、`/diff`、`/context`、`/resume`、`/agents` | 上下文压缩、会话沉淀规则/技能、定制与插件管理、CLI 审阅与监控 | App / CLI / IDE Ext |

## 2. 需求对齐与长程执行：`/grill-me`、`/plan` 与 `/goal`

1. **`/grill-me`（苏格拉底式需求访谈）**：
   - 先只读探索代码库，能从代码中确定答案的问题绝不发问；每次仅提一个问题并把推荐选项标为 **(Recommended)** 放在首位（App 呈现在输入框上方卡片，CLI 呈现在编号列表）。
   - 推荐组合 `/plan /grill-me <task>`：先逐一拍板技术权衡，再产出 Implementation Plan 并强制等待批准（无视 `Always Proceed` 策略）。
2. **`/plan`（结构化规划）**：
   - 适合跨多文件重构、需求尚存歧义或数据库迁移等高风险改动；支持不带参数直接触发对当前上下文的探索提问。
3. **`/goal`（目标模式与防早退钩子）**：
   - 启动后记录目标并激活 **Goal Stop Hook**：每次 Agent 试图结束回合时钩子都会拦截并提醒已耗时与原需求，要求核对交付清单并映射真实命令输出/测试日志等证据，直至全部验证通过或用户明确发消息取消（同一会话仅允许一个活跃 Goal，新 `/goal` 会取消前一个）。
   - 不改变工具权限或 Artifact 审批策略；不会打断仍在运行的子 Agent 或后台任务。

## 3. 深度推理与多智能体编排选型矩阵

| 维度 | Subagents | `/boost`（付费） | `/run-workflow`（全套餐） | `/swarm`（全套餐 Preview） | `/teamwork`（付费） |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **核心定位** | 聚焦型后台子任务（检索、测试、浏览器） | 高难度单点问题（竞态、死锁、复杂算法、深层根因排查） | 确定性脚本控制的多阶段或大规模并行扇出 | 可按文件/包干净拆分且需相互协调与交叉验证的并行任务 | 跨小时至数天的大型迁移、仿真、科研与形式化证明 |
| **协作机制** | 后台运行，完成后向父 Agent 汇报 | 3 阶段：目标路由（`DeepCoder`/`DeepInvestigator`）→ 改进者反复攻防修复 → 主编排器抽检 | Agent 生成 Python 脚本调用 `phase()`、`parallel()`、`pipeline()`、`agent(schema=...)` | `@coordinator` 分派公共简报，命名 Worker 与 `@verifier`（每 2~4 人配 1 个）、`@monitor` 在共享板以 `@name` 协作 | `Sentinel` 与 `Project Orchestrator` 跨里程碑接力，拆解为 `Explorers` 与 `Workers` |
| **工作区与隔离** | 当前工作区或按需隔离分支/副本 | 当前工作区下的隔离 Subagent 上下文 | 默认 `inherit`；可指定 `branch`（Git worktree）或 `share` 副本 | 默认共享；并行编辑时协调者可分配独立工作副本 | 专用目录 `~/teamwork_projects/{PROJECT_NAME}`，Worker 独占文件所有权 |
| **验证门禁** | 父 Agent 核对子 Agent 回复 | 改进者尝试破坏前序方案并跑真实测试 | 每个 Agent 通过带 JSON Schema 校验的 `finish` 工具返回结构化结果 | `@verifier`（可指定与 Worker 不同模型）审阅 Diff 并重跑测试 | 四重对抗门禁：`Critic`、`Challenger`、`Auditor`（禁 Mock 校验真实输出）、`Success Auditor`；支持 `development`/`demo`/`benchmark` 三级诚信模式 |

### 3.1 各编排器关键操作与细节

- **`/run-workflow`（Dynamic Workflows）**：
  - 使用内置隔离 Python（或通过环境变量 `ANTIGRAVITY_PYTHON` 指定 `>=3.8` 解释器，macOS 从 Dock 启动 App 时不继承 Shell 环境变量）。
  - 执行前会展示完整 Python 脚本待批；支持复用已保存的 `.py` 工作流脚本（如 `/run-workflow Run scripts/review-changes.py`）；`model` 参数可指定 `flash_lite` / `flash` / `pro` 或 `inherit`，`type_name` 可指定 `self` / `research` / 自定义 Subagent。
- **`/swarm`（共享消息板蜂群）**：
  - 成员状态分为 **Active**、**Waiting**（休眠且**零 Token 消耗**，被 `@` 提及自动唤醒；遇配额耗尽会暂停直至新帖或换模型）与 **Killed**（永久移除，移除前需先合入其工作副本改动）。
  - App 提供 **Swarm** 侧栏（**Board / Members / Graph** 含回放）；CLI 提供状态行、`Alt+S` / `/swarm board` 全屏三栏面板、`Alt+J` / `Ctrl+K` 审批，以及 `@<worker-name> <消息>` 私聊定向指导（不发到公共板）。
- **`/teamwork`（工程团队）**：
  - 支持五大执行路径：General（分布式编码）、Iterative coding（“keep it small” 轻量迭代）、Document Review、Math / Proof、Math / Proof (Large Team)。
  - 严格两阶段：Phase 1 访谈定界“做什么而非怎么做”并生成可批复的 **Prompt Artifact**；Phase 2 自治推进里程碑并交替交接 **Project Orchestrator** 防止上下文退化。

## 4. 上下文维护、会话学习与定时任务

1. **`/compact [message]`**：
   - 仅当 `/compact` 位于消息最开头时触发。支持单独压缩（`/compact`）或带目标续跑（`/compact <focus>`）。
   - 保留结构化续跑摘要（任务目标、已跑命令与结果、关键决策、已尝试并放弃的错误方案、剩余步骤与常驻规则）及确定性状态快照（近期附件、活跃后台任务、Subagents、Artifacts）；**不调用工具也不改动磁盘文件**。
2. **`/learn [instruction]`**：
   - 从对话纠偏中提取可复用经验，自动判断归类为 **Rule**（常驻/触发式约束）还是 **Skill**（按需/斜杠命令式多步流程），优先更新已有条目而非重复造轮子，生成 `learning_proposal.md` 经批准后再写入工作区或全局定制目录。
3. **`/schedule` 与 `/automation` 对比**：

| 维度 | `/schedule` | `/automation`（仅 Antigravity App） |
| :--- | :--- | :--- |
| **定位** | 当前会话内的单次定时器（`DurationSeconds` + `TimerCondition`）或循环 Cron（`CronExpression` + `MaxIterations` + `IsDaemon`） | 跨会话、关掉对话仍按计划自动运行的后台任务（原 Scheduled Tasks） |
| **上下文** | 唤醒当前正在进行的会话，保留完整上下文 | 每次触发启动全新独立会话（支持 Flash Lite / Flash 默认 / Pro） |
| **存储与管理** | 会话内置 `schedule` 工具；CLI 可在 `/tasks` 中按 `k` 终止 | `~/.gemini/config/sidecars/<automation-id>/sidecar.json`（含 `CRON_TZ=<IANA zone>` 与先试跑记录的细粒度 `agent_permissions`），在 **Automations** 标签页启停 |

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Slash commands overview | `https://antigravity.google/docs/slash-commands.md` | 跨端斜杠命令全集分类表 |
| Plan (`/plan`) | `https://antigravity.google/docs/plan.md` | 规划工作流、使用时机与规划模式对比 |
| Boost deep reasoning (`/boost`) | `https://antigravity.google/docs/boost.md` | `/boost` 三阶段深思流水线与并发/算法典型用例 |
| Grill me (`/grill-me`) | `https://antigravity.google/docs/commands/grill-me.md` | 逐题设计访谈机制与 `/plan /grill-me` 组合用法 |
| Goal (`/goal`) | `https://antigravity.google/docs/commands/goal.md` | Goal Stop Hook 拦截原理、证据核验与取消方法 |
| Dynamic Workflows (`/run-workflow`) | `https://antigravity.google/docs/dynamic-workflows.md` | 脚本原语（`phase`/`parallel`/`pipeline`/`agent`）与权限控制 |
| Swarm (`/swarm`) | `https://antigravity.google/docs/swarm.md` | 协调者/Worker/Verifier/Monitor 角色、状态与面板操控 |
| Teamwork (`/teamwork`) | `https://antigravity.google/docs/teamwork.md` | 多里程碑架构、四大对抗审计门禁与三级诚信模式 |
| Compact (`/compact`) | `https://antigravity.google/docs/commands/compact.md` | 检查点压缩机制、保留状态清单与上下文命令选型 |
| Learn (`/learn`) | `https://antigravity.google/docs/commands/learn.md` | 会话纠偏提取、Rule vs Skill 判别与提案审批流程 |
| Schedule (`/schedule`) | `https://antigravity.google/docs/commands/schedule.md` | 单次定时器（`TimerCondition`）与会话 Cron 参数说明 |
| Automation (`/automation`) | `https://antigravity.google/docs/commands/automation.md` | 引导创建常驻后台任务、`CRON_TZ` 与权限试跑机制 |
