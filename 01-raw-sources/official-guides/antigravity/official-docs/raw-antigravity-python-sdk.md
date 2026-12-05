---
id: raw-antigravity-python-sdk
title: Antigravity 官方指南：Python SDK 编程式 Agent、策略、工具与本地模型
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - scientific-research
  - data-analysis
tools:
  - antigravity
models:
  - gemini
  - open-weights
tags:
  - official-docs
  - antigravity
  - sdk
  - python
  - policies
  - subagents
  - local-models
summary: 依据 Google Antigravity Python SDK 官方文档整理安装与 Gemini Enterprise 接入、Personas、内置/自定义工具与 MCP、声明式安全策略、Subagents、流式/Pydantic 结构化输出、生命周期钩子及 LiteRT/OpenAI 本地模型运行指南。
source_url: https://antigravity.google/docs/sdk/overview.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: 6fb4afa9b3fb938f7fa38ecdb0a436a41dcf48e177c6601c98bf462eb3479b38
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：Python SDK 编程式 Agent、策略、工具与本地模型

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity SDK 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-chip-ai-research-guide|Antigravity 芯片与 AI 算法科研最佳实践]]。

## 核心结论

- **Python 3.10+ 异步有状态 Agent Harness**：通过 `pip install google-antigravity` 安装，使用 `async with Agent(config) as agent:` 管理底层二进制发现、工具执行、上下文压缩与会话状态；支持 `GEMINI_API_KEY` 与 Gemini Enterprise（`vertex=True` 或 `GOOGLE_GENAI_USE_VERTEXAI=True`）。
- **声明式安全策略与工具权限边界**：`CapabilitiesConfig(enabled_tools=...)` 结合 `BuiltinTools` 辅助组（`default()` / `read_only()` / `nondestructive()` / `minimal()` / `file_tools()`）裁剪能力；`google.antigravity.hooks.policy` 提供 `allow`、`deny`、`ask_user` 与 `policy.safe_defaults(...)`（放行只读、写操作询问人工）。
- **原生支撑多智能体、流式推理与 Pydantic 结构化输出**：支持 `enable_subagents=True` 动态自克隆及 `SubagentConfig` 静态自定义（含 `skills_config` 三态控制）；支持实时流式读取 `response.thoughts` 与文本 Token、多模态附件（`from_file()` / `Image.from_file()`）及 `response_schema` 强类型输出。
- **支持完全离线本地模型**：`LiteRTAgentConfig` 托管本地 `.litertlm` 模型（如 Gemma 4 26B A4B，支持金属/CUDA GPU、NPU、本地视觉与 Prefix KV 缓存）；`LocalOpenAIAgentConfig` 对接 Ollama / LM Studio / vLLM 等本地 OpenAI 兼容端点。

## 1. 快速上手与认证配置

- **个人 API Key**：设置 `GEMINI_API_KEY`，用 `LocalAgentConfig()` 初始化并调用 `await agent.chat(prompt)`。
- **Gemini Enterprise / Vertex AI**：在 `LocalAgentConfig(vertex=True, project="...", location="us-central1")` 传入或设置 `GOOGLE_GENAI_USE_VERTEXAI=True`、`GOOGLE_CLOUD_PROJECT`、`GOOGLE_CLOUD_LOCATION` 并运行 `gcloud auth application-default login`，请求路由至 `aiplatform.googleapis.com`。
- **Personas（系统指令）**：
  - `types.TemplatedSystemInstructions(identity=..., sections=[SystemInstructionSection(...)])`（推荐）：保留默认 SDK 框架与环境上下文，仅替换身份与追加结构化段落。
  - `types.CustomSystemInstructions(text=...)`：完全绕过默认脚手架，传入原始系统提示。

## 2. 工具、Skills、MCP 与声明式安全策略

1. **内置工具与组别（`BuiltinTools`）**：
   - 包含 `VIEW_FILE`、`CREATE_FILE`、`EDIT_FILE`、`RUN_COMMAND`、`INVOKE_SUBAGENT`、`RUN_WORKFLOW`、`SCHEDULE`、`GENERATE_IMAGE`、`SEARCH_WEB`（默认开启）、`READ_URL_CONTENT`（默认开启）、`FINISH` 等。
   - **`ASK_QUESTION` 默认不在 `BuiltinTools.default()` 中**，以防无头/自动化脚本意外阻塞；需要人机交互追问时需显式加入 `enabled_tools` 并设置 `agent_behavior=AgentBehavior.INTERACTIVE` 与 `interactive.AskQuestionHook()`。
2. **自定义 Python 函数与 Skills**：
   - `LocalAgentConfig(tools=[my_func])` 直接注册带类型注解与 docstring 的 Python 函数。
   - `skills_paths=["/path/to/skills/code-review"]` 传入单个技能目录或包含多个技能的父目录。
3. **MCP 集成**：`LocalAgentConfig(mcp_servers=[McpStdioServer(...) | McpStreamableHttpServer(...)])`（同时自动发现工作区 `.agents/mcp_config.json`）。
4. **声明式策略引擎（`google.antigravity.hooks.policy`）**：
   - 默认允许自定义 Python 函数与只读工具，`run_command` 等高危操作需显式策略。
   - 支持规则组合（如 `[deny("*"), allow("view_file"), ask_user("run_command", handler=my_handler)]`）或使用 `run_interactive_loop(LocalAgentConfig(policies=policy.safe_defaults(handler=interactive.ask_user_handler)))` 快速搭建终端审批交互循环。

## 3. 多智能体委托、流式与结构化输出

1. **Subagents 两种模式**：
   - **动态自克隆**：`CapabilitiesConfig(enable_subagents=True)`。
   - **静态自定义（`types.SubagentConfig`）**：可配专用 `tools`（未加入父级则仅限子 Agent 私有）、`system_instructions` 与 `skills_config` 三种技能继承模式：`SubagentInheritSkillsConfig`（按 `skill_names` 过滤 + `extra_skills_paths`）、`SubagentOverrideSkillsConfig`（`skills_paths` / 内存 `InlineSkill` 完全替换）或 `SubagentNoneSkillsConfig`（禁用全部技能）。
2. **流式、多模态与 Pydantic**：
   - 分别异步迭代 `response.thoughts` 与 `response` 获取思考链和正文 Token。
   - 将文本、`from_file("spec.pdf")`、`Image.from_file("chart.png")` 放入列表传给 `agent.chat([...])`。
   - `LocalAgentConfig(response_schema=MyPydanticModel)` 后调用 `await response.structured_output()` 获取解析结果。

## 4. 生命周期钩子、压缩、定时、持久化与 Beta API

- **十大装饰器钩子（`google.antigravity.hooks`）**：`@hooks.on_session_start`、`@hooks.on_session_end`、`@hooks.pre_turn`、`@hooks.post_turn`、`@hooks.pre_tool_call_decide`（审批/拒绝/改写 `modified_args`）、`@hooks.post_tool_call`、`@hooks.on_tool_error`、`@hooks.on_interaction`、`@hooks.on_compaction`、`@hooks.stop`（返回 `StopDecision.CONTINUE` 或 `ALLOW_STOP`）；均传入 `LocalAgentConfig(hooks=[...])`。Token 审计读取 `response.usage_metadata.total_token_count`。
- **上下文滑窗压缩**：`CompactionConfig(token_threshold=50_000)` 超阈值自动压缩早期历史并保留近期原样轮次。
- **Triggers 与会话持久化**：`triggers=[every(60, check_status)]`；`LocalAgentConfig(save_dir="./sessions", conversation_id=..., app_data_dir=...)` 实现跨重启恢复（注意 `conversation_id` 长度须 `>= 32` 且仅含字母、数字与连字符 `-`，不可用下划线）。
- **实验特性（`beta` 命名空间）**：通过 `google.antigravity.beta` 与 `agent.beta` 暴露（如 `@beta.workflows.define` + `await agent.beta.run_workflow(...)`）。

## 5. 本地离线模型（LiteRT 与 OpenAI 兼容服务）

| 配置类 | 适用后端 | 关键特性与注意事项 |
| :--- | :--- | :--- |
| **`LiteRTAgentConfig`** | 本地 `.litertlm` 权重（如 Gemma 4 26B A4B，建议 `>= 24 GB` 显存/统一内存） | 自动启停本地回环服务；自动识别 `gpu`（Metal/CUDA）/`npu`/`cpu`；支持本地视觉（`google-antigravity >= 0.1.24` + `litert-lm >= 0.19.1`）与自动 Prefix KV 缓存；默认应用 `.lightweight()` 预设并将 `compaction_config` 设为 `40960`（适配 64k KV-cache）；`model_path` 与 `cache_dir` **不自动展开 `~`**，须用 `os.path.expanduser()` 且 `cache_dir` 须预先存在 |
| **`LocalOpenAIAgentConfig`** | Ollama、LM Studio、vLLM 等（**不可**用于 `litert-lm serve`） | 传入 `model`（如 `"gemma4:26b"`）与 `base_url`（如 `"http://localhost:11434/v1"`），建议链式调用 `.lightweight()` 优化提示与工具集 |

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Google Antigravity SDK | `https://antigravity.google/docs/sdk/overview.md` | 安装、API Key / Gemini Enterprise 接入与示例索引 |
| Personas and system instructions | `https://antigravity.google/docs/sdk/personas.md` | `TemplatedSystemInstructions` 与 `CustomSystemInstructions` |
| Custom tools and agent skills | `https://antigravity.google/docs/sdk/tools.md` | `BuiltinTools`、自定义 Python 函数、`ASK_QUESTION` 与 `skills_paths` |
| MCP integration | `https://antigravity.google/docs/sdk/mcp.md` | `McpStdioServer` 与 `McpStreamableHttpServer` 编程接入 |
| Safety policies and permissions | `https://antigravity.google/docs/sdk/policies.md` | 声明式 `allow`/`deny`/`ask_user` 与 `run_interactive_loop` |
| Multi-agent subagent delegation | `https://antigravity.google/docs/sdk/subagents.md` | 动态自克隆、`SubagentConfig` 与 `skills_config` 三模式 |
| Outputs, inputs, and streaming | `https://antigravity.google/docs/sdk/structured-output.md` | 流式 `thoughts`/Token、多模态附件与 Pydantic `response_schema` |
| Lifecycle hooks, triggers, persistence | `https://antigravity.google/docs/sdk/lifecycle.md` | 十大钩子装饰器、`CompactionConfig`、`triggers`、持久化与 `beta` |
| Run agents with local models | `https://antigravity.google/docs/sdk/local-models.md` | `LiteRTAgentConfig`（含视觉与 Prefix 缓存）与 `LocalOpenAIAgentConfig` |
