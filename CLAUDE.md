# CLAUDE.md — Claude Code 入口协议

@AGENTS.md

## Claude Code 专属约定

1. **角色定位**：在本知识库体系中，Claude Code 被定义为**软件研发/工程编码的日常主力引擎（Primary Coding Workhorse）**；在维护本知识库自身时，同样严格遵循 `AGENTS.md` 中的四级渐进式披露协议。
2. **检索先行，拒绝全仓通读**：
   - 查阅工具/模型/工作域经验前，先运行：
     `python3 00-governance/scripts/kb_query.py pack <domain>` 或 `python3 00-governance/scripts/kb_query.py search "<query>"`。
   - 需要定位大文档具体章节时，使用 `python3 00-governance/scripts/kb_query.py digest <slug>` 获取精确行号，再按行号读取。
3. **脚本与工具链修改规范**：
   - `00-governance/scripts/` 下的所有 Python 脚本必须保持 **纯 Python 3 标准库（零第三方依赖）**，保证在任何离线环境或 CI Runner 中开箱运行。
4. **收尾闭环门禁**：
   - 完成任何文档或脚本修改后，必须执行并确认以下两条命令全部退出码为 `0`：
     - `python3 00-governance/scripts/validate_kb.py`
     - `python3 00-governance/scripts/build_ai_layer.py`
   - 若仅做本地验证而不修改知识内容，可用 `python3 00-governance/scripts/build_ai_layer.py --check` 确认 AI 数据层无漂移。
