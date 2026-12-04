# 00-governance — 知识库治理层

本目录是 **AIBestPractices-BrainExt** 的最高治理中心，约束全库的目录边界、命名规范、生命周期状态机、开源版权合规、隐私安全门禁与 AI 数据层编译协议。

## 目录索引

- [知识库宪章 (constitution.md)](./constitution.md) — 五层边界、双链规范、生命周期与公开仓库红线
- [知识库完整规划与演进蓝图 (kb-architecture-plan.md)](./kb-architecture-plan.md) — 从 v1.0 到 v2.1 定稿的完整架构规划、协同矩阵与落地路线图
- [受控词表 (taxonomy.yaml)](./taxonomy.yaml) — 层级、文档类型、五态生命周期、工具、模型家族、六大工作域与图谱边枚举
- **结构规范（`schemas/`）**：
  - [Frontmatter Schema](./schemas/frontmatter.schema.json)
  - [AI 数据层 Schema](./schemas/ai-data.schema.json)
- **标准模板（`templates/`）**：
  - [原始资料指针模板](./templates/raw-source-template.md)
  - [工具最佳实践模板](./templates/tool-guide-template.md)
  - [前沿模型卡模板](./templates/model-card-template.md)
  - [工作域 Playbook 模板](./templates/domain-playbook-template.md)
  - [实战战例复盘模板](./templates/case-study-template.md)
  - [废弃声明模板](./templates/deprecation-notice-template.md)
- **治理流程（`sops/`）**：
  - [入库与精炼 SOP](./sops/sop-intake-and-curation.md)
  - [过期巡检与废弃归档 SOP](./sops/sop-deprecation-and-review.md)
  - [GitHub 公开发布安全审查 SOP](./sops/sop-public-release-checklist.md)
- **纯 Python 3 工具链（`scripts/`）**：
  - `kb_common.py` — Frontmatter 解析、受控词表读取、双链与行号切片公共库
  - `validate_kb.py` — 全库元数据、死链与隐私红线校验器
  - `build_ai_layer.py` — `04-ai-data/` 增量编译器与 `--check` 确定性验证器
  - `kb_query.py` — 本地渐进式检索、图谱穿透与领域记忆包查询 CLI
