# Domain Memory Pack: 数据分析 (Data Analysis)

> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: data-analysis`

## 核心 Playbook：`playbook-data-analysis` (`02-curated-knowledge/04-domain-playbooks/data-analysis/playbook-data-analysis.md`)
- **定位**：确立“严禁大模型心算统计量”铁律：由 Claude Code（主力）/ Codex 编写本地可复现 Python/DuckDB 脚本计算统计检验与图表，再由 Antigravity 生成可视化洞察与归因。
- **零心算铁律**：严禁让大模型通过文本推理直接估算均值、方差、分位数、相关系数或 p-value；所有数字必须由本地 Python / DuckDB / SQL 脚本实际运行输出。
- **脚本主力 + 可视化归因**：**Claude Code（主力） / Codex** 负责编写可复现的清洗、统计检验与图表生成脚本；**Google Antigravity** 负责结合图表与日志做异常点归因，并在 Artifacts / `generative_ui` 中呈现结论。

## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）
- `claude-code-overview-and-setup` (proven, `02-curated-knowledge/02-tools/claude-code/claude-code-overview-and-setup.md`): 确立 Claude Code 为日常软件研发/工程编码主力引擎，详解分层 CLAUDE.md、权限配置、Hooks 与 MCP 工程基线。
- `codex-killer-workflows` (proven, `02-curated-knowledge/02-tools/codex/codex-killer-workflows.md`): 详解 Codex 的三大高收益场景：跨模型对抗式 Diff 审计、后台自治单测修复环以及科研消融实验自动化执行。
- `codex-overview-and-setup` (proven, `02-curated-knowledge/02-tools/codex/codex-overview-and-setup.md`): 定位 Codex 在个人栈中的角色——异步沙箱测试回归、批量迁移与对 Claude Code 产出的跨模型对抗审计。
- `model-gpt-codex-best-practices` (proven, `02-curated-knowledge/03-models/gpt-and-codex/model-gpt-codex-best-practices.md`): 总结 GPT 与 Codex 推理模型的正确打开方式：目标导向提示、定界符隔离上下文、高难度理论推演与代码对抗审计。
- `model-open-weights-best-practices` (experimental, `02-curated-knowledge/03-models/open-weights/model-open-weights-best-practices.md`): 梳理 DeepSeek、Qwen 等开源权重模型在本地隐私部署、高频低成本批处理与算法基线对照中的使用策略。
- `claude-code-killer-workflows` (proven, `02-curated-knowledge/02-tools/claude-code/claude-code-killer-workflows.md`): 沉淀 Claude Code 作为主力编码引擎的四大高频实战流：Plan-Edit-Verify、Git Worktree 并行、Hooks 确定性门禁与论文公式对齐源码验证。

## 可直接调用资产 (`03-reusable-assets/`)
- `checklist-experiment-rigor` (`03-reusable-assets/checklists/checklist-experiment-rigor.md`): 防范数值心算幻觉、数据泄漏、基线不公与遗漏失败实验的科研与分析核查清单。
- `template-research-agents-md` (`03-reusable-assets/project-configs/template-research-agents-md.md`): 面向芯片微架构、算子优化与 AI 算法实验仓库的 AGENTS.md 模板，强调随机种子固定、基线对照与严禁编造实验指标。
- `skill-kb-steward` (`03-reusable-assets/skills/kb-steward/SKILL.md`): 知识库日常维护专用 Skill，覆盖口述记入 Inbox、提炼晋升、过期废弃、为新项目生成定制 AGENTS.md 及重编 04-ai-data。

## 权威溯源锚点 (`01-raw-sources/`)
- `raw-anthropic-claude-code-guide` (`01-raw-sources/official-guides/anthropic/raw-anthropic-claude-code-guide.md`)
- `raw-antigravity-cli-best-practices` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-cli-best-practices.md`)
- `raw-antigravity-permissions-and-sandbox` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-permissions-and-sandbox.md`)

## 高频避坑铁律
- [playbook-data-analysis] 直接把 500 行 CSV 粘贴进聊天框让模型“总结趋势并计算同比增长率”（极易出现计算错误和行对齐幻觉）。
- [playbook-data-analysis] 只报告平均值而不检查中位数、P95/P99 与样本量。
- [claude-code-overview-and-setup] 把几千行架构文档全塞进根目录 `CLAUDE.md`，导致每轮对话开局就浪费大量输入上下文且稀释核心指令权重。
- [claude-code-overview-and-setup] 在没有建立可运行单测命令的情况下让 Claude Code 直接动手重构核心模块。
- [codex-killer-workflows] 让 Codex Review 整个未分拆的巨型提交（超过 1,500 行 Diff 时注意力会稀释，应按模块或 Commit 分批审计）。
