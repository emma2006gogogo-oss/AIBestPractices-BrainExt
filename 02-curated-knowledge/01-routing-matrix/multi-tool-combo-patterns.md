---
id: multi-tool-combo-patterns
title: 高杠杆多工具协同组合拳（Multi-Tool Combo Patterns）
layer: curated-knowledge
doc_type: routing-matrix
status: proven
confidence: high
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
tags:
  - multi-tool
  - workflow
  - cross-review
summary: 总结四套经实战验证的跨工具协作模式，用工具间的结构互补消除单模型幻觉与盲区。
validated_by:
  - case-cross-model-code-review
  - case-multi-paper-world-model-synthesis
---

# 高杠杆多工具协同组合拳（Multi-Tool Combo Patterns）

## 核心结论

- **异构互补原则**：让不同架构与不同 Harness 能力的工具分别担任“情报官 / 架构师 / 施工主力 / 审计官”，避免单一模型同源盲区。

## 四大经典组合拳

1. **编码铁三角（Antigravity + Claude Code + Codex）**
   - Antigravity `/grill-me` 澄清边界并出 Plan → **Claude Code** 主力实现代码、跑 Hooks 与本地重构 → **Codex** 对 Diff 做异步单测回归与跨模型对抗审计 → Antigravity Browser Subagent 做端到端 UI 实测。详见 [[case-cross-model-code-review|跨模型代码审计战例]]。
2. **四阶论文伴学闭环（Grok → NotebookLM → Antigravity → Claude Code）**
   - Grok 抓取作者解读与社区踩坑 → **NotebookLM** 建立零幻觉专题库并用播客/思维导图内化 → **Antigravity Scientific Literature + Gemini 长上下文** 多篇全文同屏对比 → **Claude Code** 对照开源代码核验数学公式。详见 [[case-multi-paper-world-model-synthesis|世界模型精读战例]]。
3. **科研假设-消融闭环（Antigravity Science + 推理模型 + Claude Code / Codex）**
   - Antigravity 检索引文、用 `/boost` 与 `/goal` 演化研究假设并挂载多模态 Spec → 高阶推理模型演算理论界与 PPA Trade-off → Claude Code 编写实验/算子代码 → Codex 批量跑消融并回收日志。
4. **反回音室双审流（Claude/Gemini 起草 → Codex 挑刺 → 人工定稿）**
   - 对重要架构决策、技术长文或实验结论，强制用异构模型以“红队审稿人”身份只找逻辑漏洞与反例。

## 反模式与避坑

- 在多个工具之间人工来回复制大段无结构聊天记录（应通过共享 Git 仓库文件、Artifact 或 `04-ai-data` 传递结构化中间产物）。
