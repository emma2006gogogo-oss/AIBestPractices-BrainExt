# Domain Memory Pack: 深度调研写作 (Research & Writing)

> 自动编译的高密度工作域记忆包（仅供 AI 极速加载，严禁手改）。`domain: research-and-writing`

## 核心 Playbook：`playbook-research-and-writing` (`02-curated-knowledge/04-domain-playbooks/research-and-writing/playbook-research-and-writing.md`)
- **定位**：以 Google Antigravity 超长上下文为全局统合与成文中枢，协同 Grok 实时情报、01-raw-sources 权威报告与去 AI 腔精修流完成高质量深度输出。
- **Google Antigravity 超长上下文主场**：在深度行业/技术调研写作中，**Google Antigravity 凭借百万级超长上下文**作为核心统合与成文中枢——一次原生装入数十份权威一手报告、学术论文与调研笔记，彻底避免传统 RAG 切块导致的论据割裂与细节丢失。
- **多源互补**：**Grok** 补充实时动态与正反方一线争议；**NotebookLM** 可辅助前期海量资料的带引用聚类与主题问答；重要报告指针沉淀进 `01-raw-sources/`。
- **逻辑先于文采，去 AI 腔收尾**：先用 `/boost` 在长上下文中提炼共识/冲突矩阵与结构化大纲，在 Artifacts 中内嵌 Mermaid 图表与 KaTeX 公式成稿，最后必跑 [[prompt-de-ai-slop-editor|去 AI 腔精修提示词]]。

## 关联工具、路由与实战指南（按 `kb_query.py digest <slug>` 按需下钻）
- `notebooklm-pitfalls` (proven, `02-curated-knowledge/02-tools/notebooklm/notebooklm-pitfalls.md`): 明确 NotebookLM 的能力边界：非代码 IDE、非实时爬虫、不适合替代原文数学推导与低信噪比二手资料堆砌。
- `grok-pitfalls` (proven, `02-curated-knowledge/02-tools/grok/grok-pitfalls.md`): 规避社交媒体回音室、营销号转发失真、未核实基准传言与时效错位等 Grok 使用陷阱。
- `model-grok-best-practices` (proven, `02-curated-knowledge/03-models/grok/model-grok-best-practices.md`): 总结 Grok 模型在实时 X/Web 情报检索、技术路线争议探测与一手链接溯源上的提示词技巧。
- `notebooklm-overview-and-workflows` (proven, `02-curated-knowledge/02-tools/notebooklm/notebooklm-overview-and-workflows.md`): 定位 NotebookLM 为科技论文与专题资料的“零幻觉伴学中枢”，通过严格信源溯源问答、思维导图与 Audio Overview 建立领域直觉。
- `grok-overview-and-workflows` (proven, `02-curated-knowledge/02-tools/grok/grok-overview-and-workflows.md`): 定义 Grok 在知识工作流中的“前哨情报官”角色：追踪论文作者 X Thread、开源复现坑点、实时行业争议与竞品真实槽点。
- `model-claude-best-practices` (proven, `02-curated-knowledge/03-models/claude/model-claude-best-practices.md`): 总结 Claude 系列在主力编码、长程工具调用与高质感中文写作中的提示词结构、上下文控制与避坑心法。

## 可直接调用资产 (`03-reusable-assets/`)
- `template-writing-agents-md` (`03-reusable-assets/project-configs/template-writing-agents-md.md`): 面向长篇行业/技术研报与综述写作仓库的 AGENTS.md 模板，约束信源目录隔离、长上下文全量引用与去 AI 腔风格要求。
- `checklist-public-publish-gate` (`03-reusable-assets/checklists/checklist-public-publish-gate.md`): 面向 GitHub Public 仓库推送与公开发文前的脱敏、版权、链接及索引同步最终核查清单。
- `prompt-de-ai-slop-editor` (`03-reusable-assets/prompts/prompt-de-ai-slop-editor.md`): 清除长篇调研报告与技术文章中的空洞模板套话、伪平衡排比与无证据形容词，提升信息密度与可读性。
- `skill-kb-steward` (`03-reusable-assets/skills/kb-steward/SKILL.md`): 知识库日常维护专用 Skill，覆盖口述记入 Inbox、提炼晋升、过期废弃、为新项目生成定制 AGENTS.md 及重编 04-ai-data。

## 权威溯源锚点 (`01-raw-sources/`)
- `raw-antigravity-browser-and-ide` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-browser-and-ide.md`)
- `raw-xai-grok-guide` (`01-raw-sources/official-guides/xai/raw-xai-grok-guide.md`)
- `raw-antigravity-customization-rules-skills` (`01-raw-sources/official-guides/antigravity/official-docs/raw-antigravity-customization-rules-skills.md`)

## 高频避坑铁律
- [playbook-research-and-writing] 未先对齐核心论点与一手证据表，就直接让模型“写一篇 5000 字深度研报”（必然堆砌正确废话与编造数据）。
- [playbook-research-and-writing] 使用传统小切片 RAG 撰写深度对比综述，导致同一概念在不同报告中的前提条件丢失。
- [notebooklm-pitfalls] 只听完 Audio Overview 就以为已经读懂论文（播客只负责建立宏观地图，不替代公式推导与源码对齐）。
- [grok-pitfalls] 不看原文出处就把“某博主声称某模型跑分吊打 XX”作为科研或产品立项依据。
- [model-grok-best-practices] 未经一手论文/代码核验，直接采信 Grok 抓回来的社区传言或未标注日期的基准对比图。
