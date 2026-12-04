---
id: template-coding-agents-md
title: 项目配置模板：软件研发 / 工程编码（AGENTS.md & CLAUDE.md）
layer: reusable-assets
doc_type: project-config
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
tools:
  - claude-code
  - antigravity
  - codex
tags:
  - template
  - agents-md
  - claude-md
summary: 面向工程编码仓库的精简高信噪比 AGENTS.md / CLAUDE.md 起始模板，确立 Claude Code 主力编码、Antigravity 规划/UI、Codex 审计分工。
derived_from:
  - raw-anthropic-claude-code-guide
  - raw-openai-codex-and-reasoning-guide
---

# 项目配置模板：软件研发 / 工程编码

## 核心结论

- 保持项目根 `AGENTS.md` 在 **80 行以内**，只放构建/测试命令、目录职责与不可妥协红线。

## 可复用 `AGENTS.md` 模板

```markdown
# AGENTS.md

## 1. Project Overview & Tech Stack
- Purpose: <1-sentence project description>
- Stack: <e.g., Python 3.11 + FastAPI / TypeScript + Next.js>

## 2. Canonical Commands (Run Before Finishing)
- Install: `<cmd>`
- Lint / Typecheck: `<cmd>`
- Unit / Integration Tests: `<cmd>`
- Build: `<cmd>`

## 3. Tool Roles in This Repo
- **Primary Coder (Claude Code)**: Feature implementation, refactoring, terminal debugging, Git Worktree parallel branches.
- **Planner & UI Verifier (Antigravity)**: `/grill-me` spec alignment, architecture Plan, Browser Subagent real UI checks.
- **Async Verifier & Reviewer (Codex)**: Isolated test-fix loops and adversarial cross-model Diff review.

## 4. Non-Negotiable Engineering Rules
- Never weaken or delete failing test assertions to make CI pass; fix the root cause.
- Keep diffs minimal and scoped to the requested task; avoid unrequested drive-by refactors.
- Never commit secrets, `.env` files, or local absolute user paths.
```
