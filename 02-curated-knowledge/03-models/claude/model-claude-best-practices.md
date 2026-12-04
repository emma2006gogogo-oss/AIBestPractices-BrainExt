---
id: model-claude-best-practices
title: Claude 系列模型最佳实践卡
layer: curated-knowledge
doc_type: model-card
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - scientific-research
  - research-and-writing
  - data-analysis
tools:
  - claude-code
  - antigravity
models:
  - claude
tags:
  - claude
  - xml-tags
  - coding
  - prompting
summary: 总结 Claude 系列在主力编码、长程工具调用与高质感中文写作中的提示词结构、上下文控制与避坑心法。
derived_from:
  - raw-anthropic-claude-code-guide
---

# Claude 系列模型最佳实践卡

## 核心结论

- **工程编码首选底座**：Claude 对代码库结构、局部精准修改（最小 Diff）与复杂工具链遵从度极高，是 [[claude-code-overview-and-setup|Claude Code]] 担任日常主力编码引擎的核心原因。
- **XML 标签天然亲和**：用 `<context>`、`<constraints>`、`<output_format>` 分隔背景材料与执行指令，比单纯自然语言分段更稳定。
- **明确“不要过度设计”**：Claude 倾向主动补充防御性逻辑与扩展抽象，需在指令中明确“只实现当前需求，避免不必要抽象”。

## 调优技巧对照

| 维度 | 推荐做法 | 避坑说明 |
| :--- | :--- | :--- |
| 指令清晰度 | 直接给出失败测试、接口契约与禁止改动的文件范围 | 避免泛泛而谈“帮我优化一下这段代码” |
| 示例引导 | 给 1~2 个正例加反例（Few-shot）对齐输出风格 | 避免堆砌过多互相矛盾的历史对话 |
| 扩展思考 | 仅在跨模块架构设计或棘手竞态排查时启用深度思考 | 简单机械修改无需消耗高思考预算 |

## 反模式与避坑

- 不加约束地让 Claude 重构，容易引入过度封装的抽象层或顺带修改无关格式。
- 用绝对语气（“CRITICAL! NEVER!”）刷屏反而降低指令区分度，应讲清“为什么这条约束很重要”。
