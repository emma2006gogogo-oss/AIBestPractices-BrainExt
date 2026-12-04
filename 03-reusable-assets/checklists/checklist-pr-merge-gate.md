---
id: checklist-pr-merge-gate
title: 核查清单：代码合入（PR Merge）质量门禁
layer: reusable-assets
doc_type: checklist
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
tools:
  - claude-code
  - codex
  - antigravity
tags:
  - checklist
  - code-review
  - qa
summary: 主力编码完成后合并主干前的必查清单，防止测试断言弱化、幽灵依赖与 UI 未实测合入。
---

# 核查清单：代码合入（PR Merge）质量门禁

## 核心结论

- **测试绿灯不代表改动正确**：必须确认测试本身未被删改放宽，且经过异构审查与真实路径验证。

## 合入前必查项

- [ ] **最小 Diff 原则**：无无关文件的顺手改动、无遗留调试日志或死代码。
- [ ] **测试真实性**：新行为有对应单测/集成测试；未通过删减断言或跳过用例换取 CI 通过。
- [ ] **全量回归**：修改后在本地实际跑通构建、Lint、Typecheck 与测试套件（非改动前旧输出）。
- [ ] **异构对抗审计**：核心逻辑、并发或权限改动已交由 Codex 执行 [[prompt-cross-model-review|跨模型红队 Review]]。
- [ ] **UI 真实渲染验证**：涉及 Web/前端交互的改动已由 Antigravity `browser` subagent 实测通过。
- [ ] **安全与隐私**：无硬编码密钥、无 `.env` 泄漏、无本地机器绝对路径。
