# Domain Memory Pack: 产品设计 (Product Design)

> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: product-design`

## 核心 Playbook：`playbook-product-design` (`02-curated-knowledge/04-domain-playbooks/product-design/playbook-product-design.md`)
- **定位**：结合 Antigravity /grill-me 压力测试、Grok 竞品真实用户槽点挖掘与交互式 HTML 原型/PRD 快速验证的产品设计工作流。
- **先反问、再画原型**：用 Antigravity 的 `/grill-me` 在写 PRD 前把模糊需求中的交互死角、异常状态与用户成本逼出来。
- **真实槽点取代想象需求**：用 Grok 检索过去数月真实用户在 X/社区对竞品的具体抱怨，作为差异化切入点。
- **可点击原型先于长篇 PRD**：用 Antigravity 生成可交互 HTML 原型（或 `generative_ui`）并通过 Browser 亲手点击走查核心路径。

## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）
- `grok-pitfalls` (proven, `02-curated-knowledge/02-tools/grok/grok-pitfalls.md`): 规避社交媒体回音室、营销号转发失真、未核实基准传言与时效错位等 Grok 使用陷阱。
- `model-grok-best-practices` (proven, `02-curated-knowledge/03-models/grok/model-grok-best-practices.md`): 总结 Grok 模型在实时 X/Web 情报检索、技术路线争议探测与一手链接溯源上的提示词技巧。
- `grok-overview-and-workflows` (proven, `02-curated-knowledge/02-tools/grok/grok-overview-and-workflows.md`): 定义 Grok 在知识工作流中的“前哨情报官”角色：追踪论文作者 X Thread、开源复现坑点、实时行业争议与竞品真实槽点。
- `antigravity-killer-workflows` (proven, `02-curated-knowledge/02-tools/antigravity/antigravity-killer-workflows.md`): 详解 Antigravity 的六大高杠杆工作流，重点包含 Scientific Literature 科研文献全链路、/grill-me、/boost、/goal、/swarm、Browser 验证与百万上下文统筹。
- `antigravity-pitfalls` (proven, `02-curated-knowledge/02-tools/antigravity/antigravity-pitfalls.md`): 总结 Antigravity 在工作区路径、终端沙箱、Subagent 隔离与浏览器验证中最高频的翻车点及预防策略。
- `model-gemini-best-practices` (proven, `02-curated-knowledge/03-models/gemini/model-gemini-best-practices.md`): 沉淀 Gemini 系列在百万级长上下文统合、原生多模态（论文架构图/波形/芯片 Spec）与科研多视角推演中的调优方法。

## 可直接调用资产 (`03-reusable-assets/`)
- `prompt-de-ai-slop-editor` (`03-reusable-assets/prompts/prompt-de-ai-slop-editor.md`): 清除长篇调研报告与技术文章中的空洞模板套话、伪平衡排比与无证据形容词，提升信息密度与可读性。
- `skill-kb-steward` (`03-reusable-assets/skills/kb-steward/SKILL.md`): 知识库日常维护专用 Skill，覆盖口述记入 Inbox、提炼晋升、过期废弃、为新项目生成定制 AGENTS.md 及重编 04-ai-data。

## 权威溯源锚点 (`01-raw-sources/`)
- `raw-antigravity-browser-and-ide` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-browser-and-ide.md`)
- `raw-xai-grok-guide` (`01-raw-sources/official-guides/xai/raw-xai-grok-guide.md`)
- `raw-antigravity-hooks-mcp-plugins` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-hooks-mcp-plugins.md`)

## 高频避坑铁律
- [playbook-product-design] 跳过异常态（空状态、加载超时、权限拒绝）直接产出静态美观截图。
- [playbook-product-design] 只凭个人主观喜好做需求，不验证真实目标用户是否真的存在该高频痛点。
- [grok-pitfalls] 不看原文出处就把“某博主声称某模型跑分吊打 XX”作为科研或产品立项依据。
- [model-grok-best-practices] 未经一手论文/代码核验，直接采信 Grok 抓回来的社区传言或未标注日期的基准对比图。
- [grok-overview-and-workflows] 把 Grok 当作代码编辑器或长文档严密逻辑审计器（它擅长广度与实时信号，严密推理与代码落地应交回 Antigravity / Claude Code / Codex）。
