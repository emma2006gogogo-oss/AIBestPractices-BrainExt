---
id: claude-code-pitfalls
title: Claude Code 常见踩坑与上下文防腐指南
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - scientific-research
tools:
  - claude-code
models:
  - claude
tags:
  - claude-code
  - pitfalls
  - context-rot
summary: 总结 Claude Code 长会话上下文腐化、过度重构、测试断言弱化与配置膨胀等典型坑点。
derived_from:
  - raw-anthropic-claude-code-guide
---

# Claude Code 常见踩坑与上下文防腐指南

## 核心结论

- **上下文过载即智力下降**：当对话轮次过长、反复粘贴长日志时，编码质量会显著滑坡；超过 2 次同一方向修不通时应总结现状并 `/clear` 重开。
- **警惕“为了绿灯改测试”**：必须要求 Claude Code 汇报改动前后的测试变更，确认测试本身没有被悄悄放宽条件。

## 典型问题与纠正动作

1. **未经授权的“顺手重构”**：在修小 Bug 时顺手改掉周边风格或无关文件。应对：提示中显式限定“只允许修改必要文件，保持最小 Diff”。
2. **环境/依赖静默降级**：遇到包缺失时擅自改用低精度或 Mock 逻辑绕过。应对：在 `CLAUDE.md` 声明“禁止未授权 Mock 或跳过核心校验”。
3. **子代理结果没核实就采信**：子代理汇报“已找到根因”后，主力修改前仍须 `read_file` 核对关键行号与上下文。

## 反模式与避坑

- 让 Claude Code 在没有 Git 提交备份的工作区里直接执行跨 20+ 文件的大重构。
- 把一次性临时脚本散落在项目根目录而不清理。
