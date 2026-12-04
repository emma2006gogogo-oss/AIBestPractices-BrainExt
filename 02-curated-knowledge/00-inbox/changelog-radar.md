---
id: changelog-radar
title: 工具与前沿模型特性雷达（Changelog Radar）
layer: curated-knowledge
doc_type: inbox
status: experimental
confidence: medium
last_verified: 2026-12-04
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - research-and-writing
tools:
  - antigravity
  - claude-code
  - codex
  - grok
  - notebooklm
models:
  - claude
  - gpt-and-codex
  - gemini
  - grok
  - open-weights
tags:
  - radar
  - changelog
  - evolution
summary: 追踪工具与模型重大版本更新中“哪些新特性改变了旧最佳实践”，触发相关文档复核或废弃迁移。
---

# 工具与前沿模型特性雷达（Changelog Radar）

## 核心结论

- **雷达只记“行为拐点”**：不抄完整 Release Notes，只记录“改变了我们旧工作习惯”的特性变化及受影响的文档链接。

## 重点演进追踪表

| 日期 | 对象 | 改变旧习惯的新特性 | 影响的知识库文档 |
| :--- | :--- | :--- | :--- |
| 2026-12-04 | Google Antigravity | Scientific Literature 插件生态（文献检索/拆解/数据提取/引文核查）+ `/boost` · `/goal` · `/swarm` | [[antigravity-killer-workflows|Antigravity 杀手工作流]] · [[playbook-scientific-research|科学研究 Playbook]] |
| 2026-12-04 | Claude Code | Hooks 确定性门禁 + Git Worktree 原生并行 + 分层 `CLAUDE.md` | [[claude-code-killer-workflows|Claude Code 杀手工作流]] · [[playbook-software-engineering|软件研发 Playbook]] |
| 2026-12-04 | NotebookLM | 严格信源锚定问答 + Mind Map + Audio Overview 深度播客 | [[notebooklm-overview-and-workflows|NotebookLM 伴学指南]] · [[playbook-paper-learning|科技论文学习 Playbook]] |
| 2026-12-04 | 推理模型家族 | 原生内置隐式推理，手工写“Step-by-step CoT”反而引发冗余或性能回退 | [[deprecated-manual-cot-for-reasoning-models|已废弃：手动 CoT]] · [[model-gpt-codex-best-practices|GPT & Codex 模型卡]] |

## 反模式与避坑

- 盲目追新而忽略旧文档标记，导致知识库里同时存在相互冲突的新旧两套 Prompt 指南。
