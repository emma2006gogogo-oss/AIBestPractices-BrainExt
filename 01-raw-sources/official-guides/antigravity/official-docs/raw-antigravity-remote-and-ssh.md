---
id: raw-antigravity-remote-and-ssh
title: Antigravity 官方指南：Remote Agents、Remote Control 与 SSH 远程开发
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - scientific-research
tools:
  - antigravity
models:
  - gemini
tags:
  - official-docs
  - antigravity
  - remote-agents
  - remote-control
  - ssh
summary: 依据 Google Antigravity 官方文档整理 Remote Agents 云端托管、Remote Control 跨设备控制本地会话、App Connect over SSH 远程主机开发三大远程方案对比、环境凭据安全与排查指引。
source_url: https://antigravity.google/docs/remote-agents.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: d9262ec83c640fbd255e6c3fcb1208f53b193b2facfa9d69b437933323ba8e29
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：Remote Agents、Remote Control 与 SSH 远程开发

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-pitfalls|Antigravity 避坑指南]]。

## 核心结论

- **三大远程形态按运行位置与离线能力分工**：**Remote Agents** 运行在 Google 托管隔离云端，本机休眠/关机仍持续运行；**Remote Control** 通过浏览器（`antigravity.google.com`）远程操控你开机在线的本地 App 或 CLI；**Connect over SSH** 让 App 通过 OpenSSH 直连你的远端 64 位 Linux 主机并在远端启动服务。
- **Remote Agents 凭据必须走 Network Secrets 或环境变量**：严禁将密钥硬编码进 `.agents/environment.json` 或 Setup 脚本；优先使用 **Network secrets**（代理仅在发往指定主机出站 HTTP 请求时注入，容器内不可见）。
- **Remote Control 支持会话级隧道与系统级守护进程**：CLI 既可用 `/remote-control` 或 `agy --remote-control` 临时绑定当前终端（退出即关闭），也可通过 `agy remote-control start` 注册为 Linux `systemd` / macOS `LaunchAgent` / Windows 计划任务常驻守护。
- **SSH 窗口支持断线保活**：关闭 `(SSH: <host>)` 窗口仅断开 SSH 隧道，远端 `~/.antigravity-hub-server/` 与运行中 Agent 仍在主机继续执行；仅在执行 **Stop SSH Server…** 时才彻底终止远端服务。

## 1. 三大远程方案选型对比

| 维度 | Remote Agents（Pro / Ultra 个人账号） | Remote Control | Connect over SSH（App `v2.33.0+`） |
| :--- | :--- | :--- | :--- |
| **运行位置** | Google 托管隔离云环境 | 你自己的本地工作站或服务器 | 你的远端 64 位 Linux 主机（`x86_64` / `arm64`，`glibc 2.26+`） |
| **本机在线要求** | **无需本机保持开机**，合盖/离线照常跑 | 需要宿主机保持开机与联网 | 宿主机保持开机，客户端关闭窗口后远端继续跑 |
| **代码与文件来源** | 挂载 **Resources**：GitHub 仓库（同 Project 私有仓须同 Owner）、Google Drive、上传文件（单文件 `<= 8 MiB`、每项目 50 个/100 MiB、账号总量 2 GiB，存放在远程上传目录） | 宿主机本地目录、工具链与 Git worktree | 远端 Linux 主机文件系统与 Git worktree |
| **定制与扩展** | 加载仓库 `AGENTS.md`/`GEMINI.md`、`.agents/skills`、上传个人技能（`<= 2 MiB` / 100 文件）与远程 Marketplace 插件；不继承纯本地 MCP/技能 | 完整保留宿主机工具链、凭证与本地定制 | 读取远端主机 `~/.gemini/` 与项目级 Skills/Rules/Hooks/MCP/Plugins（OAuth 经 SSH 中继） |
| **典型适用场景** | 移动端/跨设备推进 GitHub 仓库任务、后台定时 Automations 与云端 `/swarm` | 需依赖本地硬件、本地开发服务器或未提交本地工作区 | 远程 GPU/Linux 编译服务器开发 |

## 2. Remote Agents 关键配置与当前限制

1. **启动与切换**：网页端 `antigravity.google.com`、App 输入框切换 **This Computer → Remote**，或 CLI (`1.4.12+`) 运行 `agy --remote-agent`（支持 `--project`、`--new-project`、`-c`、`--conversation`；App 支持与本地项目互相 **Clone from Remote / This Computer**）。
2. **可复现环境（`/env-setup`）**：
   - 推荐团队仓库提交 `.agents/environment.json`（含 `install` 命令与可选后台 `terminals` 数组）；或配置项目级 **Setup script**（远程环境初始化脚本在 `.agents/environment.json` 之后执行）。
   - 凭据管理：使用 **Settings / Project Settings > Environment** 中的 **Network secrets**（推荐，防代码泄露）与 **Environment variables**。
3. **云端能力与限制**：
   - 内置 Git 变更审阅与提交推送、交互式云端终端、桌面浏览器实时本地端口预览、内置远程浏览器、Scheduled Automations 与 `/swarm`。
   - 独立权限设置在 `Permissions > Remote`（App）或 `/config` > **Remote Agent**（CLI `1.5.14+`），默认 **Always proceed (Turbo)**，**暂不支持 Auto 权限预设**。
   - **CLI `--remote-agent` 暂不支持项**：`-p`（`--print`）、`GEMINI_API_KEY` 认证、`/codesearch`、`/diff`、`/fork`、`/rewind`、`/btw`、`/voice`、`!` 本地 Shell、向 Subagent 发 `@` 消息（文件 `@` 支持）。

## 3. Remote Control 跨设备控制指南

1. **App 端开启**：**Settings > Application** 打开 **Enable Remote Control** 并设置 **Device Name**，即可在任意设备浏览器访问 `antigravity.google.com` 切换机器（移动端可添加到主屏幕接收推送通知）。
2. **CLI 交互模式 vs 常驻后台守护**：
   - **交互式**：会话内 `/remote-control`（`/remote-control off` 断开）或 `agy --remote-control`，终端与网页端双向实时同步且支持跨端批准工具调用（`y/n`）；CLI 退出即销毁隧道。
   - **后台守护进程**：`agy remote-control start [--name "my-workstation"]`（注册为 Linux `systemd`、macOS `LaunchAgent` 或 Windows Scheduled Task；可用 `status` / `stop` 管理，或在 `~/.gemini/config/config.json` 修改 `cliRemoteControlHostname` 后重启）。Windows 需管理员权限注册开机自启，非管理员仅登录后启动。

## 4. App Connect over SSH 使用与排查

1. **前置条件**：本地 App `v2.33.0+` + OpenSSH（可用 `ANTIGRAVITY_SSH_BIN` 指定）；远端 64 位 Linux（不支持 macOS、Windows 与 `musl`/Alpine）、`sshd_config` 允许端口转发（`AllowTcpForwarding yes` 或 `local`，含 `ProxyJump` 跳板机）、远端支持出站 HTTPS 且 `$HOME` 可写可执行。
2. **连接与 Shell 环境**：支持 Sidebar **SSH Host…**、命令面板 **Connect to SSH Host…** 或 `--ssh-host=<dest>`；自动读取 `~/.ssh/config` 与 `ssh-agent`（自定义配置文件需 `chmod 600`）。远端服务端通过 `$SHELL -l -i`（10 秒超时）解析环境变量，建议在 `~/.bashrc`/`~/.zshrc` 中跳过 `ANTIGRAVITY_RESOLVING_ENVIRONMENT=1` 时的耗时提示，并用 `[ -t 0 ]` 包裹 `exec zsh`。
3. **与本地窗口差异**：不展示侧栏内置浏览器（链接用本地默认浏览器打开）；`/browser` 连接的是**远端主机**上的 Chrome；麦克风需当前会话授权，摄像头/录屏禁用；隐藏 **Open in IDE** 等本地动作。
4. **常见错误码排查**：`FORWARDING_PROHIBITED`（开启 `AllowTcpForwarding`）、`UNSUPPORTED_HOST`（非 glibc 64 位 Linux）、`SHARED_HOME_UNSUPPORTED`（多机共享网络 `$HOME` 时选 **Take Over** 或隔离 `$HOME`）、`INSTALL_FAILED`（检查 `~/.antigravity-hub-server/` 空间、`noexec` 及非交互 Shell 静默）。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Remote Agents | `https://antigravity.google/docs/remote-agents.md` | 云端托管环境、Resources 挂载、`/env-setup`、Network Secrets 与 CLI 限制 |
| Remote Control | `https://antigravity.google/docs/remote-control.md` | App/CLI 远程控制、双向实时同步与 `agy remote-control` 守护进程 |
| Connect over SSH | `https://antigravity.google/docs/ssh.md` | App OpenSSH 远程连接前置要求、断线保活、OpenSSH 覆盖项与错误码表 |
