# Domain Memory Pack: 科学研究：芯片与 AI 算法 (Scientific Research)

> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: scientific-research`

## 核心 Playbook：`playbook-scientific-research` (`02-curated-knowledge/04-domain-playbooks/scientific-research/playbook-scientific-research.md`)
- **定位**：深度融入 Google Antigravity 科研能力（Science 插件生态、/boost、/goal、run_workflow、超长多模态上下文）与高阶推理模型，结合 Claude Code / Codex 完成芯片微架构与 AI 算法科研闭环。
- **Google Antigravity 科研能力全开**：以 **Scientific Literature** 插件检索合成文献并抽取实验数据，使用 **`/boost`** 做多视角科学推演，用 **`/goal`** 驱动长程/过夜自治探索，用 **`run_workflow` / `/swarm`** 并行筛选多组假设，并利用**超长多模态上下文**同时装载芯片微架构 Spec（ISA/内存层次）、算子论文与波形/实验曲线联合推理。
- **高阶推理模型守住理论底线**：在芯片面积/功耗/吞吐（PPA）权衡、Roofline 算术强度界限与算法收敛性推导上，使用高阶推理模型（GPT 推理系列 / Gemini 深度推演）做量化演算与红队反驳。
- **实验工程双保险**：**Claude Code（主力）** 编写算子（Triton/CUDA）、RTL 验证框架与训练/仿真脚本；**Codex** 在隔离环境批量跑消融实验与回归测试；全程严守 [[checklist-experiment-rigor|科研实验严谨性清单]]。

## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）
- `antigravity-chip-ai-research-guide` (proven, `02-curated-knowledge/02-tools/antigravity/antigravity-chip-ai-research-guide.md`): 严格依据 Google Antigravity 官方文档整理芯片与 AI 算法科研最佳实践，涵盖官方能力边界、四端形态选型、Scientific Literature 插件、验证闭环、多智能体编排、.agents 定制体系与 IP 沙箱安全基线。
- `case-multi-paper-world-model-synthesis` (proven, `02-curated-knowledge/05-case-studies/case-multi-paper-world-model-synthesis.md`): 完整演练如何用四阶闭环高效吃透 DreamerV3、JEPA、Genie 与 Cosmos 等世界模型论文集群，并核验公式与开源实现差异。
- `claude-code-pitfalls` (proven, `02-curated-knowledge/02-tools/claude-code/claude-code-pitfalls.md`): 总结 Claude Code 长会话上下文腐化、过度重构、测试断言弱化与配置膨胀等典型坑点。
- `codex-pitfalls` (proven, `02-curated-knowledge/02-tools/codex/codex-pitfalls.md`): 梳理 Codex 在异步任务描述、测试命令缺失、沙箱网络限制与过度推理延迟上的常见踩坑。
- `claude-code-overview-and-setup` (proven, `02-curated-knowledge/02-tools/claude-code/claude-code-overview-and-setup.md`): 确立 Claude Code 为日常软件研发/工程编码主力引擎，详解分层 CLAUDE.md、权限配置、Hooks 与 MCP 工程基线。
- `codex-killer-workflows` (proven, `02-curated-knowledge/02-tools/codex/codex-killer-workflows.md`): 详解 Codex 的三大高收益场景：跨模型对抗式 Diff 审计、后台自治单测修复环以及科研消融实验自动化执行。

## 可直接调用资产 (`03-reusable-assets/`)
- `prompt-research-hypothesis-stress-test` (`03-reusable-assets/prompts/prompt-research-hypothesis-stress-test.md`): 面向 AI 芯片微架构与算法创新的严密反驳与定量边界核查提示词，防伪创新与盲目调参。
- `checklist-experiment-rigor` (`03-reusable-assets/checklists/checklist-experiment-rigor.md`): 防范数值心算幻觉、数据泄漏、基线不公与遗漏失败实验的科研与分析核查清单。
- `prompt-cross-model-review` (`03-reusable-assets/prompts/prompt-cross-model-review.md`): 专用于由 Codex 或异构模型对 Claude Code 产出的 Git Diff 执行只找真 Bug、禁讲客套话的红队审计提示词。
- `prompt-paper-critical-reading` (`03-reusable-assets/prompts/prompt-paper-critical-reading.md`): 面向 Gemini 超长上下文与 Antigravity Scientific Literature 的多篇论文对比精读、隐藏假设挖掘与公式核查提示词。
- `skill-paper-deep-dive` (`03-reusable-assets/skills/paper-deep-dive/SKILL.md`): 封装前沿大模型、具身智能、世界模型与 AI 芯片论文的四阶伴学精读与源码核验流程。

## 权威溯源锚点 (`01-raw-sources/`)
- `raw-chip-ai-systems-reading-list` (`01-raw-sources/papers-and-reports/chip-and-ai-systems/raw-chip-ai-systems-reading-list.md`)
- `raw-embodied-world-models-reading-list` (`01-raw-sources/papers-and-reports/embodied-and-world-models/raw-embodied-world-models-reading-list.md`)
- `raw-frontier-llm-reading-list` (`01-raw-sources/papers-and-reports/frontier-llms/raw-frontier-llm-reading-list.md`)

## 高频避坑铁律
- [playbook-scientific-research] 让大模型在没有真实仿真/Profile 数据的情况下“脑补加速比或能耗数字”。
- [playbook-scientific-research] 论文综述阶段未运行 `citation-checker` 就直接引用间接转述的实验指标。
- [antigravity-chip-ai-research-guide] 让 Agent 凭记忆直接填写论文指标或芯片 PPA 数字，而不是通过本地文件 + `dataset-curator` / `citation-checker` 执行严格溯源核查。
- [antigravity-chip-ai-research-guide] 在没有本地测试、仿真或数值容差校验命令的情况下直接让 Agent 大改算法或算子代码，缺少官方强调的 Verification Loop。
- [antigravity-chip-ai-research-guide] 把大段 ISA 手册或冗长工具说明全部塞进 `AGENTS.md` / `GEMINI.md`，触发单文件 24 KB 截断或 20,000 tokens 预算降级，而不拆分为渐进式披露的 Skill + `references/`。
