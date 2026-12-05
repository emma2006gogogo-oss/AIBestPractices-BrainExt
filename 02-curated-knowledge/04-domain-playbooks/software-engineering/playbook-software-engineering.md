---
id: playbook-software-engineering
title: 工作域 Playbook：软件研发与工程编码
layer: curated-knowledge
doc_type: domain-playbook
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
tools:
  - claude-code
  - antigravity
  - codex
models:
  - claude
  - gpt-and-codex
  - gemini
tags:
  - playbook
  - software-engineering
  - claude-code
  - cross-review
summary: 定义以 Claude Code 为日常主力编码引擎、Google Antigravity 负责架构规划与 UI 验证、Codex 负责异步单测与跨模型审计的工程闭环。
derived_from:
  - raw-anthropic-claude-code-guide
  - raw-openai-codex-and-reasoning-guide
  - raw-google-antigravity-and-gemini-guide
validated_by:
  - case-cross-model-code-review
implements:
  - template-coding-agents-md
  - prompt-cross-model-review
  - checklist-pr-merge-gate
---

# 工作域 Playbook：软件研发与工程编码

## 核心结论

- **主力编码确立**：**Claude Code** 是日常核心代码实现、复杂仓库级重构、终端深潜调试、Hooks 自动化守护与 Git Worktree 多线并行的**主力引擎（Primary Workhorse）**。
- **规划与 UI 闭环**：**Google Antigravity** 承担 `/grill-me` 需求澄清、Plan/Execute 架构设计、Browser Subagent 真实网页/前端交互验证与 `/swarm` 复杂协同。
- **异步验证与异构审计**：**Codex** 负责隔离沙箱内跑通长耗单测回归，并对 Claude Code 产出的核心 Diff 进行跨模型对抗式 Code Review。

## 端到端阶段分工

| 阶段 | 主导工具 / 模型 | 核心动作 | 验收与交接物 |
| :--- | :--- | :--- | :--- |
| **1. 需求澄清与架构规划** | Antigravity (`/grill-me` + Plan) | 拷问隐含边界条件、接口契约与回滚方案；大型功能可开 `/swarm` 并行探索 | 书面化架构 Plan 与受影响文件清单 |
| **2. 主力编码与重构** | **Claude Code** (`claude`) | Plan-Edit-Verify 迭代、Git Worktree 并行、Hooks 自动跑 Lint/Format/Typecheck | 干净最小 Diff + 本地单测全绿 |
| **3. 异步测试与对抗审计** | Codex (`gpt-and-codex`) | 沙箱补齐边界单测，加载 [[prompt-cross-model-review|跨模型审计提示词]] 抓并发/空值漏洞 | Bug/风险清单与回归测试通过 |
| **4. UI 与端到端验收** | Antigravity (`browser` subagent) | 对前端/Web 服务做真实浏览器点击、控制台报错与视觉截图验证 | 真实渲染截图与无报错日志 |
| **5. 合入前门禁** | 人工 + Hooks | 逐项核对 [[checklist-pr-merge-gate|PR 合入门禁清单]]，确认无测试断言被弱化 | 可合入 Commit / PR |

## 工程上下文工程铁律

1. 新建工程仓库直接套用 [[template-coding-agents-md|工程编码 AGENTS.md 模板]]，确保构建/测试命令一行可跑。
2. 完成每个独立子功能后，在 Claude Code 中及时 `/clear`，严禁多任务堆叠引发上下文腐化（详见 [[claude-code-pitfalls|Claude Code 避坑]]）。
3. 中大规模或多 AI 共存仓库接入 Antigravity 时，遵循 [[antigravity-large-codebase-context-guide|Antigravity 中大项目上下文治理指南]]，保持对 `CLAUDE.md` 等外部 AI 文件只读隔离，并通过增量游标定期防漂移更新。

## 反模式与避坑

- 用单一模型“自写自审”，导致隐藏的边界假设共振漏网（见 [[case-cross-model-code-review|跨模型代码审计战例]]）。
- 跳过 `browser` subagent，仅凭静态编译通过或 `curl` 返回 200 就宣布前端功能完成。
