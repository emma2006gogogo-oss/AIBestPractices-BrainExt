# AGENTS.md — AI 全局协作与渐进式检索协议

> 本仓库 **AIBestPractices-BrainExt** 是一个面向“人机共读”设计的外脑知识库。所有在本仓库内工作的 AI Agent（Antigravity、Codex、Claude Code 等）**必须**优先通过 `04-ai-data/` 进行渐进式披露检索，禁止上来就全量扫描 Markdown 目录。

## 1. 强制四级渐进式检索协议（Progressive Disclosure）

接到用户任务时，按以下顺序逐层下钻，目标是将上下文 Token 消耗降低 85%~95%：

1. **极速领域启动（已知工作域时首选）**：
   - 直接读取 `04-ai-data/memory/domain-packs/<domain>.pack.md`（约 500–800 Tokens），或运行：
     ```bash
     python3 00-governance/scripts/kb_query.py pack <domain>
     ```
   - 可选领域枚举：`software-engineering`、`paper-learning`、`scientific-research`、`product-design`、`research-and-writing`、`data-analysis`。
2. **L0 全局路由层**：
   - 查看 `04-ai-data/index/manifest.json` 锁定 2~3 个最相关的 `slug`，或直接用混合检索 CLI 召回 L2 切片：
     ```bash
     python3 00-governance/scripts/kb_query.py search "<关键词>" --top-k 5
     ```
   - 注意：`kb_query.py search` 默认自动排除 `status: deprecated` 文档，避免过期方法污染推理。
3. **L1 导航层与精确切片定位**：
   - 运行 `python3 00-governance/scripts/kb_query.py digest <slug>`（或读取 `04-ai-data/digests/digests.jsonl`），获取 `key_takeaways` 与带精确行号的 `section_map`。
4. **图谱数据穿透与 L3 按行回源**：
   - 需要溯源官方依据、查找实战战例或关联可执行资产时，先走知识图谱：
     ```bash
     python3 00-governance/scripts/kb_query.py graph <slug>
     ```
   - 仅当需要完整模板或核对原文档细节时，按 `section_map` 提供的 `start_line` / `end_line` 精准截取原文档局部行区间。

## 2. 仓库分层红线与维护规范

- **治理层（`00-governance/`）**：最高准则。新增或修订文档必须符合 `00-governance/constitution.md`、`00-governance/taxonomy.yaml` 与对应模板。
- **原始数据层（`01-raw-sources/`）**：**只读不可变（Immutable）**。严禁在官方指南指针或论文卡中混入个人心得、主观评价或二次改写。
- **人类精炼层（`02-curated-knowledge/`）**：所有经验遵循五态生命周期 `draft -> experimental -> proven -> stale -> deprecated`。
  - **废弃不删除原则**：旧经验过时后，严禁直接删档，必须移入 `02-curated-knowledge/99-deprecated/`，设置 `status: deprecated`，并填写 `superseded_by` 与 `deprecation_reason`。
  - **跨文档双链**：正文内部引用使用 `[[slug|可读名称]]`，并保证每个内容文件的文件名与 `id` 全局唯一（小写 `kebab-case`）。
  - **目录 `README.md`**：使用标准相对路径链接（`./path/to/doc.md`），确保 GitHub 网页直接可点。
- **可执行资产层（`03-reusable-assets/`）**：沉淀跨项目可复用的 `SKILL.md`、项目 `AGENTS.md` 模板、元提示词与核查清单。
- **AI 数据层（`04-ai-data/`）**：**严禁人工或 Agent 直接手改**其中的 JSON/JSONL/BM25/Pack 产物（仅 `04-ai-data/README-AI.md` 除外）。所有变动必须通过脚本编译生成。

## 3. 公开仓库安全与质量门禁

本仓库面向 **GitHub Public** 公开托管，写入或提交前必须满足：
1. **零敏感信息**：严禁出现真实 API Key、Token、内部项目代号、私有内网链接或本机绝对路径（请使用 `<workspace-root>` 或 `~/Projects/...` 占位）。
2. **零版权侵权**：`01-raw-sources/papers-and-reports/` 只存论文结构化元数据、官方 ArXiv/DOI 链接与合规短摘要，严禁上传受版权保护的全文 PDF。
3. **改完必校验、必编译**：每次新增、编辑或归档文档后，**必须**依次执行：
   ```bash
   python3 00-governance/scripts/validate_kb.py
   python3 00-governance/scripts/build_ai_layer.py
   ```
