---
id: kb-architecture-plan
title: AIBestPractices-BrainExt 知识库完整规划与演进蓝图（v1.0 → v2.1）
layer: governance
doc_type: constitution
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - product-design
  - research-and-writing
  - data-analysis
tools:
  - antigravity
  - claude-code
  - codex
  - grok
  - notebooklm
models:
  - claude
  - gpt-and-codex
  - gemini
  - grok
  - open-weights
tags:
  - governance
  - architecture
  - planning
  - blueprint
  - progressive-disclosure
summary: 完整留档 AIBestPractices-BrainExt 知识库从 v1.0 初始构想到 v2.0 五层正交架构与 AI 数据层设计，再到 v2.1 定稿方案的全部规划细节、协同矩阵与落地路线图。
---

# AIBestPractices-BrainExt 知识库完整规划与演进蓝图（v1.0 → v2.1）

> 本文档完整归档 **AIBestPractices-BrainExt（AI 最佳实践外脑）** 建库规划会话的最终定稿方案与演进脉络，作为 [[constitution|知识库宪章]] 的顶层架构蓝图与设计依据。

## 核心结论

- **建库背景与目标**：面向高频使用 **Antigravity、Claude Code、Codex、Grok、NotebookLM** 及主流前沿大模型的日常工作场景，构建一套 **“人机共读、动静分离、时效防腐、开源合规”** 的外脑知识库，并托管为 GitHub Public 仓库。
- **架构演进路线**：
  - **v1.0（初始构想）**：确立“工具层（Harness）× 模型层（LLM）× 场景层（Playbooks）”三层解耦理念、卡片式高信噪比文档规范与低摩擦 Inbox 沉淀闭环。
  - **v2.0（五层正交升级）**：引入 **治理层（00）**、**只读原始数据层（01）**、**可变人类精炼层（02）**、**可执行资产层（03）** 与 **仅供 AI 消费的 AI 数据层（04）**；设计四级渐进式披露、有向知识图谱、Git 友好混合检索、六大工作域基线，以及 MDFree `[[WikiLinks]]` / VitePress / GitHub 三端兼容与公开仓库安全防线。
  - **v2.1（最终定稿）**：确立 **Claude Code 为日常编码主力**、纳入 **NotebookLM 零幻觉伴学环**（增设 `02-tools/notebooklm/`）、深度融入 **Google Antigravity 科研插件生态（Scientific Literature 等）与 `/boost`/`/goal`/`/swarm` 自治科研能力**，以及强化 **Google Antigravity 百万级超长上下文作为深度调研写作中枢**。

---

## 一、 核心设计理念（解决 AI 知识库常见的 3 大痛点）

1. **三层解耦（防混乱）**：避免把“模型脾气”、“工具功能”和“业务工作流”混写在一起导致工具一升级整篇作废。拆分为 **工具层（Harness） × 模型层（LLM） × 场景层（Playbooks）**，并通过一张全局路由表（[[tool-task-routing-matrix|全局路由决策矩阵]]）串联。
2. **人机共读（真·外脑）**：不仅给人查（结构化速查表、MDFree 双链阅读、VitePress 静态站与 GitHub 开源展示），也给 AI 读（内置 `AGENTS.md` / `CLAUDE.md`、标准化 `Skills` 与 `04-ai-data/` 机器友好索引）。在新项目中可直接复用这里的资产，维护本库时也可由 AI 辅助自动归档。
3. **时效防腐（防过期）**：AI 领域演进极快，6 个月前的技巧可能已成反模式。所有实践条目强制携带 **`验证日期（last_verified） + 生命周期状态（status） + 置信度（confidence）`** 元数据，并保留版本演进与废弃档案。

### 1.1 高信噪比文档结构规范

所有核心文档统一采用 **“结论先行 + Do / Don't 对比 + 可复制片段”** 的卡片式结构：

- **统一 Frontmatter（防腐标签）**：包含 `id`、`title`、`layer`、`doc_type`、`status`、`confidence`、`last_verified`、`domains`、`tools`、`models`、`tags`、`summary` 等受控字段。
- **工具层（`02-tools/<tool>/`）标准模块拆分**：
  - `overview-and-setup`：**核心甜区、边界与配置机制**（什么时候首选它、什么时候别用它；规则文件加载优先级、MCP、权限与沙箱最佳实践）。
  - `killer-workflows`：**杀手级特性用法**（每个工具独有的提效大招与快捷键/斜杠命令）。
  - `pitfalls`：**常见翻车点与解法**（如死循环修改、幻觉、上下文腐化、Token 暴涨的应对）。

### 1.2 日常维护与知识流转闭环

```mermaid
flowchart LR
    A["日常工作踩坑 / 发现妙招"] -->|随手一句话丢入| B["02-curated-knowledge/00-inbox/quick-notes.md"]
    B -->|对 AI 说：整理 Inbox| C["AI 按 AGENTS.md 与知识库管家 Skill 提炼归档"]
    C --> D["02-tools / 03-models / 04-domain-playbooks"]
    D -->|沉淀可复用配置| E["03-reusable-assets (Skills / 模板 / Prompts)"]
    D -->|编译增量索引与图谱| F["04-ai-data (渐进式披露 / 领域记忆包)"]
    E -->|软链或复制到新项目| A
```

- **低负担输入**：工作忙时无需纠结分类，直接把心得或片段丢入 `00-inbox/quick-notes.md`；或直接口述让 AI 按 `AGENTS.md` 自动沉淀到对应文档。
- **高杠杆输出**：内置 [[skill-kb-steward|知识库管家 Skill]]，支持一键执行 **“归档 Inbox”**、**“检查超过 90 天未验证的过期实践”**、**“安全迁移废弃文档”** 与 **“为新项目生成定制版 `AGENTS.md`”**。

---

## 二、 五层正交总体架构与五大核心机制（v2.0 升级）

结合 **GitHub Public 开源展示**、**MDFree 双链 + VitePress 静态站**、**六大工作场景** 以及 **“人机分层 + 渐进式披露”** 需求，知识库采用 **五层正交架构**：

```mermaid
flowchart TB
    G["00-governance 治理层<br/>宪章规范 · 元数据 Schema · 脱敏校验 · 构建脚本"]

    subgraph Human["人类读写与开源展示域 (MDFree + GitHub + VitePress)"]
        R["01-raw-sources 原始数据层<br/>官方指南快照 · 权威报告 · 论文元数据 (只读不可变)"]
        C["02-curated-knowledge 人类精炼层<br/>五大工具 · 前沿模型 · 六大工作域 SOP · 演进与废弃"]
        A["03-reusable-assets 可执行资产层<br/>跨项目 Skills · Prompts · AGENTS.md 模板 · Checklists"]
    end

    subgraph Machine["仅供 AI 消费域 (省 Token · 数据穿透 · 长期记忆)"]
        AI["04-ai-data AI 数据层<br/>L0-L2 渐进式披露 · 语义知识图谱 · 增量向量索引 · 领域记忆包"]
    end

    G -->|约束格式与生命周期| Human
    G -->|运行脚本自动编译| AI
    R -->|DERIVED_FROM 向上溯源| C
    C -->|IMPLEMENTS 提炼资产| A
    R -->|切片与行号映射| AI
    C -->|蒸馏摘要与图谱边| AI
```

### 2.1 原始数据层（`01`）vs 人类精炼层（`02`）：动静分离与五态生命周期

- **原始数据层（只读锚点，Immutable Ground Truth）**：所有外部权威指南统一附带溯源头（`source_url`、`publisher`、`fetched_at`、`content_sha256`、`license_note`）。**绝不在此层直接混写个人批注**；官方更新时仅替换快照并记录版本变化。
- **人类精炼层（五态演进，Living & Mutable）**：每篇笔记在 Frontmatter 中声明 `status`：
  `draft`（随手记） → `experimental`（初步有效） → `proven`（成熟基线） → `stale`（超 90 天未复核或底层模型换代预警） → `deprecated`（已失效）。
- **“废弃不删除”原则**：当模型升级导致旧经验失效（例如老式手动 CoT 提示词在新推理模型上产生负优化），文档移入 `02-curated-knowledge/99-deprecated/`，设置 `status: deprecated`，并标注 `superseded_by` 与 `deprecation_reason`。AI 检索时自动过滤过期方法，同时在追问“为什么不再这样做”时保留历史依据。

### 2.2 AI 数据层（`04-ai-data`）：渐进式披露 + 数据穿透 + 向量化 + 长期记忆

这是整个外脑降低 Token 消耗、提升跨文档推理能力的核心引擎（严禁人工或 Agent 手改，完全由 `build_ai_layer.py` 编译生成）：

1. **四级渐进式披露（解决大文档撑爆上下文，节省 85%~95% Token）**：
   - **L0 路由层（~1.5K Tokens）**：AI 接到任务先读 `04-ai-data/index/manifest.json`，锁定高度相关的 2~3 个 `slug`。
   - **L1 导航层（~150 Tokens/篇）**：读取 `04-ai-data/digests/digests.jsonl` 中对应文档的浓缩结论与 **`section_map`（章节标题 → 原文精确行号区间 `start_line` / `end_line` + Token 预估）**。
   - **L2 切片层（~300 Tokens/块）**：通过 `kb_query.py` 直接召回精准切片（`chunks.jsonl`，自带 `[工具 > 模块 > 主题]` 面包屑，防断章取义）。
   - **L3 按行回源**：只有需要完整模板或核对细节时，AI 才按精确行号区间抽取原大文档的几十行。
2. **知识图谱与数据穿透（`04-ai-data/graph/nodes.jsonl` & `edges.jsonl`）**：
   编译脚本自动解析 Frontmatter 关系字段与正文 `[[WikiLinks]]`，生成 **6 类有向边**：
   - `DERIVED_FROM`：从个人心得**向上穿透**到 `01-raw-sources` 官方文档或论文元数据卡；
   - `VALIDATED_BY`：从方法论**向下穿透**到 `05-case-studies` 的真实实验/工程战例；
   - `SUPERSEDES` / `CONFLICTS_WITH`：识别新旧替代关系，或不同模型间的策略冲突；
   - `IMPLEMENTS`：从 Playbook **横向穿透**到 `03-reusable-assets` 中可直接调用的 `Skill` 或模板；
   - `RELATES_TO`：捕获正文双链形成的跨领域知识联想（如“世界模型论文复现”关联“Codex 沙箱实验验证”）。
3. **Git 友好的混合向量方案（`04-ai-data/vectors/`）**：
   - 采用 **`BM25 关键词 + 图谱元数据过滤（默认排除 deprecated） + 稠密向量语义相似度`** 混合检索。
   - 通过 `chunk-hashes.json` 做 SHA-256 增量比对，只为修改过的段落重算 Embedding；底层支持轻量单文件本地向量库（如 `sqlite-vec` 或 `LanceDB`），并在无向量环境的极简模式下自动降级为纯 Python 标准库的 `BM25 + 图谱穿透` 检索，确保零配置开箱即用。
4. **AI 加工的长期记忆（`04-ai-data/memory/`）**：
   - 编译生成 **6 个领域的极速记忆包（`domain-packs/*.pack.md`，每份约 500~800 Tokens）**，日常开新任务时读一份对应领域的 `.pack.md` 即可瞬间装载核心偏好与避坑铁律。
   - 配套维护 `anti-patterns.jsonl`（浓缩版全局避坑黑名单）与 `open-questions.jsonl`（跨文档观点冲突或待实验验证假设）。

### 2.3 GitHub Public 开源合规与安全治理（`00-governance`）

针对涉及**芯片研究、AI 算法与前沿产品**的背景，公开仓库内置两道防线：

1. **版权边界防线**：`01-raw-sources/papers-and-reports/` 只存论文结构化元数据、ArXiv/DOI 链接与合规短摘录，绝不直接上传受版权保护的全文 PDF；官方文档指针保留完整出处与许可说明；仓库采用双许可声明（代码/脚本 MIT + 原创文档 CC-BY-4.0）。
2. **机密与隐私防线**：`00-governance/scripts/validate_kb.py` 自动拦截真实 API Key、本机绝对路径（统一使用 `<workspace-root>` 或 `~/Projects/...` 占位）、内部项目代号与私有链接。

### 2.4 MDFree + `[[WikiLinks]]` + VitePress + GitHub 三端兼容规范

- **全局唯一小写 `kebab-case` 命名**：所有核心知识文档具有全局唯一文件名（如 `antigravity-killer-workflows.md`），且文件名与 Frontmatter 的 `id` 一致，确保在 MDFree 中写 `[[antigravity-killer-workflows]]` 或 `[[antigravity-killer-workflows|Antigravity 杀手级工作流]]` 均可精准双向关联。
- **双轨链接策略**：各目录入口 `README.md` 使用标准相对路径链接确保 GitHub 网页直接点击丝滑跳转；正文内部交叉引用统一采用 `[[slug|可读名称]]`，并在 `.vitepress/config.mts` 中预置构建期双链转换插件与侧边栏配置，同时排除 `04-ai-data/`。

---

## 三、 v2.1 定稿微调与六大工作域黄金协同矩阵

在 v2.0 架构基础上，结合实际工作流偏好完成四项关键微调，形成 **v2.1 定稿方案**：

### 3.1 四项核心微调完善点

1. **软件研发 / 编码（确立 Claude Code 核心主力地位）**：明确 **Claude Code 为日常主力编码引擎（Primary Workhorse）**，承担核心代码编写、跨文件重构、终端深潜调试与 Git Worktree/Hooks 工程流；Antigravity 侧重架构规划、UI/浏览器验证与多智能体编排；Codex 侧重异步单测回归与异构交叉 Review。
2. **科技论文学习（纳入 NotebookLM 零幻觉伴学环）**：在 `02-tools/` 中正式增设 `notebooklm/` 专项目录，形成 **“Grok 抓一手动态 → NotebookLM 严格信源锚定问答/思维导图/播客伴学 → Antigravity (Gemini) 百万上下文跨篇精读 → Claude Code 对照源码复现”** 的四阶学习闭环。
3. **科学研究（深度融入 Google Antigravity 科研能力）**：系统纳入 Antigravity 的 **Science 官方插件生态**（如 **Scientific Literature** 插件内置的 arXiv / OpenAlex / Europe PMC 文献检索、`paper-finder` 全文拉取、`paper-processing` 结构化拆解、`dataset-curator` 科学数据提取与 `citation-checker` 引文核查）、**`/boost`**（多视角深度推演与严密求证）、**`/goal`**（长程/过夜自治科研探索）、**`/swarm` 与并行工作流**（多假设并行验证），以及利用 **超长多模态上下文** 同时装载芯片架构 Spec、多篇论文与实验曲线做联合推演。
4. **深度调研写作（强化 Google Antigravity 超长上下文中枢）**：将 Antigravity 作为长文调研的**全局统合与写作中枢**——利用百万级超长上下文一次性原生吞入数十份 `01-raw-sources` 权威报告与文献（彻底避免传统 RAG 分块带来的上下文割裂与细节丢失），配合 Artifacts 结构化迭代、Mermaid 图表与公式渲染完成高质量输出。

### 3.2 六大日常工作域 × 跨工具黄金协同矩阵（v2.1 定稿基线）

| 日常工作域 | 跨工具 / 跨模型黄金协同范式（v2.1 定稿基线） |
| :--- | :--- |
| **1. 软件研发 / 工程编码** | **【主力编码】Claude Code**：承担日常核心代码实现、复杂仓库级重构、终端调试、Hooks 自动化守护与 Git Worktree 多线并行。<br>**【规划与 UI 闭环】Google Antigravity**：负责 `/grill-me` 需求澄清、Plan/Execute 架构设计、Browser Subagent 实时网页/前端交互验证、`/swarm` 复杂任务协同。<br>**【异步验证与异构审计】Codex**：后台沙箱自治跑单测闭环，并对 Claude Code 产出的核心变更做跨模型对抗式 Code Review。 |
| **2. 科技论文学习**<br>*(大模型 / 具身智能 / 世界模型)* | **① 社区一手情报（Grok）**：检索 X 上作者解读 Thread、开源复现踩坑与论文未明写的工程 Trick。<br>**② 零幻觉伴学与知识内化（NotebookLM）**：将同方向论文簇（PDF/博客/开源文档）打包建立专属专题库，利用严格信源溯源问答、思维导图与 **Audio Overview 深度对谈播客**快速建立领域直觉。<br>**③ 全量对比精读（Google Antigravity / Gemini）**：凭借超长上下文与多模态能力，同屏喂入多篇关联论文全文、附录证明、架构图与实验表，拆解方法演进脉络与数学推导。<br>**④ 源码映射复现（Claude Code）**：拉取开源仓库，将论文核心公式与代码实现逐行对齐验证。 |
| **3. 科学研究**<br>*(芯片架构 & AI 算法)* | **【科研文献与长程推演】Google Antigravity**：调用官方 **Science 插件生态**（Scientific Literature 等）检索合成前沿预印本；开启 `/boost` 做多视角科学假设推演与严密验证；用 `/goal` 驱动长时程自治探索，用 `/swarm` 并行筛查方案；利用**超长多模态上下文**同时装载芯片微架构手册（ISA/Spec）、算子论文与波形/实验图谱，并在 Artifacts / `generative_ui` 中维护交互式实验日志。<br>**【理论边界求证】高阶推理模型（GPT/o系列 · Gemini Deep Think）**：算法数学上下界推导、芯片面积/功耗/吞吐 Trade-off 量化演算 + 防幻觉交叉核验。<br>**【实验工程落地】Claude Code（主力编写算子/RTL/实验框架）+ Codex（自动化跑消融实验与回归测试）**。 |
| **4. 产品设计** | **Google Antigravity**（`/grill-me` 拷问式暴露交互死角与边界条件） → **Grok**（实时挖掘真实用户槽点与竞品口碑） → **Google Antigravity**（通过 `generative_ui` / Browser 快速构建可交互 HTML 原型并输出结构化 PRD）。 |
| **5. 深度调研写作** | **① 多源情报采集**：Grok 捕捉实时行业动态与正反方争议 + 权威白皮书/一手报告归档入 `01-raw-sources/`（可辅以 NotebookLM 做初步信源聚类）。<br>**② 超长上下文全局统合与成文（Google Antigravity 主场）**：依托百万级**超长上下文**一次性装入全量原始报告、论文与历史笔记，避免切片摘要导致的论据失真；结合 `/boost` 提炼跨文档共识与冲突点，在 Artifacts 中完成大纲推演、图表/公式内嵌与去 AI 腔精修。 |
| **6. 数据分析** | **本地可复现脚本流**：严禁大模型心算统计指标；由 **Claude Code（主力） / Codex** 在本地沙箱编写可复现的 Python / DuckDB 分析与统计检验脚本，结合 **Google Antigravity** 生成交互式可视化面板与异常点归因报告。 |

---

## 四、 完整目录结构蓝图（v2.1 定稿版）

```text
AIBestPractices-BrainExt/
├── README.md                          # GitHub 门面（项目定位、五层架构图、中英导览）
├── LICENSE                            # 双许可声明：代码/脚本 MIT + 原创文档 CC-BY-4.0
├── .gitignore                         # 忽略本地环境缓存、未脱敏临时文件与大体积二进制缓存
├── AGENTS.md                          # AI 全局入口协议（强制引导 AI 优先走 04-ai-data 渐进式检索）
├── CLAUDE.md                          # Claude Code 入口协议（指向 AGENTS.md + 主力编码规范）
├── .vitepress/                        # 静态站配置（内置 [[WikiLinks]] 解析插件，排除 04-ai-data）
│
├── 00-governance/                     # 【治理层】全库最高准则与自动化工具链
│   ├── README.md                      #   治理层目录导览
│   ├── constitution.md                #   知识库宪章：分层边界、双链规范、开源合规与隐私红线
│   ├── kb-architecture-plan.md        #   本文件：知识库完整规划与演进蓝图（v1.0 → v2.1）
│   ├── taxonomy.yaml                  #   受控词表：层级、文档类型、五态、工具、模型、六大领域与边枚举
│   ├── schemas/                       #   Frontmatter 与 AI 数据层 JSON Schema 定义
│   ├── templates/                     #   原始资料、工具指南、模型卡、SOP、战例、废弃声明标准模板
│   ├── sops/                          #   治理流程：入库精炼、过期巡检与废弃、公开发布审查
│   └── scripts/                       #   纯 Python 3 治理与编译脚本：
│       ├── kb_common.py               #     公共解析、词表、双链与行号切片库
│       ├── validate_kb.py             #     校验元数据、唯一 Slug、死链、敏感信息与绝对路径扫描
│       ├── build_ai_layer.py          #     增量编译 L0-L2 摘要、行号切片表、知识图谱与记忆包
│       └── kb_query.py                #     供 AI 调用的本地混合检索、图谱穿透与领域包查询 CLI
│
├── 01-raw-sources/                    # 【原始数据层】权威资料只读快照（Immutable Ground Truth）
│   ├── official-guides/               #   官方原版最佳实践指针（附出处 URL、抓取日期与许可说明）
│   │   ├── anthropic/                 #     Claude Code 官方文档、Prompt Engineering、Agent 构建指南
│   │   ├── openai/                    #     Codex 指南、AGENTS.md 规范、Reasoning 模型指南
│   │   ├── google/                    #     Antigravity 官方文档 Sitemap、Gemini 长上下文与 NotebookLM 指南
│   │   └── xai/                       #     Grok 官方使用、Live Search 与 DeepSearch 指南
│   └── papers-and-reports/            #   经典论文/技术报告元数据卡（无受版权保护的全文 PDF）
│       ├── frontier-llms/             #     前沿大模型架构、Scaling、RLVR、Agent 论文卡
│       ├── embodied-and-world-models/ #     具身智能（VLA/Sim2Real）与世界模型核心论文卡
│       └── chip-and-ai-systems/       #     AI 芯片架构、算子优化、软硬协同权威资料卡
│
├── 02-curated-knowledge/              # 【人类精炼层】持续迭代的实战智慧（Living & Mutable）
│   ├── 00-inbox/                      #   随手记（quick-notes.md）与新特性雷达（changelog-radar.md）
│   ├── 01-routing-matrix/             #   工具×场景路由矩阵、模型能力矩阵、多工具黄金组合拳
│   ├── 02-tools/                      #   五大核心工具深潜（均按 定位配置 / 杀手流 / 避坑 组织）
│   │   ├── antigravity/               #     科研插件生态、/grill-me、/boost、/goal、/swarm、超长上下文
│   │   ├── claude-code/               #     编码主力定位、分层 CLAUDE.md、Hooks、Worktree 并行
│   │   ├── codex/                     #     异步沙箱验证、异构对抗式 Code Review、消融实验闭环
│   │   ├── grok/                      #     X 实时情报检索、DeepSearch、社区踩坑挖掘
│   │   └── notebooklm/                #     零幻觉信源锚定伴学、思维导图与 Audio Overview 播客流
│   ├── 03-models/                     #   前沿模型调优心法
│   │   ├── claude/
│   │   ├── gpt-and-codex/
│   │   ├── gemini/
│   │   ├── grok/
│   │   └── open-weights/              #     DeepSeek / Qwen 等开源权重模型特性与配合策略
│   ├── 04-domain-playbooks/           #   六大日常工作域端到端 SOP
│   │   ├── software-engineering/
│   │   ├── paper-learning/
│   │   ├── scientific-research/
│   │   ├── product-design/
│   │   ├── research-and-writing/
│   │   └── data-analysis/
│   ├── 05-case-studies/               #   真实实战复盘与避坑实录（Good Cases & Anti-Patterns）
│   └── 99-deprecated/                 #   已废弃经验归档（保留失效原因与替代双链，严禁物理删除）
│
├── 03-reusable-assets/                # 【可执行资产层】直接赋能外部项目的“武器库”
│   ├── skills/                        #   标准 SKILL.md 技能包（如 kb-steward、paper-deep-dive）
│   ├── project-configs/               #   面向代码仓/科研仓/写作仓定制的 AGENTS.md & CLAUDE.md 模板
│   ├── prompts/                       #   面向六大工作域的高信噪比元提示词
│   └── checklists/                    #   代码合入、实验设计、公开文章发布前的核查清单
│
└── 04-ai-data/                        # 【AI 数据层】仅供 AI 读取的中间表示（严禁人工手改）
    ├── README-AI.md                   #   AI 专用读取协议说明
    ├── index/
    │   └── manifest.json              #   [L0 全局路由] 全库文档清单、一句话触发条件、状态与领域标签
    ├── digests/
    │   └── digests.jsonl              #   [L1 导航层] 核心结论 + 大文档章节起止行号映射 (section_map)
    ├── chunks/
    │   └── chunks.jsonl               #   [L2 语义切片] 200-400 Token 自包含知识块（带面包屑与溯源行号）
    ├── graph/
    │   ├── nodes.jsonl                #   知识节点
    │   └── edges.jsonl                #   6 类有向语义穿透边
    ├── vectors/
    │   ├── chunk-hashes.json          #   SHA-256 增量哈希表
    │   └── bm25-index.json            #   本地 BM25 检索索引（可扩展本地稠密向量索引）
    └── memory/
        ├── domain-packs/              #   六大工作域 500-800 Token 极速上下文包（*.pack.md）
        ├── anti-patterns.jsonl        #   浓缩版全局避坑黑名单
        └── open-questions.jsonl       #   跨文档观点冲突或待实验验证假设
```

---

## 五、 分步落地执行路线图

知识库初始化按以下 **4 个步骤** 依次落地并闭环验证：

1. **Step 1（治理层与门面）**：创建完整五层目录树、`README.md`、`LICENSE`、`.gitignore`、`AGENTS.md` / `CLAUDE.md`、`00-governance/` 宪章、受控词表、JSON Schema、标准模板集、治理 SOP 及 `.vitepress` 基础配置（含 `[[WikiLinks]]` 插件）。
2. **Step 2（核心工具、模型与六大场景基线）**：编写全局路由决策矩阵、模型能力矩阵、多工具组合拳；建立五大工具（Antigravity / Claude Code / Codex / Grok / NotebookLM）与五大模型家族成熟最佳实践；落地六大工作域 Playbooks（融入 Scientific Literature 科研流）、首批官方指南指针与论文元数据卡、实战战例与废弃示范文档。
3. **Step 3（资产层与管家 Skill）**：创建内置的知识库维护 Skill（[[skill-kb-steward|知识库管家]]）、四阶论文精读 Skill（[[skill-paper-deep-dive|四阶论文精读]]），以及工程编码/科研/深度写作项目 `AGENTS.md` 模板、元提示词与核查清单。
4. **Step 4（AI 数据层构建与工具链跑通）**：编写并实跑 `validate_kb.py`、`build_ai_layer.py` 和 `kb_query.py`，生成首版 `04-ai-data/`（`manifest.json`、`digests.jsonl`、`chunks.jsonl`、`graph/`、`vectors/` 及六大领域 `domain-packs/*.pack.md`），确保校验 0 错误且开箱即用。

---

## 附录：v1.0 → v2.1 关键演进决策记录

| 版本 | 核心演进与新增能力 | 驱动需求 |
| :--- | :--- | :--- |
| **v1.0** | 工具层 × 模型层 × 场景层三层解耦 + Inbox/资产层/复盘层 + 轻量防腐标签 | 解决 AI 技巧随工具/模型升级快速混乱与过期的问题 |
| **v2.0** | 升级为 **00–04 五层正交架构**：拆分只读原始层与可变精炼层、引入治理层与 AI 数据层（L0–L3 渐进式披露、6 类有向图谱边、混合索引与领域记忆包）、三端链接兼容与 GitHub Public 脱敏/版权防线 | 满足开源托管、MDFree 双链 + VitePress、极低 Token 检索与数据穿透需求 |
| **v2.1** | 明确 **Claude Code 主力编码**、新增 **NotebookLM** 工具专项、强化 **Antigravity 科研插件与自治推演（`/boost`/`/goal`/`/swarm`）** 及 **超长上下文调研写作中枢** | 对齐六大日常工作域（研发、论文、芯片/AI 科研、产品、调研写作、数据分析）的真实主力分工 |
