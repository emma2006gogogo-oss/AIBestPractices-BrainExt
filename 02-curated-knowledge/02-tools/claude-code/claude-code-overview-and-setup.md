---
id: claude-code-overview-and-setup
title: Claude Code（编码主力）：定位、CLAUDE.md 分层与核心配置
layer: curated-knowledge
doc_type: tool-guide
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
  - claude-code
  - primary-coder
  - claude-md
  - hooks
summary: 确立 Claude Code 为日常软件研发/工程编码主力引擎，详解分层 CLAUDE.md、权限配置、Hooks 与 MCP 工程基线。
derived_from:
  - raw-anthropic-claude-code-guide
---

# Claude Code（编码主力）：定位、CLAUDE.md 分层与核心配置

## 核心结论

- **日常主力编码引擎（Primary Workhorse）**：在个人工程栈中，Claude Code 负责核心功能编写、跨文件深度重构、终端闭环调试、算子/RTL/实验代码落地与数据脚本开发。
- **`CLAUDE.md` 必须短小高信噪比**：只写“每次对话都需要知道的”构建/测试命令、不可违反的代码红线和目录职责；长篇规范通过 `@引用` 或渐进式索引按需加载。
- **用 Hooks 替代口头叮嘱**：Lint、格式化、类型检查与禁改文件保护等确定性规则配置进 `.claude/settings.json` 的 Hooks，保证 100% 触发。

## 推荐配置基线

1. **三层指令职责**：
   - 全局用户级：个人通用偏好（如语言、提交前不自动 push、测试优先）。
   - 项目根目录 `CLAUDE.md`：可复用 `@AGENTS.md` 共享规范，补充构建命令、测试命令与目录入口（见 [[template-coding-agents-md|工程编码项目模板]]）。
   - 子目录 `CLAUDE.md`：仅在复杂模块（如 GPU Kernel 目录、前端目录）需要特殊命令时局部覆盖。
2. **权限白名单与安全边界**：
   - 预授权只读查询与常规单测命令（`pytest`、`ruff`、`git status`、`git diff`）。
   - 对破坏性操作（`rm -rf`、`git push --force`、数据库迁移）保持人工确认门禁。

## 反模式与避坑

- 把几千行架构文档全塞进根目录 `CLAUDE.md`，导致每轮对话开局就浪费大量输入上下文且稀释核心指令权重。
- 在没有建立可运行单测命令的情况下让 Claude Code 直接动手重构核心模块。
