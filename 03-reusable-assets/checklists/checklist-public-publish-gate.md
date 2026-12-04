---
id: checklist-public-publish-gate
title: 核查清单：GitHub Public 公开发布安全与版权门禁
layer: reusable-assets
doc_type: checklist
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
tags:
  - checklist
  - security
  - public-release
summary: 面向 GitHub Public 仓库推送与公开发文前的脱敏、版权、链接及索引同步最终核查清单。
---

# 核查清单：GitHub Public 公开发布安全与版权门禁

## 核心结论

- **公开提交不可撤回**：推送前必须确保脱敏、版权合规与 AI 索引同步全部过关。

## 发布前必查项

- [ ] **全库校验通过**：已执行 `python3 00-governance/scripts/validate_kb.py` 且退出码为 `0`。
- [ ] **AI 数据层零漂移**：已执行 `python3 00-governance/scripts/build_ai_layer.py --check` 且退出码为 `0`。
- [ ] **零隐私与商业秘密**：已确认无真实 API Key、Token、内部代号、私有域名与本机绝对路径。
- [ ] **版权边界清晰**：`01-raw-sources/` 不含受版权保护的全文 PDF；外文引用均已附带官方链接与许可说明。
- [ ] **跨平台可读性**：新增目录 `README.md` 使用相对链接（GitHub 可点），正文交叉引用使用已校验存在的 `[[WikiLinks]]`。
