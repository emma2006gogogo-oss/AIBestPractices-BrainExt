---
id: antigravity-large-codebase-context-guide
title: Google Antigravity 中大规模项目渐进式上下文治理指南（官方文档版）
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
tools:
  - antigravity
models:
  - gemini
tags:
  - antigravity
  - context-engineering
  - large-codebase
  - rules
  - skills
  - hooks
  - automation
  - multi-tool-isolation
  - official-docs
summary: 依据 Google Antigravity 官方文档与大仓上下文工程实践，规范中大规模代码库中的四层渐进式项目认知架构、多 AI 工具文件只读隔离与三重零污染守护，以及四级定期增量防漂移更新闭环。
derived_from:
  - raw-google-antigravity-and-gemini-guide
implements:
  - template-coding-agents-md
---

# Google Antigravity 中大规模项目渐进式上下文治理指南（官方文档版）

> 本文严格依据 Google Antigravity 官方文档（`antigravity.google/docs`：`rules.md`、`skills.md`、`hooks.md`、`permissions.md`、`sidecars.md`、`cli/best-practices.md`）及内置官方定制规范（`agy-customizations`、`automation`）编写，明确区分 Antigravity 原生机制与工程落地约定。

## 核心结论

- **四层渐进披露替代单文件巨型 `/init`**：受 Antigravity 单规则文件 **24 KB** 上限与常驻规则 **20,000 tokens** 总预算约束，采用 `GEMINI.md`（L0 总地图）+ 子目录 `GEMINI.md` 与条件 `.agents/rules/*.md`（L1）+ 按需 `.agents/skills/`（L2）+ 脚本生成结构索引（L3）。
- **多 AI 文件严格只读隔离**：绝不修改、覆盖或符号链接替换 `CLAUDE.md`、`.claude/`、`.cursor/`、`.cursorrules`、`.github/copilot-instructions.md` 或由其他工具维护的 `AGENTS.md`；Antigravity 仅在自身独占命名空间（`GEMINI.md` / `.agents/GEMINI.md` + `.agents/`）写入，并以 **Project-Level `Deny` 权限 + `PreToolUse` Hook + `Never` 规则**三重硬门禁兜底。
- **四级增量闭环抗漂移**：将高频结构索引（脚本自动生成、零 LLM 成本）与低频语义规则（基于 `git diff` 与 `last_synced_commit` 游标增量审计）分离，结合 `/learn`、PR/CI 校验、Antigravity **Automations**（`/automation` + `sidecar.json`）或 CI 无头 `agy -p` 定期提 Draft PR、以及季度 90 天瘦身审计，做到持续保鲜而不重复全库扫描。

## 1. Antigravity 官方加载机制与上下文预算约束

1. **向上层级发现与去重**：Antigravity 从当前工作目录（CWD）向上遍历至仓库根目录（`.git` 所在目录），累积加载沿途规则与技能并按解析路径自动去重，不会重复注入：
   - `<dir>/GEMINI.md`、`<dir>/AGENTS.md`、`<dir>/.agents/GEMINI.md`、`<dir>/.agents/AGENTS.md`
   - `<dir>/.agents/rules/*.md`、`.agents/rules.json`
   - `<dir>/.agents/skills/*/SKILL.md`、`.agents/skills.json`
   - `<dir>/.agents/hooks.json`
2. **Rules 硬性体积与 Token 预算**：
   - **单文件上限 24 KB（24,000 bytes）**：包含 `@[label](path)` 展开后的内容；超出会在行边界处截断。
   - **常驻规则总预算 20,000 tokens**（`defaultRulesBudget`）：所有 `always_on` 与全局规则共享该额度；超预算规则会被降级为**文件路径指针**，由 Agent 按需读取。
3. **模块化 `.agents/rules/*.md` 四种官方触发模式**：

| `trigger` 模式 | 注入时机 | 必填 Frontmatter 字段 | 适用场景 |
| :--- | :--- | :--- | :--- |
| **`always_on`** | 每轮对话无条件注入 | `trigger: always_on` | 全局不可妥协安全红线、零修改外部 AI 文件约束 |
| **`glob`** | 创建、读取或编辑匹配模式的文件时自动注入 | `trigger: glob` + `globs` | 前端组件规范（`*.tsx, *.css`）、SQL 迁移守则等局部约束 |
| **`model_decision`** | 启动仅注入路径与 `description`，匹配时由模型按需加载 | `trigger: model_decision` + `description` | 领域架构手册、专项设计指南与长篇模块边界说明 |
| **`manual`** | 仅当用户或指令在对话中显式 `@rule` 引用时注入 | `trigger: manual` | 低频运维指南、版本迁移手册或上下文维护清单 |

4. **Skills（`.agents/skills/<name>/SKILL.md`）原生渐进式披露**：启动时仅将 `name` 和 `description` 注入系统提示，完整正文、`scripts/` 与 `references/` 仅在任务匹配激活时按需读取，常驻 Token 开销极低。

## 2. 多 AI 共存红线：绝不修改其他 AI 文件（只读参考与三重守护）

### 2.1 文件所有权隔离矩阵（Ownership Isolation）

在多 AI 工具并存的团队或个人工作区中，必须按工具划定严格的写入所有权边界：

| 归属类别 | 典型路径 | Antigravity 权限 | 说明 |
| :--- | :--- | :--- | :--- |
| **外部 AI 只读资产** | `CLAUDE.md`、`**/CLAUDE.md`、`CLAUDE.local.md`、`.claude/**`、`.cursorrules`、`.cursor/**`、`.github/copilot-instructions.md`、`.github/instructions/**`、`.windsurfrules`、`.windsurf/**`、`.clinerules`；以及已由 Codex/其他工具维护的 `AGENTS.md` | **严格只读（Read-Only）** | 可参考其命令、边界与约定，严禁覆盖、格式化、追加内容或用 symlink 替换 |
| **Antigravity 独占命名空间** | `GEMINI.md`（或 `.agents/GEMINI.md`）、`<module>/GEMINI.md`、`.agents/rules/*.md`、`.agents/skills/*/SKILL.md`、`.agents/hooks.json`、`.agents/index/` | **专属可写（Owner）** | 仅存放 Antigravity 视图下的项目地图、条件规则、Skills 与增量索引 |

- **个人使用 vs 团队共享**：若团队共同使用 Antigravity，可将 `GEMINI.md` 与 `.agents/` 提交至 Git；若仅你个人在团队库中启用 Antigravity，切勿改动团队 `.gitignore` 或其他 AI 配置，直接把 `GEMINI.md` 与 `.agents/` 写入本地 `.git/info/exclude` 即可实现仓库零痕迹隔离。

### 2.2 只读参考与蒸馏模式（不覆盖、不反向 symlink、不盲目 `@` 展开）

- **禁止反向 symlink 或覆盖**：不要把 `CLAUDE.md` 删掉改成指向 `GEMINI.md`/`AGENTS.md` 的软链接，也不要自动同步回写 `CLAUDE.md`。
- **避免盲目用 `@` 全量展开 `CLAUDE.md`**：直接把大段 `CLAUDE.md` 用 `@` 展开进 `GEMINI.md`，既会吃掉 24 KB / 20,000 tokens 预算，还会把 Claude Code 专属斜杠命令或 Hooks 假设混入 Antigravity 提示词。
- **推荐三步只读参考法**：
  1. **只读蒸馏**：在首次初始化或定期同步时，以只读方式读取 `CLAUDE.md`、`.cursor/rules/` 等文件，将其中**工具无关的客观项目事实**（构建命令、测试标志、模块约束）提炼到 `GEMINI.md` 或 `.agents/skills/repo-architecture/`，并注明来源（如 `只读参考：CLAUDE.md`）。
  2. **轻量指针按需读**：对于子目录的 `CLAUDE.md`，仅在根 `GEMINI.md` 的目录表里保留路径指针，需要修改该模块时再按需只读查看。
  3. **已存在 `AGENTS.md` 时的增量共存**：由于 Antigravity 会原生累积加载 `AGENTS.md`，若仓库已有由 Codex 等工具维护的 `AGENTS.md`，保持 `AGENTS.md` 原封不动，只在 `GEMINI.md` 中补充 Antigravity 专属的增量地图、Skills 导航与防冲突约束即可。

### 2.3 三重零污染确定性守护（不只靠自然语言叮嘱）

1. **第一重：Antigravity Project-Level Permissions（`Deny > Ask > Allow`）**：
   在项目级权限配置中使用官方 `action(target)` 语法，对外部 AI 配置文件显式配置最高优先级的 `Deny` 规则：
   ```text
   write_file(CLAUDE.md)
   write_file(.claude/)
   write_file(.cursor/)
   write_file(.cursorrules)
   write_file(.github/copilot-instructions.md)
   ```
2. **第二重：`.agents/hooks.json` 的 `PreToolUse` 确定性拦截**：
   Antigravity 的 Hooks 以确定性脚本执行（不依赖 LLM 记忆是否衰减）。注意官方规范中 `PreToolUse` 的 `matcher` 对当前工具名执行**逐字（verbatim）**匹配，因此必须写现役工具名 `"edit_file|write_file|run_command"`（切勿使用已退役的旧工具名）：
   ```json
   {
     "protect-foreign-ai-files": {
       "PreToolUse": [
         {
           "matcher": "edit_file|write_file|run_command",
           "hooks": [
             {
               "type": "command",
               "command": "python3 ./.agents/scripts/guard_foreign_ai_files.py",
               "timeout": 5
             }
           ]
         }
       ]
     }
   }
   ```
   本地脚本 `guard_foreign_ai_files.py` 从 `stdin` 读取 camelCase JSON（检查 `toolCall.args` 中的目标路径或待执行 shell 命令），一旦命中受保护路径（如 `CLAUDE.md`、`.claude/`、`.cursor/`、`.cursorrules`、`.windsurfrules` 等），立即在 `stdout` 返回 `{"decision": "deny", "reason": "Protected foreign AI config file: read-only reference only."}` 硬拦截。
3. **第三重：`GEMINI.md` 的 `Never` 硬边界声明**：
   在根 `GEMINI.md` 的三层规则（Always / Ask First / Never）中显式写入禁止修改外部 AI 文件的条款，让模型在规划阶段即主动规避越界写入。

## 3. 四层渐进式项目认知架构（Antigravity 版 `/init` 产物）

```text
<repo-root>/
├── GEMINI.md                              # L0：Antigravity 专属总地图与红线（常驻，严格 ≤ 80~120 行）
├── CLAUDE.md                              # 【只读参考】由 Claude Code 维护，Antigravity 严禁写入
├── .agents/
│   ├── GEMINI.md                          # 可选替代：若希望仓库根目录零新增文件，L0 也可放此处
│   ├── hooks.json                         # PreToolUse 只读守卫 + 可选 SessionStart 轻量状态注入
│   ├── scripts/
│   │   ├── guard_foreign_ai_files.py      # 拦截对其他 AI 文件的写入/重命名/删除
│   │   └── build_code_index.py            # 零 LLM 成本生成 L3 模块依赖与入口索引
│   ├── rules/                             # L1a：按 glob / model_decision 按需激活的规则
│   │   ├── frontend-ui.md                 # trigger: glob (globs: "*.tsx, *.css")
│   │   └── database-migration.md          # trigger: model_decision
│   ├── skills/                            # L2：零常驻开销的深度架构手册与开发配方
│   │   ├── repo-architecture/
│   │   │   ├── SKILL.md                   # 系统拓扑、核心数据流与服务边界入口
│   │   │   └── references/                # 按子域拆分的契约与状态机文档
│   │   ├── add-api-endpoint/SKILL.md      # 高频任务配方 + 1~2 个黄金参考文件指针
│   │   └── refresh-gemini-context/SKILL.md # 增量防漂移自维护 Skill
│   └── index/                             # L3：脚本生成的轻量索引与同步游标
│       ├── entrypoints.md                 # 模块导出与入口符号表
│       ├── module-graph.json              # 依赖拓扑图
│       └── sync-state.json                # last_synced_commit 与外部只读文件 SHA-256 游标
├── services/
│   ├── billing/GEMINI.md                  # L1b：子模块局部规则（30~60 行，入口/契约/局部单测）
│   └── auth/GEMINI.md
```

- **L0（根目录 `GEMINI.md` / `.agents/GEMINI.md`，80～120 行）**：只放每次任务必需的高信噪比信息——项目一句话定位与技术栈、**顶层目录职责表**（`路径 | 职责 | 入口文件 | 局部文档/只读外部参考指针`）、**单文件/单模块验证命令**（中大项目严禁只写全量测试）、`Always / Ask First / Never` 三层红线、以及显式检索协议（禁止上来 `find`/`ls -R` 全库扫描，跨模块探路先派只读 `research` subagent）。
- **L1（子目录 `GEMINI.md` + 条件触发 `.agents/rules/*.md`）**：按模块下沉 30～60 行局部规则（入口文件、对外契约、局部单测命令、常见陷阱），仅在进入对应子目录或匹配 `glob` / `model_decision` 时才注入上下文。
- **L2（`.agents/skills/` 深度手册与标杆配方）**：将长篇架构图、领域概念放进 `repo-architecture/references/`，并将“新增接口/新增服务”沉淀为配方 Skill 并直接给出黄金参考文件路径，避免 Agent 为学习代码风格而扫描全仓。
- **L3（脚本生成索引 + `SessionStart` 轻量注入）**：面向数万行以上仓库，用基于 AST / `tree-sitter` / `madge` / `pydeps` 等静态分析脚本自动生成几 KB 的 `entrypoints.md` 与 `module-graph.json`；配合 `.agents/hooks.json` 的 `SessionStart` 钩子在会话开局注入当前 Git 分支、最近提交摘要与工作区变更文件列表，省去 Agent 开局连跑多条探测命令。

## 4. 冷启动初始化与日常防全库扫描工作流

### 4.1 10 分钟快速落地实操（Antigravity 版 `/init` 四步法）

1. **第 1 步：项目级轻量准备（1 分钟）**
   - **个人局部隔离 vs 团队共享**：若团队共享 Antigravity 配置，后续直接提交 `GEMINI.md` 与 `.agents/`；若仅个人在团队仓库中使用且不想提交任何痕迹，在仓库本地 **`.git/info/exclude`** 中追加以下 3 行（不动团队 `.gitignore`）：
     ```text
     GEMINI.md
     **/GEMINI.md
     .agents/
     ```
   - **配置权限硬锁**：在 Antigravity **Project-Level Settings → Permission Grants** 中将仓库已有的外部 AI 文件加入 `Deny`（`write_file(CLAUDE.md)`、`write_file(.claude/)`、`write_file(.cursor/)`、`write_file(.cursorrules)`、`write_file(.github/copilot-instructions.md)`）。

2. **第 2 步：在 `/plan` 模式下直接粘贴“Antigravity 版 `/init` 引导 Prompt”（5 分钟）**
   在目标项目打开 Antigravity，输入 **`/plan`**（若仓库超大型，可先用 `/swarm` 按顶层子目录并行做只读调研再汇总），粘贴以下提示词：
   ```text
   请帮我为当前项目执行一次 Antigravity 渐进式上下文初始化（类似 Claude Code 的 /init，但按分层渐进披露设计），严格遵守以下要求：

   【绝对红线】
   1. 严禁修改任何业务源码。
   2. 严禁修改、覆盖、格式化或用 symlink 替换仓库中其他 AI 工具生成的文件（包括但不限于 CLAUDE.md、**/CLAUDE.md、.claude/、.cursor/、.cursorrules、.github/copilot-instructions.md、.windsurfrules，以及已存在的 AGENTS.md）；这些文件只能作为【只读参考】。
   3. 所有新增文件必须严格落在 Antigravity 独占路径：GEMINI.md、子目录 GEMINI.md 以及 .agents/ 下。

   【执行步骤】
   1. 先用只读方式派发 research subagent 分模块调研仓库，并只读参考现有的 CLAUDE.md / README / 构建配置（不要把所有源码一次性塞进主上下文）。
   2. 先输出规划方案让我确认，确认后再生成以下 5 项：
      - 根目录 GEMINI.md（严格 ≤ 100 行）：包含一句话项目与技术栈、顶层目录职责表（路径 | 职责 | 核心入口 | 局部文档/外部只读参考指针）、单模块/单文件测试与构建命令、Always/Ask First/Never 三层红线、以及“禁止全库扫描，跨模块探路先派 research 子代理”的检索协议。
      - 最核心的 3~5 个子模块的 <module>/GEMINI.md（各 ≤ 50 行）：写清模块边界、关键入口文件、局部单测命令和常见坑点。
      - .agents/skills/repo-architecture/SKILL.md 及按子域拆分的 references/*.md：承载详细架构拓扑、数据流与标杆参考实现（按需加载，不占常驻 Token）。
      - .agents/hooks.json + .agents/scripts/guard_foreign_ai_files.py：配置 PreToolUse 钩子（matcher 严格写 edit_file|write_file|run_command），拦截一切对外部 AI 文件的写操作。
      - .agents/index/sync-state.json：记录当前 Git HEAD（last_synced_commit）、日期（last_verified）以及已参考的外部 AI 文件的 SHA-256 哈希，供后续增量更新使用。
   ```

3. **第 3 步：人工 3 分钟“删减 + 补暗坑”与新会话验效**
   - **做减法**：删掉模型早已知道的通用废话（如“写出优雅代码”）与易过时的细粒度文件列表，确保根 `GEMINI.md` 压在 **100 行以内**、远低于官方 24 KB 上限。
   - **补暗坑**：补上代码里看不出来的团队隐性约束（历史遗留禁区、不可破坏的对外契约、运行局部单测的前置环境变量）。
   - **快速验效**：新开一个空白会话，配合 `@目录名` 询问具体模块问题，确认 Agent 直接按 `GEMINI.md` 地图精准打开目标文件而非全库扫描。

4. **第 4 步：接入 `/automation` 周级增量更新与 `/learn` 日常沉淀**
   在项目会话中运行 `/automation`，填入第 5.1 节的增量巡检提示词并执行一次 **Dry-run 试运行**记录最小权限；日常开发中每次纠偏项目习惯时顺手使用 `/learn` 即时固化。

### 4.2 日常防全库扫描 4 条习惯

- 对话开局善用 **`@目录`** 或 **`@入口文件`** 精确锚定起点；
- 跨模块调用链追踪一律交由只读 **`research` subagent** 在独立上下文中完成，主会话只接收精确文件路径、行号与结论；
- 每次修改绑定**局部验证命令**（如 `pytest tests/unit/test_billing.py`），形成官方推崇的 Verification Loop；
- 单任务完成即开新会话（L0～L2 下冷启动极快），长任务中途及时执行 **`/compact`** 防止上下文腐化。

## 5. 定期与增量更新体系（四级防漂移闭环）

为避免“每周重新全库扫描一次”的高成本与幻觉风险，必须将**高频变化的结构数据（脚本自动算）**与**低频变化的语义规则（基于 `git diff` 增量审）**彻底解耦，并在 `.agents/index/sync-state.json` 中记录 `last_synced_commit`、`last_verified` 及外部只读文件（如 `CLAUDE.md`）的 SHA-256 指纹，确保每次更新只看增量差异。

| 更新层级 | 触发时机 | 负责机制 / 官方特性 | 核心动作 | 写入约束与安全门禁 |
| :--- | :--- | :--- | :--- | :--- |
| **1. 即时微调** | 开发过程中每次纠偏或踩坑 | **`/learn`** + `GEMINI.md` 自纠偏指令 | 发现文档与通过的测试/实际代码冲突时，以代码为真并即时更新对应规则/Skill | 严禁顺手改动外部 AI 文件 |
| **2. 事件驱动** | 每次功能/重构 PR 与合并 | Git Pre-commit / CI 校验脚本 + `post-merge` | PR 同步更新受影响模块规则；脚本校验文档中的命令与路径真实存在，并重编 L3 `entrypoints.md`（零 LLM 成本）；检测 `CLAUDE.md` 哈希变化并提示增量吸收 | 纯确定性检查，禁止静默改写源码或他工具文档 |
| **3. 定期增量巡检** | 每周定时（如周一上午） | **方式 A**：Antigravity **Automations**（`/automation`）<br>**方式 B**：CI 无头 `agy -p` 定时工作流 | 仅拉取 `git log` 与 `git diff <last_synced_commit>..HEAD --stat`（含外部 AI 文件只读 diff），审计命令/目录/架构漂移并增量更新 | **必须在隔离 Worktree 或 Draft PR 中产出**，严禁直接推送主干；校验零外部 AI 文件修改 |
| **4. 季度瘦身审计** | 每 90 天一次 | 人工 + `/plan` 消融审查 | 清理已被新版模型内化的冗余规则、合并重复条目、核查 `GEMINI.md` ≤ 120 行且远低于 24 KB / 20k tokens 上限，刷新 `last_verified` | 防止指令膨胀导致退化 |

### 5.1 方式 A：使用 Antigravity 官方 Automations 定期增量审计（个人/本地推荐）

依据官方 `automation` 与 `sidecars.md` 规范，持久化定期任务应使用 **Automations**（`~/.gemini/config/sidecars/<automation-id>/sidecar.json`），而非会话内易失的 `/schedule`（`/schedule` 仅绑定当前会话，关闭即失效）：

- **机制特点**：`builtin: "schedule"` 按 `CRON_TZ=<IANA 时区>` 周期触发，每次默认以无状态新会话执行（`agentapi new-conversation -- "<自包含提示词>"`），因此提示词必须完整自包含。
- **可直接粘贴给 `/automation` 向导的中文增量巡检 Prompt**：
  ```text
  读取 .agents/index/sync-state.json 中的 last_synced_commit 和外部文件哈希。
  仅运行 git log <last_synced_commit>..HEAD --oneline 和 git diff <last_synced_commit>..HEAD --stat，并只读检查 CLAUDE.md 等外部 AI 文件是否有变动。
  严禁扫描全库，严禁修改任何业务源码或外部 AI 文件（CLAUDE.md/.claude/.cursor 等）。
  仅针对发生结构、命令或边界变化的模块，增量更新对应 GEMINI.md、.agents/skills/repo-architecture/ 与 sync-state.json，并将改动放在独立分支或输出变更报告等我审阅。
  ```
- **配置要点（`sidecar.json` 示例）**：
  ```json
  {
    "builtin": "schedule",
    "args": [
      "CRON_TZ=Asia/Shanghai 0 9 * * 1",
      "agentapi",
      "new-conversation",
      "--",
      "Read .agents/index/sync-state.json for last_synced_commit. Run git diff --stat <last_synced_commit>..HEAD and read-only inspect any diff in CLAUDE.md. Audit GEMINI.md, sub-module GEMINI.md, and .agents/skills/ for drift only on changed modules. Do NOT scan the whole repository and NEVER modify CLAUDE.md or other AI tool configs. Write updates on an isolated git worktree branch and summarize the diff."
    ],
    "restart_policy": "always",
    "display_name": "Weekly Antigravity Context Sync",
    "description": "Every Monday at 9:00 AM (Asia/Shanghai), incrementally audits GEMINI.md and .agents/ against git diff since last_synced_commit.",
    "agent_permissions": {
      "workspace_uris": [
        "file://<workspace-root>"
      ],
      "access_grants": [
        "command(git log)",
        "command(git diff)",
        "command(python3 ./.agents/scripts/build_code_index.py)"
      ]
    }
  }
  ```
- **官方安全实践**：无人值守运行会自动拒绝未预先授权的操作，因此创建后务必先执行一次 **Dry-run 试运行**记录最小作用域权限（严禁使用 `command(*)`、`write_file(*)` 等通配符）；同时要求更新落在**独立 Git Worktree 分支**上，由人类 Review 后合入，避免污染当前工作分支。

### 5.2 方式 B：使用无头 `agy -p` 接入 GitHub Actions 定期提 Draft PR（团队推荐）

对于多人协作的中大仓库，建议将周级上下文巡检放入 CI 定时任务，仅输入最近提交摘要与受影响路径的 `--stat` Diff，执行完毕后校验无越界改动并自动开 **Draft PR**：

1. 拉取历史（如 `fetch-depth: 30`）并提取 `last_synced_commit..HEAD` 的提交摘要、目录结构变动统计及只读参考文件（如 `CLAUDE.md`）的变更 Diff。
2. 在无交互模式下调用 `agy -p "<增量审计指令>"`，限定只更新 `GEMINI.md`、`.agents/` 与 `sync-state.json`。
3. 运行强校验步骤：检查 `git diff --name-only` 绝不包含 `CLAUDE.md`、`.claude/`、`.cursor/`、`.cursorrules`、`.github/copilot-instructions.md` 等受保护路径，若命中立即失败退出。
4. 通过 PR 工具创建 **Draft PR** 交由仓库维护者审阅合并，绝不直接向默认分支 push。

## 反模式与避坑

- 直接修改、覆盖或用 symlink 替换 `CLAUDE.md`、`.cursorrules` 等其他 AI 工具文件，导致跨工具配置冲突或破坏团队既有工作流。
- 在 `GEMINI.md` 中盲目用 `@` 全量展开冗长的 `CLAUDE.md`，既挤占 24 KB 单文件上限与 20,000 tokens 规则预算，又混入 Claude Code 专属命令造成指令冲突。
- 把静态 `tree` 完整文件列表或大段易变接口清单硬编码进根 `GEMINI.md`，上线一周即漂移失效。
- 定期更新时让 Agent 每周重扫全库而非按 `git diff` 增量审计，浪费大量 Token 且容易引入大面积误改。
- 允许无人值守定时任务（Automation / CI Cron）直接推送默认主分支而不经过隔离分支 / Draft PR 人工审阅，导致错误上下文污染全团队。
- 仅在自然语言规则里口头禁止修改外部 AI 文件，而未配置 Project-Level `Deny` 权限与 `.agents/hooks.json` 的 `PreToolUse` 确定性拦截。

## 官方文档权威索引与关联阅读

- **官方全站索引**（所有 `docs/*` 页面均支持 URL 后缀 `.md` 直读）：`https://antigravity.google/llms.txt`
- **官方 Rules / Skills / Hooks 规范**：`https://antigravity.google/docs/rules.md`、`https://antigravity.google/docs/skills.md`、`https://antigravity.google/docs/hooks.md`
- **官方权限、定时自动化与 CLI 最佳实践**：`https://antigravity.google/docs/permissions.md`、`https://antigravity.google/docs/sidecars.md`、`https://antigravity.google/docs/cli/best-practices.md`、`https://antigravity.google/docs/cli/reference.md`
- **关联沉淀**：[[antigravity-overview-and-setup|Antigravity 概览与配置]] · [[antigravity-killer-workflows|Antigravity 杀手工作流]] · [[antigravity-pitfalls|Antigravity 常见踩坑]] · [[playbook-software-engineering|软件研发与工程编码 Playbook]] · [[template-coding-agents-md|工程编码 AGENTS.md 模板]] · [[claude-code-overview-and-setup|Claude Code 概览与配置]]
