---
id: antigravity-pitfalls
title: Google Antigravity 常见踩坑与避坑清单
layer: curated-knowledge
doc_type: tool-guide
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - software-engineering
  - paper-learning
  - scientific-research
  - product-design
  - research-and-writing
tools:
  - antigravity
models:
  - gemini
  - claude
tags:
  - antigravity
  - pitfalls
  - sandbox
summary: 总结 Antigravity 在工作区路径、终端沙箱、Subagent 隔离与浏览器验证中最高频的翻车点及预防策略。
derived_from:
  - raw-google-antigravity-and-gemini-guide
---

# Google Antigravity 常见踩坑与避坑清单

## 核心结论

- **路径无空格铁律**：工作区目录名严禁包含空格；一旦在磁盘重命名目录，旧对话绑定的工作区元数据不会自动跟随，必须在 Projects 中重新打开新目录并开启新对话。
- **沙箱与权限最小化**：优先在 Standard Sandbox 运行命令；只有单条确实需要联网/越界访问的命令才申请 `BypassSandbox`，绝不把本地构建/测试打包进整条 unsandboxed 命令链。

## 高频踩坑与解法对照

| 踩坑现象 | 根因 | 正确解法 |
| :--- | :--- | :--- |
| 命令报错 `no such directory` | 对话创建后工作区路径在系统改名（如删掉了空格） | 在 Antigravity Projects 重新打开规范命名目录并新建对话 |
| 用 `curl` 检查前端页面以为上线成功 | 未渲染 JS、未测试真实 DOM 交互 | 启动本地服务后立刻委派 `browser` subagent 打开并点击验收 |
| 在公开知识库里写入本地用户名路径 | 把终端回显的绝对路径原样粘贴进 Markdown | 全库统一使用 `<workspace-root>` 占位，提交前必跑 `validate_kb.py` |
| 主会话被大量探索性 `read_file` 塞满 | 跨几十个文件的广度搜索没交给子代理 | 广度探测交给 `research` subagent，主会话只消费汇总结果与关键行号 |

## 反模式与避坑

- 让 `browser` subagent 去探测内部 CLI 端口或绕过登录/支付门禁。
- 不读关联 `SKILL.md` 就凭记忆调用插件工具链（如 `scientific-literature` 下的各技能）。
