---
id: constitution
title: AIBestPractices-BrainExt 知识库宪章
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
  - lifecycle
  - progressive-disclosure
summary: 定义 AIBestPractices-BrainExt 的五层正交架构、动静分离契约、五态演进机制、跨平台双链规范、渐进式披露协议与公开仓库红线。
---

# AIBestPractices-BrainExt 知识库宪章

## 核心结论

- **三层解耦 + 五层落地**：工具（Harness）、模型（LLM）与工作域场景（Playbook）严格解耦；全库划分为治理层（00）、原始数据层（01）、人类精炼层（02）、可执行资产层（03）与 AI 数据层（04）。
- **动静严格分离**：`01-raw-sources/` 只读不可变，禁止混写个人心得；`02-curated-knowledge/` 持续迭代且遵循“废弃不删除”原则，移入 `99-deprecated/` 并保留替代链。
- **人机双轨兼容**：正文使用 `[[slug|可读名称]]` 兼容 MDFree 与 VitePress；目录入口 `README.md` 使用相对链接兼容 GitHub；全库文件采用全局唯一小写 `kebab-case` 命名。
- **AI 渐进式披露**：AI 严禁手改 `04-ai-data/`，检索时严格按“领域记忆包 / L0 清单 → L1 行号摘要 → L2 切片与图谱 → L3 按行回源”下钻，节省 85%~95% 上下文 Token。
- **公开仓库零泄漏**：全库面向 GitHub Public 托管，任何提交不得包含真实密钥、本机绝对路径、未脱敏内部信息或受版权保护的全文 PDF。

## 1. 五层架构边界

| 层级 | 目录 | 读写权限 | 核心职责 |
| :--- | :--- | :--- | :--- |
| **Layer 0: 治理层** | `00-governance/` | 人类审慎修改 | 宪章、受控词表、JSON Schema、模板、SOP 与自动化脚本 |
| **Layer 1: 原始数据层** | `01-raw-sources/` | 只读锚点（仅更新官方快照） | 官方指南指针与论文元数据卡，附带出处 URL 与许可说明 |
| **Layer 2: 人类精炼层** | `02-curated-knowledge/` | 人类与 AI 协同持续演进 | 路由矩阵、工具指南、模型卡、六大工作域 SOP、战例与废弃归档 |
| **Layer 3: 可执行资产层** | `03-reusable-assets/` | 随工程/科研项目复用 | `SKILL.md` 技能包、项目 `AGENTS.md` 模板、元提示词与检查清单 |
| **Layer 4: AI 数据层** | `04-ai-data/` | **仅供脚本编译，禁止手改** | L0-L2 渐进式索引、有向知识图谱、BM25/哈希索引与领域记忆包 |

## 2. 唯一 Slug 与跨平台链接规范

1. **全局唯一文件名**：除 `README.md`、`LICENSE`、`AGENTS.md`、`CLAUDE.md`、`SKILL.md`、`README-AI.md` 外，全库所有 Markdown 文档必须使用小写 `kebab-case` 命名，且文件名（不含 `.md`）必须与 Frontmatter 中的 `id` 完全一致，并在全库范围内保持全局唯一。
2. **`SKILL.md` 逻辑 Slug**：位于 `03-reusable-assets/skills/<skill-name>/SKILL.md` 的技能文件，其逻辑 `id` 与全局引用 Slug 统一为 `skill-<skill-name>`（例如 `skill-kb-steward`）。
3. **双轨链接规则**：
   - 各目录 `README.md` 面向 GitHub 网页直览，统一使用标准相对 Markdown 链接（如 `./antigravity-killer-workflows.md`）。
   - 内容文档正文内部引用统一使用 `[[slug|可读名称]]` 语法，同时满足 MDFree 双链跳转、VitePress 构建期转换插件与知识图谱自动抽取。

## 3. 五态生命周期与“废弃不删除”

每篇人类精炼层文档必须在 Frontmatter 中维护 `status` 与 `last_verified`：

- `draft`：位于 `00-inbox/` 的随手记或未经验证的想法。
- `experimental`：初步跑通 1~2 次，尚待更多场景验证。
- `proven`：经过多轮实战检验的成熟基线（默认被 AI 检索优先召回）。
- `stale`：距离 `last_verified` 超过 90 天，或底层工具/模型发生代际跃迁，需复核。
- `deprecated`：已被证明失效或在新一代模型上产生负优化。文档迁入 `02-curated-knowledge/99-deprecated/`，设置 `status: deprecated`，必须填写 `superseded_by` 与 `deprecation_reason`，严禁直接物理删除，以防团队重踩历史旧坑。

## 4. 公开仓库版权与隐私红线

1. **版权合规**：`01-raw-sources/papers-and-reports/` 只保留 ArXiv/DOI 链接、结构化摘要、核心指标与方法对比卡，严禁直接提交出版社或第三方受版权保护的全文 PDF。官方文档镜像指针需标明 `source_url`、`publisher`、`fetched_at` 与 `license_note`。
2. **隐私与脱敏**：任何提交前必须通过 `python3 00-governance/scripts/validate_kb.py` 扫描，严禁出现真实 API Key（`sk-...`、`ghp_...`、`AIza...`、`AKIA...`）、本机绝对路径或涉密项目代号。
