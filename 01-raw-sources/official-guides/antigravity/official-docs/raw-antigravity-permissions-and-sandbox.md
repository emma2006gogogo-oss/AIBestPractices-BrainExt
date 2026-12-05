---
id: raw-antigravity-permissions-and-sandbox
title: Antigravity 官方指南：Agent 权限治理与 OS 原生终端沙箱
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
tags:
  - official-docs
  - antigravity
  - permissions
  - sandbox
  - security
summary: 依据 Google Antigravity 官方文档整理 Deny/Ask/Allow 权限引擎优先级与七类 action(target) 语法、Shell 精确匹配防御边界、四档权限预设及 Linux/macOS/Windows OS 原生终端沙箱隔离机制。
source_url: https://antigravity.google/docs/permissions.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: a82394044a08cf240f27c590b3b9328b2f7a17702a8d2d59983850d8821956b6
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：Agent 权限治理与 OS 原生终端沙箱

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-pitfalls|Antigravity 避坑指南]]。

## 核心结论

- **冲突裁决铁律：`Deny > Ask > Allow`**：所有敏感操作均映射为 `action(target)` 资源表达式，全局、项目与显式规则叠加生效；显式规则始终优先于任何预设或沙箱自动放行（例如将 `command(rm)` 设为 `Ask`，即使命令处于沙箱内也会弹窗确认）。
- **隐式推导与危险 Shell 防退化**：允许 `write_file` 自动隐含 `read_file`，拒绝 `read_file` 自动阻断 `write_file`；当检测到命令替换（`$(...)`、反引号、`<( ... )`）、算术展开（`$((...))`）、花括号展开（`{a,b}`）、非字面命令名、危险工具子命令标志（如 `git -c core.pager=`、`tar --to-command`）或 Windows Shell（PowerShell/CMD）时，自动关闭前缀匹配，要求全行精确匹配或 `regex:` 匹配，否则回退为 `Ask`。
- **四档预设（个人账号）与企业三段式**：个人账号 App 提供 **Request Review**、**Default**（默认，沙箱内放行、沙箱外询问）、**Auto**（沙箱内放行、沙箱外自动安全评估可逆命令）与 **Turbo**；CLI 自 `v1.5.7` 起在支持环境默认进入 `auto` 模式；企业与商业账号沿用旧版权限模型（含 `unsandboxed(...)` 越狱规则）。
- **零虚拟机开销的 OS 原生 Terminal Sandbox**：分别基于 Linux Kernel Namespaces、macOS `sandbox-exec`（Seatbelt SBPL）与 Windows 11 24H2+ 进程安全环境（AppContainer），默认阻断出站网络及 `~/.ssh`、`.env`、`~/.git-credentials` 等敏感配置目录。

## 1. 统一权限引擎与 `action(target)` 语法

### 1.1 七大资源动作与匹配规则

| Action | 目标格式示例 | 默认回退 | 核心匹配语义 |
| :--- | :--- | :--- | :--- |
| **`read_file`** | `read_file(/path)`、`read_file(*)` | Ask（工作区内默认 Allow；CLI `auto` 模式 `v1.5.14+` 支持工作区外只读） | 匹配绝对路径或相对工作区路径（开启沙箱时 `allow`/`deny` 须写绝对路径或 `*`），递归覆盖子文件 |
| **`write_file`** | `write_file(/path)`、`write_file(*)` | Ask（工作区内默认 Allow） | 同 `read_file`，且隐式授予同路径 `read_file` 权限 |
| **`read_url`** | `read_url(google.com)`、`read_url(*)` | Ask | 匹配主机名与子域，忽略路径；**同步编译为终端沙箱的出站网络白名单** |
| **`execute_url`** | `execute_url(localhost:3000)`、`execute_url(*)` | Ask | 控制浏览器 Subagent 打开或跳转页面；按 `localhost:port` 隔离端口，且敏感 Google 子域（如 `mail.google.com`、`docs.google.com`、`drive.google.com`、`console.cloud.google.com`）需单独授权；`read_url` 不覆盖此项 |
| **`download_url`** | `download_url(domain)`、`download_url(*)` | Ask | 控制 App 内置浏览器下载（`v2.30.0+`）；`data:`/`blob:` 始终询问一次，可执行与主动脚本类文件直接拦截 |
| **`command`** | `command(git)`、`command(regex:npm run (build|test))`、`command(*)` | Ask（`Default`/`Auto` 预设下沙箱内自动放行） | POSIX Shell 默认按完整词/Token 前缀匹配；`regex:` 对空白切分后的词做锚定正则（或对全行做 `regex:`）；覆盖沙箱内外命令 |
| **`unsandboxed`** | `unsandboxed(git push)`、`unsandboxed(*)` | Ask | **仅限商业/企业账号**（旧版权限设置），授权命令绕过终端沙箱在宿主机运行；个人账号应改用 `command(...)` |
| **`mcp`** | `mcp(server/tool)`、`mcp(server/*)`、`mcp(*)` | Ask | 匹配本地与远程 MCP 服务器的指定工具或整台服务器 |

### 1.2 跨平台与 Shell 安全匹配细节

- **Windows 路径归一化**：评估前自动剥离盘符（如 `C:`）并将反斜杠 `\` 转为正斜杠 `/`。
- **允许前缀匹配的常规组合**：管道 `|`、`&&` / `||` / `;` 串联、带引号字面量、普通 `$VAR` 参数、简单文件重定向及透明包装器（`timeout`、`nohup`、`nice`、`env`，评估其内部真实命令）。例如允许 `command(git)` 时，`git status && git log` 自动放行，而 `git log $(whoami)` 会退回询问。
- **交互弹窗扩权**：对于文件、URL 与 MCP 审批弹窗，可在点击 **Allow** 前直接编辑卡片中的目标路径（例如将 `/project/file.txt` 放宽为 `/project`），仅本次会话后续有效（终端命令不支持交互改范围）。

### 1.3 典型 `allow` / `deny` / `ask` 规则示例

```json
{
  "permissions": {
    "allow": [
      "command(git)",
      "command(regex:npm run (build|lint|test))",
      "read_file(/var/log/app)",
      "write_file(/tmp/build-output)",
      "read_url(google.com)",
      "mcp(linter/*)"
    ],
    "deny": [
      "command(rm -rf)",
      "command(regex:curl .*)",
      "command(sudo)",
      "read_file(~/.aws)",
      "write_file(~/.ssh)"
    ],
    "ask": [
      "command(*)",
      "execute_url(aws.amazon.com)",
      "mcp(sql/execute_mutation)"
    ]
  }
}
```

## 2. 权限预设对照表（App 与 CLI）

### 2.1 Antigravity App 四档预设（个人账号）

| 预设 | Terminal Sandbox | 终端命令策略 | 文件访问范围 | MCP & Web |
| :--- | :--- | :--- | :--- | :--- |
| **Request Review** | 关闭 | 全部询问 | 仅工作区 | 询问 |
| **Default**（默认） | 开启 | 沙箱内放行；沙箱外询问 | 工作区 + 临时目录 | 询问 |
| **Auto**（macOS/Linux `v2.23.0+`，Windows `v2.26.0+`） | 开启 | 沙箱内放行；沙箱外自动安全评估（安全可逆放行，高危/不可逆询问） | 工作区 + 临时目录 | 询问 |
| **Turbo** | 关闭 | 全量放行（无隔离） | 全文件系统 | 放行 |

> 注：可通过 **Settings > General > Global Permissions**、单项目 **Settings > Projects**（默认 **Inherit Global**）或对话框 Composer 权限选择器切换；商业/企业账号使用 **Require Review / Proceed in Sandbox / Always Proceed** 与 **Default / Full machine / Turbo mode**。Remote Agents 独立在 `Permissions > Remote` 管理，默认 **Always proceed (Turbo)**，暂不支持 **Auto**。

### 2.2 Antigravity CLI 配置要点

- 自 `v1.5.7` 起可用环境默认开启 `auto` 模式；不支持沙箱的系统（Windows 10、旧版 Windows 11、禁用非特权 user namespaces 的 Linux/容器）自 `v1.4.4` 起自动隐藏并回退至 `default`（`request-review`）。
- 若显式配置 `toolPermission`: `strict` 会覆盖 `auto` 模式（连读文件也逐一询问）；`always-proceed` / `--dangerously-skip-permissions` 会跳过除 `ask`/`deny` 外的所有确认。

## 3. OS 原生 Terminal Sandbox 隔离边界

| 操作系统 | 底层隔离技术 | 默认保护与挂载边界 |
| :--- | :--- | :--- |
| **Linux** | Kernel Namespaces | 隔离文件系统视图、隐藏宿主机进程并切断默认网络；受禁用非特权 user namespaces 限制 |
| **macOS** | `sandbox-exec`（Seatbelt SBPL） | 限制文件读写与 Socket 连接；未显式挂载的路径在沙箱内不可见 |
| **Windows** | Process Security Environments（AppContainer） | 需 Windows 11 24H2（2026 年 8 月更新及以上）；用户目录外文件夹只读不可写，隐藏用户敏感文件 |

### 3.1 默认阻断与动态联动规则

1. **敏感凭据默认封锁**：无论在哪个系统，沙箱默认阻断 `~/.ssh`、`.env`、`~/.git-credentials` 及用户配置目录（`~/.config` / `XDG_CONFIG_HOME`、`~/Library/Application Support`、`AppData\Roaming`，内置工具链 Git/Go/npm/Python 除外）。
2. **动态文件系统挂载**：工作区与 `write_file` 允许路径以**读写**挂载，`read_file` 允许路径以**只读**挂载，结合系统工具只读目录（`/usr`、`/etc`）与临时目录/构建缓存运行。
3. **默认断网 + `read_url` 白名单**：沙箱内命令默认无网络访问，所有 `read_url(...)` 放行域名自动注入沙箱出站白名单；CLI 还可通过 `settings.json` 的 `sandboxProxy` 将沙箱流量导向自建 HTTP 代理。
4. **沙箱逃逸与回退**：当命令（如 Docker 或需联网安装）必须绕过沙箱时，在 **Default** 下弹出审批提示；在 **Auto** 下自动评估安全性；在企业账号旧设置中则弹出 `Allow sandbox bypass for command execution?` 显式警示，批准永久放行会写入 `unsandboxed(...)` 规则。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Agent permissions | `https://antigravity.google/docs/permissions.md` | `Deny > Ask > Allow` 引擎、`action(target)` 语法、精确匹配边界与预设矩阵 |
| Terminal sandbox | `https://antigravity.google/docs/sandbox.md` | 三大操作系统原生沙箱实现、默认封锁目录、动态权限挂载与 CLI 参数 |
