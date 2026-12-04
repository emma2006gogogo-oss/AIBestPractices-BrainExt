---
id: raw-openai-codex-and-reasoning-guide
title: OpenAI 官方指南指针：Codex、AGENTS.md 与推理模型提示规范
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
  - codex
models:
  - gpt-and-codex
tags:
  - official-guide
  - openai
  - codex
  - reasoning-models
summary: 汇总 OpenAI 官方关于 Codex 沙箱执行、AGENTS.md 仓库指令标准及推理模型（o 系列 / GPT-5 系列）提示词原则的官方出处。
source_url: https://platform.openai.com/docs/guides/reasoning-best-practices
publisher: OpenAI
fetched_at: 2026-12-04
content_sha256: pointer-card
license_note: Official public documentation pointer; copyright belongs to OpenAI.
---

# OpenAI 官方指南指针：Codex、AGENTS.md 与推理模型提示规范

> 只读声明：本文件仅保存 OpenAI 官方公开文档指针与原则摘要，个人实战流请见 [[codex-overview-and-setup|Codex 概览与配置]] 与 [[model-gpt-codex-best-practices|GPT & Codex 模型卡]]。

## 核心结论

- **推理模型直给目标，不要“教你思考”**：OpenAI 官方明确建议对推理模型使用直接、简洁的目标描述，避免手工塞入“一步步思考（step-by-step CoT）”脚手架。
- **异步沙箱可验证任务**：Codex 最擅长具备明确测试命令、编译检查或验收标准的独立工程任务，在隔离环境中自主跑通测试循环。
- **标准化 `AGENTS.md`**：在仓库根目录或子目录放置 `AGENTS.md`，为 Codex 提供可复现的构建/测试命令与编码边界。

## 官方权威资源索引

| 主题 | 官方页面 | 核心官方要点 |
| :--- | :--- | :--- |
| OpenAI Codex 概览 | `https://openai.com/index/introducing-codex/` | 隔离云沙箱与本地 Codex CLI 并行执行编码、修 Bug 与 PR 审计 |
| OpenAI Codex CLI 文档 | `https://developers.openai.com/codex/cli` | 审批策略、沙箱权限、`AGENTS.md` 分层加载与非交互模式 |
| Reasoning Best Practices | `https://platform.openai.com/docs/guides/reasoning-best-practices` | 简洁高信噪比提示、避免冗长 CoT 引导、使用定界符区分参考上下文 |
| AGENTS.md 开放标准 | `https://agents.md/` | 面向各类编码 Agent 的跨工具仓库指令文件约定 |
