# 01-raw-sources — 原始数据层（Immutable Ground Truth）

本目录保存权威官方指南的溯源指针与前沿论文元数据卡，遵循 **动静分离与版权合规** 原则：

1. **只读不可变**：严禁在此层直接混写个人心得、经验评判或二次改写；人类主观提炼一律放入 `02-curated-knowledge/` 并通过 Frontmatter 的 `derived_from` 向上溯源。
2. **版权合规边界**：`papers-and-reports/` 仅记录公开 ArXiv / DOI 链接、结构化元信息与客观短摘录，绝不上传受版权保护的全文 PDF。

## 目录导览

### 官方指南指针（`official-guides/`）
- [Anthropic Claude Code & Agent 指南](./official-guides/anthropic/raw-anthropic-claude-code-guide.md)
- [OpenAI Codex & Reasoning 指南](./official-guides/openai/raw-openai-codex-and-reasoning-guide.md)
- [Google Antigravity / Gemini / NotebookLM 指南](./official-guides/google/raw-google-antigravity-and-gemini-guide.md)
- [Google Antigravity 官方权威文档库（`official-docs/`，12 篇）](./official-guides/antigravity/official-docs/README.md)
  - [平台形态选型与模型策略](./official-guides/antigravity/official-docs/raw-antigravity-platform-and-models.md) · [工程基石与验证护栏](./official-guides/antigravity/official-docs/raw-antigravity-learn-foundations.md) · [CLI 最佳实践与无头模式](./official-guides/antigravity/official-docs/raw-antigravity-cli-best-practices.md) · [App 核心工作流](./official-guides/antigravity/official-docs/raw-antigravity-app-core-workflows.md)
  - [斜杠命令与多智能体编排](./official-guides/antigravity/official-docs/raw-antigravity-orchestration-commands.md) · [定制发现、Rules 与 Skills](./official-guides/antigravity/official-docs/raw-antigravity-customization-rules-skills.md) · [Hooks、MCP 与 Plugins](./official-guides/antigravity/official-docs/raw-antigravity-hooks-mcp-plugins.md) · [权限治理与终端沙箱](./official-guides/antigravity/official-docs/raw-antigravity-permissions-and-sandbox.md)
  - [浏览器自动化与 IDE 生态](./official-guides/antigravity/official-docs/raw-antigravity-browser-and-ide.md) · [Remote Agents 与 SSH](./official-guides/antigravity/official-docs/raw-antigravity-remote-and-ssh.md) · [Python SDK 与本地模型](./official-guides/antigravity/official-docs/raw-antigravity-python-sdk.md) · [从 Claude Code/Codex/Cursor 迁移](./official-guides/antigravity/official-docs/raw-antigravity-migration-guides.md)
- [xAI Grok 官方指南](./official-guides/xai/raw-xai-grok-guide.md)

### 论文与技术报告卡（`papers-and-reports/`）
- [前沿大模型（LLM / Reasoning / Agents）](./papers-and-reports/frontier-llms/raw-frontier-llm-reading-list.md)
- [具身智能与世界模型（VLA / Sim2Real / World Models）](./papers-and-reports/embodied-and-world-models/raw-embodied-world-models-reading-list.md)
- [AI 芯片与系统架构（Roofline / IO-Aware / Inference）](./papers-and-reports/chip-and-ai-systems/raw-chip-ai-systems-reading-list.md)
