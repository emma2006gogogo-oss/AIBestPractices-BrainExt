---
id: case-cross-model-code-review
title: 战例复盘：Claude Code 主力实现 + Codex 跨模型对抗审计
layer: curated-knowledge
doc_type: case-study
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
tools:
  - claude-code
  - codex
  - antigravity
models:
  - claude
  - gpt-and-codex
tags:
  - case-study
  - cross-review
  - concurrency
summary: 复盘在增量缓存与并发索引任务中，如何用 Claude Code 主力编码后再交由 Codex 带着红队提示词抓出隐蔽并发与幂等性漏洞。
---

# 战例复盘：Claude Code 主力实现 + Codex 跨模型对抗审计

## 核心结论

- **异构视角打破同源盲区**：Claude Code 在快速搭建结构清晰、测试绿灯的增量编译管道时表现极佳，但在自身“假设已成立”的边界条件上容易忽略极端并发/空输入路径。
- **跨模型红队审计立功**：将核心 Diff 交给 Codex 搭配 [[prompt-cross-model-review|跨模型审计提示词]] 进行只读审计，在合入前直接拦截了 2 类潜伏边界缺陷。

## 过程复盘

1. **规划与主力编码**：
   - 先在 Antigravity 确定增量哈希与原子写入契约；
   - 由 [[claude-code-killer-workflows|Claude Code]] 在独立 Git Worktree 中完成核心模块、并发工作池与 18 个单元测试，本地全部通过。
2. **Codex 异构对抗审计**：
   - 执行 `git diff main...HEAD` 输出补丁，交由 [[codex-killer-workflows|Codex]] 以“挑剔审稿人”身份只找 Bug，禁止风格建议。
   - Codex 指出两处隐患：
     1. 临时文件与目标文件跨文件系统或重复命名冲突时，非原子覆盖可能留下半截 JSONL；
     2. 哈希表在部分失败重试时，未区分“内容未变”与“下游产物缺失”，导致跳过重建。
3. **闭环修复与门禁固化**：
   - 回到 Claude Code 先补两条精确复现上述场景的失败单测，再修复原子落盘与校验逻辑，并沉淀入 [[checklist-pr-merge-gate|PR 合入门禁清单]]。

## 反模式与避坑

- 以为“自己写的代码跑通了 18 个单测”就等于没有逻辑死角（单测往往复刻了编码者同一套心智假设）。
