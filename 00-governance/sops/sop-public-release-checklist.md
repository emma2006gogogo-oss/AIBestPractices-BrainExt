---
id: sop-public-release-checklist
title: SOP：GitHub Public 公开发布安全与合规审查
layer: governance
doc_type: sop
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - research-and-writing
tools:
  - antigravity
  - claude-code
  - codex
models:
  - claude
  - gpt-and-codex
tags:
  - sop
  - security
  - open-source
summary: 定义向 GitHub Public 仓库推送更新前的版权、脱敏、死链与 AI 数据层一致性审查流程。
implements:
  - checklist-public-publish-gate
---

# SOP：GitHub Public 公开发布安全与合规审查

## 核心结论

- **双门禁缺一不可**：推送前本地必须通过 `validate_kb.py`（合规与隐私扫描）与 `build_ai_layer.py --check`（索引同步检查），且与 GitHub Actions CI 完全一致。
- **防泄漏优先于速度**：一旦发现真实密钥、个人目录绝对路径或内部未公开项目代号，严禁直接提交到公开历史。

## 发布前检查步骤

1. **运行全库校验**：`python3 00-governance/scripts/validate_kb.py`，确认 0 错误、0 隐私告警、0 死链。
2. **确认 AI 数据层同步**：`python3 00-governance/scripts/build_ai_layer.py --check` 退出码为 `0`。
3. **核对版权边界**：确认 `01-raw-sources/` 下新增论文卡仅含公开链接与客观摘要，未夹带受版权保护的全文 PDF。
4. **对照清单逐项打勾**：参照 [[checklist-public-publish-gate|公开发布门禁清单]] 检查 Diff。

## 反模式与避坑

- 跳过本地校验直接 `git push`，导致 CI 失败或把本地机器用户名路径暴露到公开提交记录中。
