---
id: raw-anthropic-claude-code-guide
title: Anthropic 官方指南指针：Claude Code、Agent 构建与提示词工程
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - scientific-research
  - data-analysis
tools:
  - claude-code
models:
  - claude
tags:
  - official-guide
  - anthropic
  - claude-code
summary: 汇总 Anthropic 官方关于 Claude Code 最佳实践、CLAUDE.md 记忆分层、Hooks/Subagents 与 Building Effective Agents 的核心官方原则与出处链接。
source_url: https://docs.anthropic.com/en/docs/claude-code/overview
publisher: Anthropic
fetched_at: 2026-12-04
content_sha256: pointer-card
license_note: Official public documentation pointer; copyright belongs to Anthropic.
---

# Anthropic 官方指南指针：Claude Code、Agent 构建与提示词工程

> 只读声明：本文件仅记录 Anthropic 官方公开文档索引与客观原则摘录，个人实战心得请查阅 [[claude-code-overview-and-setup|Claude Code 概览与配置]]。

## 核心结论

- **探索-规划-编码-提交（Explore-Plan-Code-Commit）**：官方推荐先读文件与检索上下文，再制定计划并落盘修改，最后通过测试与提交验证闭环。
- **精简高信噪比 `CLAUDE.md`**：官方强调 `CLAUDE.md` 应保持短小精悍，仅存放跨会话高频命令、代码规范与架构边界，避免堆砌大段文档。
- **确定性行为交给 Hooks**：对于格式化、静态检查与测试门禁等必须 100% 执行的动作，应通过 Hooks 而非纯文本提示词约束。
- **先简单后复杂（Building Effective Agents）**：优先使用直接调用与清晰工具接口，仅在任务确实需要动态分支或长程探索时引入多 Agent 编排。

## 官方权威资源索引

| 主题 | 官方页面 | 核心官方要点 |
| :--- | :--- | :--- |
| Claude Code 总览与 CLI | `https://docs.anthropic.com/en/docs/claude-code/overview` | 终端原生编码代理、权限审批模式、MCP 与斜杠命令 |
| Claude Code 最佳实践 | `https://www.anthropic.com/engineering/claude-code-best-practices` | `/clear` 与 `/compact` 上下文卫生、测试驱动迭代、Git Worktree 并行 |
| Building Effective Agents | `https://www.anthropic.com/engineering/building-effective-agents` | Augmented LLM、Routing、Parallelization、Evaluator-Optimizer 模式 |
| Claude Prompt Engineering | `https://docs.anthropic.com/en/docs/build-with-claude/prompt-engineering/overview` | XML 标签分隔结构、清晰指令、Prefill 与工具参数 Schema 设计 |
