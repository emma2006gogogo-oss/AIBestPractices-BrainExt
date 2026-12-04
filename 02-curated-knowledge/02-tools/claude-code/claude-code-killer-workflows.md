---
id: claude-code-killer-workflows
title: Claude Code 杀手级工作流：主力编码、Worktree 并行与 Hooks 守护
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - data-analysis
tools:
  - claude-code
models:
  - claude
tags:
  - claude-code
  - worktree
  - hooks
  - tdd
  - refactoring
summary: 沉淀 Claude Code 作为主力编码引擎的四大高频实战流：Plan-Edit-Verify、Git Worktree 并行、Hooks 确定性门禁与论文公式对齐源码验证。
derived_from:
  - raw-anthropic-claude-code-guide
validated_by:
  - case-cross-model-code-review
---

# Claude Code 杀手级工作流：主力编码、Worktree 并行与 Hooks 守护

## 核心结论

- **Plan → TDD/Edit → Verify 循环**：复杂改动先在 Plan Mode 锁定受影响文件与接口签名，先补失败用例或复现脚本，再写实现并跑通全量相关测试。
- **Git Worktree 多线并行**：同时推进“主需求开发 + 紧急 Bug 修复 + 异构实验分支”时，为每个任务开独立 `git worktree` 和独立 Claude Code 会话，彻底隔离文件状态。
- **上下文卫生（`/clear` 与 `/compact`）**：完成一个独立子任务后立刻 `/clear`，避免旧任务的报错栈污染下一任务的注意力。

## 四大核心实战流

1. **仓库级功能开发与重构**：
   - 先限定范围（给定关键文件路径与测试入口）→ 要求先给改动清单与风险点 → 分步落盘修改 → 自动执行 `pytest` / `tsc` / `cargo test` 直到全绿。
2. **Git Worktree 并行流**：
   ```bash
   git worktree add ../wt-feature-a -b feat/a
   git worktree add ../wt-hotfix-b -b fix/b
   ```
   分别在两个终端运行 Claude Code，主干随时保持干净可测；合并前可交由 [[codex-killer-workflows|Codex 异构审计]] 过一遍 Diff。
3. **Hooks 确定性工程守护**：
   - `PostToolUse`（匹配 Edit/Write）：自动运行轻量 formatter 或语法检查，问题立刻在当轮暴露。
   - `Stop` 或 `PreToolUse`（匹配 `git commit`）：强制触发验证脚本与密钥扫描。
4. **论文公式与源码逐行对齐（配合论文学习与科研）**：
   - 拉取论文官方开源仓库后，把核心公式（如 Attention scaling、损失函数梯度、VLA 动作归一化）与源码张量维度逐行映射核对，发现论文正文未披露的工程 Trick。

## 反模式与避坑

- 一个超长会话连续做 5 个不相关任务却从不 `/clear`（上下文腐化导致改 A 坏 B）。
- 完全跳过人工阅读 Diff，只看“测试通过”就合入代码（可能改弱了测试断言而非修复真正 Bug）。
