---
id: antigravity-chip-ai-research-guide
title: Google Antigravity 芯片与 AI 算法科研最佳实践（官方文档版）
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - scientific-research
  - paper-learning
tools:
  - antigravity
models:
  - gemini
tags:
  - antigravity
  - scientific-research
  - ai-chips
  - algorithms
  - official-docs
  - verification-loop
  - sandbox
summary: 严格依据 Google Antigravity 官方文档整理芯片与 AI 算法科研最佳实践，涵盖官方能力边界、四端形态选型、Scientific Literature 插件、验证闭环、多智能体编排、.agents 定制体系与 IP 沙箱安全基线。
derived_from:
  - raw-google-antigravity-and-gemini-guide
implements:
  - template-research-agents-md
  - checklist-experiment-rigor
---

# Google Antigravity 芯片与 AI 算法科研最佳实践（官方文档版）

> 本文严格依据 Google Antigravity 官方文档（`antigravity.google/docs`、`antigravity.google/use-cases/science`、`deepmind.google/blog` 及官方内置规范）编写，明确区分“官方现成能力”与“基于官方定制机制的芯片/AI 科研落地方式”，不编造未发布特性或插件。

## 核心结论

- **明确官方能力边界**：Antigravity Marketplace 的 **Science** 货架目前提供 Scientific Literature、Genomics、Structural Biology、Chemistry、Mass Spectrometry 五类官方插件，尚无官方专用芯片/EDA 插件；芯片与 AI 算法科研应以 **Scientific Literature 插件 + 本地验证闭环 + 多智能体编排（`/boost`、`/goal`、`/teamwork`、`run_workflow`）+ `.agents/` 定制体系**为核心底座。
- **科研可靠性的第一原则是本地验证闭环与证据溯源**：文献数据抽取与引文核查遵循官方 Zero-Mock 与本地文件溯源原则；算子、仿真与算法实验严格执行“探索 → 计划 → 本地验证闭环”，并在指令中直接附带可执行的测试、容差校验或 benchmark 命令。
- **芯片 IP 与敏感实验必须启用官方安全边界**：始终开启 OS 原生 Terminal Sandbox（macOS Seatbelt / Linux kernel namespaces），并在 Project-Level Settings 中按 `Deny > Ask > Allow` 规则收紧文件访问与外网权限。

## 1. 官方能力边界说明

- **官方已直接提供的科研能力**：
  - **Scientific Literature 官方插件**：覆盖 arXiv / OpenAlex 检索、全文下载、PDF 与补充表格结构化解析、带源码坐标高亮的数据集抽取（Dataset Curator）及参考文献与论断核查（Citation Checker）。
  - **内核/代码库自治优化与长程多智能体推理**：官方 Science 案例明确涵盖 GPU/TPU 的 Triton、CUDA、Pallas 内核加速，C/C++/Python 仿真代码优化（保持数值容差一致），以及通过 `/teamwork` 结合并行探索与形式化验证器（如 Lean 4）求解高难科学问题。
  - **可扩展工具链与隔离执行体系**：原生支持 Rules、Skills、Hooks、MCP Servers、Plugins、Sidecars、Python SDK 与 Terminal Sandbox。
- **尚未由官方插件原生覆盖的部分**：具体芯片 EDA 工具链（如 RTL 仿真器、综合/STA 工具、波形分析器）和内部集群调度需通过项目级 `.agents/skills/`、`.agents/hooks.json` 与 `mcp_config.json` 自行封装接入。

## 2. 四端形态选型

| 官方形态 | 官方定位与核心能力 | 芯片 / AI 算法科研建议用法 |
| :--- | :--- | :--- |
| **Antigravity 2.0 App** | 独立桌面应用；支持 `/` 斜杠命令、`@` 上下文引用（文件/目录/历史会话/终端/规则/MCP）、拖拽上传图片与文件、Scheduled Tasks、Artifacts 与变更审阅面板 | 方案论证、论文精读与数据抽取、看波形/实验曲线截图分析、过夜长程任务与多智能体编排 |
| **Antigravity CLI (`agy`)** | 轻量终端 TUI（配置文件 `~/.gemini/antigravity-cli/settings.json`），支持 `@` 路径补全与非交互 `-p` 模式 | 远程 Linux GPU 集群或 EDA/仿真服务器上的日常开发、批处理脚本与 CI 集成 |
| **Antigravity IDE** | 基于 VS Code 的独立 AI-first IDE；提供 Tab/Supercomplete 补全、`⌘+I`/`Ctrl+I` 局部编辑、Diff 覆盖层与诊断自动修复 | 精写/精调 RTL、C++/CUDA/Triton 算子与 PyTorch/JAX 模型代码时的交互式编辑 |
| **Antigravity Python SDK** | `pip install google-antigravity`；通过 `Agent` 与 `LocalAgentConfig` 编程式调度（**默认只读安全模式**，传入 `CapabilitiesConfig()` 才开启写工具），支持流式读取 `thoughts` 与 `tool_calls` | 将 Agent 嵌入自动化评测流水线、消融实验驱动或批量回归脚本 |

## 3. 三大核心科研工作流

### 3.1 文献调研、基准数据抽取与引用核查（`Scientific Literature` 插件）

1. **多库检索与原文下载**：使用 `literature-search-arxiv`、`literature-search-openalex` 检索论文与元数据，使用 `paper-finder` 下载全文 PDF、XML、TeX、图表与补充材料。
   - OpenAlex 无 API Key 时共享每 IP 每天 0.10 美元额度；通过插件 Accounts 标签页或 `~/.env` 配置免费 `OPENALEX_API_KEY` 后可提升至独立每天 1 美元额度，并支持全文 PDF 下载。
2. **结构化拆解 PDF 与补充材料（`paper-processing`）**：将本地 PDF 及 `.xlsx` / `.csv` / `.docx` / `.zip` 拆解为带页码标记的文本、结构化表格、150 PPI 整页 PNG、300 PPI 裁剪图 PNG 与带归一化 `[0, 1]` 边界框的 `paper_manifest.json`，并自动识别伪装为 `.pdf` 的付费墙 HTML 文件。
3. **跨论文汇总芯片 PPA / 算法指标（`dataset-curator`）**：
   - 官方强制执行 **Zero-Mock 政策**与 **No Extraction Without Local Files**（严禁凭模型参数记忆填空，缺失数据必须置为 `null` 并记录）。
   - 先与 Agent 对齐 JSON Schema（指标、单位、实验条件），每条输出强制附带 `provenance` 溯源对象；小规模任务（`<= 10` 篇且 `<= 100` 页）自动执行 `verify_provenance.py` 逐字段核验坐标，可在 **Curated Dataset Viewer** 中点击单元格高亮原论文位置并导出 CSV/Excel。
4. **投稿前防幻觉审计（`citation-checker`）**：通过 CrossRef/OpenAlex 与网络检索核查参考文献存在性；当文稿含归因论断时自动拉取原文 PDF 核查“原文是否真正支撑该论断”，并在 **Citations Viewer** 中并排审阅。

### 3.2 算法、算子与仿真代码开发（官方 CLI Best Practices）

1. **先建本地验证闭环（Verification Loop）**：官方将本地可运行验证机制列为最有效实践。不要只要求“实现或优化 X”，必须在同一指令中明确验证命令（如 `pytest`、数值容差对比脚本、RTL lint/仿真命令或 benchmark 脚本），使 Agent 进入“修改 → 执行验证 → 读取失败输出 → 自主修复”的闭环。
2. **探索 → 计划 → 执行（Explore → Plan → Execute）**：
   - 先只读探索代码库接口、数据流与硬件约束；
   - 复杂改动前使用 **`/grill-me`**（交互式追问暴露隐含假设与边界条件）或 **`/plan`** 输出结构化实施计划 Artifact，人工审批后再修改代码；
   - 善用 **`@`** 精确指定目标文件或目录以缩小推理范围、降低 Token 消耗，并在调试曲线/波形/架构图时直接附视觉截图。

### 3.3 高难算法攻关、内核调优与并行实验编排

- **`/boost`**：高难单点科研/工程攻关（复杂 bug 根因定位、算法收敛性与复杂度分析、微架构权衡），触发深度思考、多视角规划与严格验证。
- **`/goal`**：目标与验收标准明确的长程/过夜任务（例如持续优化算子吞吐直至满足延迟与数值容差双目标），在完全达成目标前不会提前中止。
- **`/teamwork`**：数小时级大规模科研与系统优化项目，协调多智能体团队并行探索与验证（官方案例包括 Triton/CUDA/Pallas 内核搜索优化，以及并行探索搭配 Lean 4 形式化证明校验器）。
- **`run_workflow`（动态 Python 编排）**：适合把实验矩阵或批量审查写成代码逻辑，使用 `agent`、`parallel`、`pipeline`、`phase` 原语扇出与汇总；支持 `workspace="branch"` 隔离并行改代码、用轻量模型档位（`flash` / `flash_lite`）承担高扇出子任务，并用强 JSON `schema` 约束每个子 Agent 的结构化输出。
- **`/compact` 与 `/learn`**：长科研会话上下文膨胀时用 `/compact` 压缩摘要；纠正 Agent 行为或解决复杂编译/仿真环境配置后，用 `/learn` 持久化经验。

## 4. 将芯片与 AI 工具链沉淀为官方定制体系（`.agents/`）

Antigravity 从当前工作目录向上遍历至仓库根目录（`.git`）自动发现项目级定制，优先级高于全局 `~/.gemini/config/`，可直接提交至 Git 与课题组共享：

| 定制类型 | 路径与官方限制 | 芯片 / AI 算法科研落地方式 |
| :--- | :--- | :--- |
| **Rules** | `AGENTS.md`、`GEMINI.md`、`.agents/rules/*.md`；**单文件上限 24 KB（24,000 bytes）**，常驻规则总预算 **20,000 tokens**（超限自动降级为文件路径指针） | 写清科研“硬不变量”：编译/仿真/测试命令、数值容差阈值、随机种子与复现要求、禁止改动的基线目录（参考 [[template-research-agents-md|科研项目 AGENTS.md 模板]]） |
| **Skills** | `.agents/skills/<name>/SKILL.md`（可附 `scripts/`、`references/`、`examples/`、`resources/`）；采用**渐进式披露**（默认仅注入名称与描述，按需加载正文） | 将冗长 ISA/微架构 Spec 放入 `references/`，将复杂 EDA/profiling 命令封装进 `scripts/`，并在 `SKILL.md` 中写清 **Validation Steps** |
| **Hooks** | `.agents/hooks.json`；支持 6 个同步生命周期事件：`SessionStart`、`PreToolUse`、`PostToolUse`、`PreInvocation`、`PostInvocation`、`Stop`（`type: "command"`，stdin/stdout 传递 camelCase JSON） | `PreToolUse` 拦截高危命令或锁定敏感目录（`deny`/`ask`/`force_ask`）；`PostToolUse` 自动触发 linter/RTL 语法检查；`Stop` 在验证未通过时返回 `continue` 阻止提前结束 |
| **MCP Servers** | `~/.gemini/config/mcp_config.json` 或插件内 `mcp_config.json`；支持本地 **Stdio** 与远程 **Streamable HTTP**（不支持旧版 HTTP+SSE） | 将本地仿真器封装、性能分析查询、实验记录库或内部文档源暴露为标准工具 |
| **Plugins** | `.agents/plugins/<name>/plugin.json` | 将团队共用的 Rules、Skills、Hooks、MCP 打包成单一命名空间单元分发 |

## 5. 芯片 IP 与实验环境安全基线

涉及受 NDA 约束的 PDK、私有 RTL、内部算子或未公开实验数据时，应启用以下官方安全机制：

1. **保持 Terminal Sandbox 开启**：官方基于 OS 原生机制隔离终端命令（macOS 为 `sandbox-exec`/Seatbelt，Linux 为 kernel namespaces，无 VM/Docker 启动延迟），默认仅允许写入项目目录、临时目录与常见构建缓存，屏蔽 `~/.ssh`、`.env` 等敏感文件并限制外网访问。
2. **使用 Project-Level Settings 覆盖全局策略**：项目级设置优先级高于全局设置，建议在芯片/涉密科研项目中单独收紧 **Non-Workspace File Access**（`deny`/`ask`）、**Internet Access Policy** 与 **Sandbox Mode**。
3. **显式配置权限优先级**：官方权限引擎严格按 **`Deny > Ask > Allow`** 顺序评估 `action(target)` 规则；对敏感路径与禁止外传/破坏性操作配置明确 Deny 规则，必要时配合 `PreToolUse` Hook 强拦截。

## 反模式与避坑

- 让 Agent 凭记忆直接填写论文指标或芯片 PPA 数字，而不是通过本地文件 + `dataset-curator` / `citation-checker` 执行严格溯源核查。
- 在没有本地测试、仿真或数值容差校验命令的情况下直接让 Agent 大改算法或算子代码，缺少官方强调的 Verification Loop。
- 把大段 ISA 手册或冗长工具说明全部塞进 `AGENTS.md` / `GEMINI.md`，触发单文件 24 KB 截断或 20,000 tokens 预算降级，而不拆分为渐进式披露的 Skill + `references/`。
- 在包含 NDA/PDK/私有 RTL 的仓库中图省事关闭 Terminal Sandbox 或放宽全局文件与外网权限。

## 官方文档权威索引与关联阅读

- **官方全站索引**（所有 `docs/*` 页面均支持 URL 后缀 `.md` 直读）：`https://antigravity.google/llms.txt`
- **官方 CLI 最佳实践与功能参考**：`https://antigravity.google/docs/cli/best-practices.md`、`https://antigravity.google/docs/features.md`、`https://antigravity.google/docs/cli/reference.md`
- **官方定制体系**：`https://antigravity.google/docs/rules.md`、`https://antigravity.google/docs/skills.md`、`https://antigravity.google/docs/hooks.md`、`https://antigravity.google/docs/plugins.md`、`https://antigravity.google/docs/mcp.md`、`https://antigravity.google/docs/sidecars.md`
- **官方安全与沙箱**：`https://antigravity.google/docs/sandbox.md`、`https://antigravity.google/docs/permissions.md`
- **官方科研场景与发布博客**：`https://antigravity.google/use-cases/science`、`https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/`
- **官方 Python SDK**：`https://github.com/google-antigravity/antigravity-sdk-python`
- **库内关联文档**：[[raw-google-antigravity-and-gemini-guide|Google 官方指南指针]] · [[antigravity-overview-and-setup|Antigravity 概览与配置]] · [[antigravity-killer-workflows|Antigravity 杀手级工作流]] · [[antigravity-pitfalls|Antigravity 避坑指南]] · [[playbook-scientific-research|科学研究工作域 Playbook]] · [[checklist-experiment-rigor|科研实验严谨性清单]]
