# Domain Memory Pack: 科技论文学习 (Paper Learning)

> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: paper-learning`

## 核心 Playbook：`playbook-paper-learning` (`02-curated-knowledge/04-domain-playbooks/paper-learning/playbook-paper-learning.md`)
- **定位**：构建“Grok 抓一手社区情报 -> NotebookLM 零幻觉伴学播客 -> Antigravity Scientific Literature 与百万上下文对比精读 -> Claude Code 源码映射复现”的四阶学习闭环。
- **四阶递进学习环**：**Grok**（社区一手隐性情报） → **NotebookLM**（严格信源锚定问答、思维导图与 Audio Overview 播客伴学） → **Google Antigravity**（`Scientific Literature` 插件 + Gemini 百万级超长多模态上下文跨篇精读） → **Claude Code**（拉取开源仓库将公式逐行对齐源码）。
- **先建地图、再攻公式、最后代码证伪**：彻底避免一上来死磕单篇 PDF 附录导致只见树木不见森林。

## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）
- `antigravity-chip-ai-research-guide` (proven, `02-curated-knowledge/02-tools/antigravity/antigravity-chip-ai-research-guide.md`): 严格依据 Google Antigravity 官方文档整理芯片与 AI 算法科研最佳实践，涵盖官方能力边界、四端形态选型、Scientific Literature 插件、验证闭环、多智能体编排、.agents 定制体系与 IP 沙箱安全基线。
- `case-multi-paper-world-model-synthesis` (proven, `02-curated-knowledge/05-case-studies/case-multi-paper-world-model-synthesis.md`): 完整演练如何用四阶闭环高效吃透 DreamerV3、JEPA、Genie 与 Cosmos 等世界模型论文集群，并核验公式与开源实现差异。
- `notebooklm-pitfalls` (proven, `02-curated-knowledge/02-tools/notebooklm/notebooklm-pitfalls.md`): 明确 NotebookLM 的能力边界：非代码 IDE、非实时爬虫、不适合替代原文数学推导与低信噪比二手资料堆砌。
- `grok-pitfalls` (proven, `02-curated-knowledge/02-tools/grok/grok-pitfalls.md`): 规避社交媒体回音室、营销号转发失真、未核实基准传言与时效错位等 Grok 使用陷阱。
- `model-grok-best-practices` (proven, `02-curated-knowledge/03-models/grok/model-grok-best-practices.md`): 总结 Grok 模型在实时 X/Web 情报检索、技术路线争议探测与一手链接溯源上的提示词技巧。
- `notebooklm-overview-and-workflows` (proven, `02-curated-knowledge/02-tools/notebooklm/notebooklm-overview-and-workflows.md`): 定位 NotebookLM 为科技论文与专题资料的“零幻觉伴学中枢”，通过严格信源溯源问答、思维导图与 Audio Overview 建立领域直觉。

## 可直接调用资产 (`03-reusable-assets/`)
- `prompt-paper-critical-reading` (`03-reusable-assets/prompts/prompt-paper-critical-reading.md`): 面向 Gemini 超长上下文与 Antigravity Scientific Literature 的多篇论文对比精读、隐藏假设挖掘与公式核查提示词。
- `skill-paper-deep-dive` (`03-reusable-assets/skills/paper-deep-dive/SKILL.md`): 封装前沿大模型、具身智能、世界模型与 AI 芯片论文的四阶伴学精读与源码核验流程。
- `skill-kb-steward` (`03-reusable-assets/skills/kb-steward/SKILL.md`): 知识库日常维护专用 Skill，覆盖口述记入 Inbox、提炼晋升、过期废弃、为新项目生成定制 AGENTS.md 及重编 04-ai-data。

## 权威溯源锚点 (`01-raw-sources/`)
- `raw-chip-ai-systems-reading-list` (`01-raw-sources/papers-and-reports/chip-and-ai-systems/raw-chip-ai-systems-reading-list.md`)
- `raw-embodied-world-models-reading-list` (`01-raw-sources/papers-and-reports/embodied-and-world-models/raw-embodied-world-models-reading-list.md`)
- `raw-frontier-llm-reading-list` (`01-raw-sources/papers-and-reports/frontier-llms/raw-frontier-llm-reading-list.md`)

## 高频避坑铁律
- [playbook-paper-learning] 不看源码和社区复现反馈，盲信论文摘要里的 SOTA 提升曲线。
- [playbook-paper-learning] 把所有领域的论文全塞进同一个 NotebookLM 专题库，稀释信源交叉问答质量。
- [antigravity-chip-ai-research-guide] 让 Agent 凭记忆直接填写论文指标或芯片 PPA 数字，而不是通过本地文件 + `dataset-curator` / `citation-checker` 执行严格溯源核查。
- [antigravity-chip-ai-research-guide] 在没有本地测试、仿真或数值容差校验命令的情况下直接让 Agent 大改算法或算子代码，缺少官方强调的 Verification Loop。
- [antigravity-chip-ai-research-guide] 把大段 ISA 手册或冗长工具说明全部塞进 `AGENTS.md` / `GEMINI.md`，触发单文件 24 KB 截断或 20,000 tokens 预算降级，而不拆分为渐进式披露的 Skill + `references/`。
