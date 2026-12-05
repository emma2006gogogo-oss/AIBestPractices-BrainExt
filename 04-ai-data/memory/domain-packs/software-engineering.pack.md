# Domain Memory Pack: 软件研发 / 工程编码 (Software Engineering)

> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: software-engineering`

## 核心 Playbook：`playbook-software-engineering` (`02-curated-knowledge/04-domain-playbooks/software-engineering/playbook-software-engineering.md`)
- **定位**：定义以 Claude Code 为日常主力编码引擎、Google Antigravity 负责架构规划与 UI 验证、Codex 负责异步单测与跨模型审计的工程闭环。
- **主力编码确立**：**Claude Code** 是日常核心代码实现、复杂仓库级重构、终端深潜调试、Hooks 自动化守护与 Git Worktree 多线并行的**主力引擎（Primary Workhorse）**。
- **规划与 UI 闭环**：**Google Antigravity** 承担 `/grill-me` 需求澄清、Plan/Execute 架构设计、Browser Subagent 真实网页/前端交互验证与 `/swarm` 复杂协同。
- **异步验证与异构审计**：**Codex** 负责隔离沙箱内跑通长耗单测回归，并对 Claude Code 产出的核心 Diff 进行跨模型对抗式 Code Review。

## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）
- `antigravity-large-codebase-context-guide` (proven, `02-curated-knowledge/02-tools/antigravity/antigravity-large-codebase-context-guide.md`): 依据 Google Antigravity 官方文档与大仓上下文工程实践，规范中大规模代码库中的四层渐进式项目认知架构、多 AI 工具文件只读隔离与三重零污染守护，以及四级定期增量防漂移更新闭环。
- `case-cross-model-code-review` (proven, `02-curated-knowledge/05-case-studies/case-cross-model-code-review.md`): 复盘在增量缓存与并发索引任务中，如何用 Claude Code 主力编码后再交由 Codex 带着红队提示词抓出隐蔽并发与幂等性漏洞。
- `claude-code-pitfalls` (proven, `02-curated-knowledge/02-tools/claude-code/claude-code-pitfalls.md`): 总结 Claude Code 长会话上下文腐化、过度重构、测试断言弱化与配置膨胀等典型坑点。
- `codex-pitfalls` (proven, `02-curated-knowledge/02-tools/codex/codex-pitfalls.md`): 梳理 Codex 在异步任务描述、测试命令缺失、沙箱网络限制与过度推理延迟上的常见踩坑。
- `claude-code-overview-and-setup` (proven, `02-curated-knowledge/02-tools/claude-code/claude-code-overview-and-setup.md`): 确立 Claude Code 为日常软件研发/工程编码主力引擎，详解分层 CLAUDE.md、权限配置、Hooks 与 MCP 工程基线。
- `codex-killer-workflows` (proven, `02-curated-knowledge/02-tools/codex/codex-killer-workflows.md`): 详解 Codex 的三大高收益场景：跨模型对抗式 Diff 审计、后台自治单测修复环以及科研消融实验自动化执行。

## 可直接调用资产 (`03-reusable-assets/`)
- `checklist-pr-merge-gate` (`03-reusable-assets/checklists/checklist-pr-merge-gate.md`): 主力编码完成后合并主干前的必查清单，防止测试断言弱化、幽灵依赖与 UI 未实测合入。
- `template-coding-agents-md` (`03-reusable-assets/project-configs/template-coding-agents-md.md`): 面向工程编码仓库的精简高信噪比 AGENTS.md / CLAUDE.md 起始模板，确立 Claude Code 主力编码、Antigravity 规划/UI、Codex 审计分工。
- `checklist-public-publish-gate` (`03-reusable-assets/checklists/checklist-public-publish-gate.md`): 面向 GitHub Public 仓库推送与公开发文前的脱敏、版权、链接及索引同步最终核查清单。
- `prompt-cross-model-review` (`03-reusable-assets/prompts/prompt-cross-model-review.md`): 专用于由 Codex 或异构模型对 Claude Code 产出的 Git Diff 执行只找真 Bug、禁讲客套话的红队审计提示词。
- `skill-kb-steward` (`03-reusable-assets/skills/kb-steward/SKILL.md`): 知识库日常维护专用 Skill，覆盖口述记入 Inbox、提炼晋升、过期废弃、为新项目生成定制 AGENTS.md 及重编 04-ai-data。

## 权威溯源锚点 (`01-raw-sources/`)
- `raw-antigravity-migration-guides` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-migration-guides.md`)
- `raw-antigravity-remote-and-ssh` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-remote-and-ssh.md`)
- `raw-anthropic-claude-code-guide` (`01-raw-sources/official-guides/anthropic/raw-anthropic-claude-code-guide.md`)

## 高频避坑铁律
- [playbook-software-engineering] 用单一模型“自写自审”，导致隐藏的边界假设共振漏网（见 [[case-cross-model-code-review|跨模型代码审计战例]]）。
- [playbook-software-engineering] 跳过 `browser` subagent，仅凭静态编译通过或 `curl` 返回 200 就宣布前端功能完成。
- [antigravity-large-codebase-context-guide] 直接修改、覆盖或用 symlink 替换 `CLAUDE.md`、`.cursorrules` 等其他 AI 工具文件，导致跨工具配置冲突或破坏团队既有工作流。
- [antigravity-large-codebase-context-guide] 在 `GEMINI.md` 中盲目用 `@` 全量展开冗长的 `CLAUDE.md`，既挤占 24 KB 单文件上限与 20,000 tokens 规则预算，又混入 Claude Code 专属命令造成指令冲突。
- [antigravity-large-codebase-context-guide] 把静态 `tree` 完整文件列表或大段易变接口清单硬编码进根 `GEMINI.md`，上线一周即漂移失效。
