# AIBestPractices-BrainExt

> 面向 AI 时代高强度个人工作者的 **人机共读“外脑”知识库**：将 **工具（Harness） × 模型（LLM） × 工作域场景（Playbooks）** 解耦沉淀，兼顾 **GitHub 公开展示 / MDFree 双链阅读 / VitePress 静态站** 与 **AI 四级渐进式披露检索**。

**AIBestPractices-BrainExt** is a dual-consumer (Human + AI) knowledge base capturing battle-tested workflows across **Antigravity, Claude Code, Codex, Grok, and NotebookLM**, plus frontier model families (**Claude, GPT/Codex, Gemini, Grok, Open-Weights**).

---

## 一、 五层正交架构

```mermaid
flowchart TB
    G["00-governance 治理层<br/>宪章规范 · 受控词表 · Schema · 脱敏校验 · 编译脚本"]

    subgraph Human["人类读写与开源展示域 (MDFree + GitHub + VitePress)"]
        R["01-raw-sources 原始数据层<br/>官方指南指针 · 权威论文元数据卡 (只读不可变)"]
        C["02-curated-knowledge 人类精炼层<br/>五大工具 · 五大模型 · 六大工作域 SOP · 演进与废弃"]
        A["03-reusable-assets 可执行资产层<br/>跨项目 Skills · Prompts · AGENTS.md 模板 · Checklists"]
    end

    subgraph Machine["仅供 AI 消费域 (省 Token · 数据穿透 · 长期记忆)"]
        AI["04-ai-data AI 数据层<br/>L0-L2 渐进式披露 · 语义知识图谱 · BM25/向量索引 · 领域记忆包"]
    end

    G -->|约束格式与安全红线| Human
    G -->|编译校验脚本生成| AI
    R -->|DERIVED_FROM 向上溯源| C
    C -->|IMPLEMENTS 提炼资产| A
    R -->|切片与行号映射| AI
    C -->|蒸馏摘要与图谱边| AI
```

---

## 二、 仓库导览（GitHub 相对路径直达）

| 层级 | 目录 | 核心定位与内容 | 入口文档 |
| :--- | :--- | :--- | :--- |
| **Layer 0: 治理层** | `00-governance/` | 宪章规范、受控词表、JSON Schema、模板、SOP 与纯 Python 工具链 | [00-governance/README.md](./00-governance/README.md) · [宪章](./00-governance/constitution.md) |
| **Layer 1: 原始数据层** | `01-raw-sources/` | 官方文档镜像指针与论文元数据卡（只读不可变，严禁混入个人批注） | [01-raw-sources/README.md](./01-raw-sources/README.md) |
| **Layer 2: 人类精炼层** | `02-curated-knowledge/` | 路由矩阵、五大工具、五大模型、六大工作域 SOP、实战复盘与废弃归档 | [02-curated-knowledge/README.md](./02-curated-knowledge/README.md) |
| **Layer 3: 可执行资产层** | `03-reusable-assets/` | 标准 `SKILL.md`、跨项目 `AGENTS.md` 模板、元提示词与核查清单 | [03-reusable-assets/README.md](./03-reusable-assets/README.md) |
| **Layer 4: AI 数据层** | `04-ai-data/` | 仅供 AI 消费的 L0-L2 渐进式索引、语义图谱、增量哈希与领域记忆包 | [04-ai-data/README-AI.md](./04-ai-data/README-AI.md) |

### 高频核心入口

- **AI 入口协议**：[AGENTS.md](./AGENTS.md) · [CLAUDE.md](./CLAUDE.md)
- **选型与路由矩阵**：[工具 × 任务路由矩阵](./02-curated-knowledge/01-routing-matrix/tool-task-routing-matrix.md) · [模型能力矩阵](./02-curated-knowledge/01-routing-matrix/model-capability-matrix.md) · [多工具组合拳](./02-curated-knowledge/01-routing-matrix/multi-tool-combo-patterns.md)
- **六大日常工作域 Playbooks**：
  1. [软件研发 / 工程编码](./02-curated-knowledge/04-domain-playbooks/software-engineering/playbook-software-engineering.md)（**Claude Code 主力编码** + Antigravity 规划/UI + Codex 异步审计）
  2. [科技论文学习](./02-curated-knowledge/04-domain-playbooks/paper-learning/playbook-paper-learning.md)（Grok 社区情报 → **NotebookLM** 伴学 → Antigravity Scientific Literature & Gemini 长上下文 → Claude Code 源码对齐）
  3. [科学研究（芯片 & AI 算法）](./02-curated-knowledge/04-domain-playbooks/scientific-research/playbook-scientific-research.md)（**Google Antigravity Science 插件 / `/boost` / `/goal` / `run_workflow` / 多模态长上下文** + 推理模型 + Claude Code / Codex 实验）
  4. [产品设计](./02-curated-knowledge/04-domain-playbooks/product-design/playbook-product-design.md)（`/grill-me` 需求压力测试 → Grok 竞品槽点 → 交互原型 & PRD）
  5. [深度调研写作](./02-curated-knowledge/04-domain-playbooks/research-and-writing/playbook-research-and-writing.md)（Grok/一手报告 + **Google Antigravity 百万级超长上下文统筹成文** + 去 AI 腔精修）
  6. [数据分析](./02-curated-knowledge/04-domain-playbooks/data-analysis/playbook-data-analysis.md)（严禁心算 → 本地可复现 Python/DuckDB 脚本 → 交互可视化与归因）

---

## 三、 人类阅读与 AI 检索工作流

### 1. 人类工作流（MDFree · VitePress · GitHub）

- **本地双链阅读（MDFree / Obsidian）**：正文交叉引用统一采用 `[[slug|可读名称]]`，全库保证每个核心文档文件名全局唯一（`kebab-case`），实现零歧义双向链接。
- **GitHub 网页直览**：所有目录入口 `README.md` 均使用标准相对路径链接，无需插件即可在 GitHub 网页流畅跳转。
- **静态文档站（VitePress）**：内置自定义 Markdown 插件，构建时自动将 `[[WikiLinks]]` 编译为网页路由并排除 `04-ai-data/`：
  ```bash
  npm install
  npm run docs:dev
  ```

### 2. AI 外脑与自动化工具链（纯 Python 3 标准库，零外部依赖）

所有治理校验与 AI 数据层编译脚本均位于 `00-governance/scripts/`，仅依赖 Python 3 标准库：

```bash
# 1. 全库合规校验（Frontmatter Schema、受控词表、Slug 唯一性、死链检测、隐私/密钥扫描）
python3 00-governance/scripts/validate_kb.py

# 2. 编译 04-ai-data/（L0 manifest、L1 digests+行号切片、L2 chunks、知识图谱、BM25 索引、六大领域记忆包）
python3 00-governance/scripts/build_ai_layer.py

# 3. 确定性检查（用于 CI 验证 04-ai-data 是否与源文档同步）
python3 00-governance/scripts/build_ai_layer.py --check

# 4. 本地渐进式检索与图谱穿透 CLI
python3 00-governance/scripts/kb_query.py search "Claude Code 主力编码 Worktree"
python3 00-governance/scripts/kb_query.py digest antigravity-killer-workflows
python3 00-governance/scripts/kb_query.py graph playbook-software-engineering
python3 00-governance/scripts/kb_query.py pack scientific-research
python3 00-governance/scripts/kb_query.py stale --days 90
```

---

## 四、 开源许可（Dual License）

- **代码与脚本**（`00-governance/scripts/`、`.vitepress/`）：遵循 **MIT License**。
- **原创精炼文档与资产**（`02-curated-knowledge/`、`03-reusable-assets/`）：遵循 **CC-BY-4.0**。
- **原始资料指针**（`01-raw-sources/`）：仅保存官方来源链接、合规短摘要与元数据，版权归原出版方或作者所有。

详见 [LICENSE](./LICENSE) 与 [知识库宪章](./00-governance/constitution.md)。
