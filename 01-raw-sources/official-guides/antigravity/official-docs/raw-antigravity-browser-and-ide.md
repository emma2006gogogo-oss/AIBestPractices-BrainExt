---
id: raw-antigravity-browser-and-ide
title: Antigravity 官方指南：浏览器自动化验证与 IDE 扩展生态
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-05
domains:
  - software-engineering
  - product-design
  - research-and-writing
tools:
  - antigravity
models:
  - gemini
tags:
  - official-docs
  - antigravity
  - browser
  - ide
  - extensions
  - tab
summary: 依据 Google Antigravity 官方文档整理内置浏览器与 Chrome DevTools MCP 双轨自动化机制、Browser Actuation Rules 与安全护栏、多端模式对照及 IDE Extensions / Antigravity IDE 核心能力。
source_url: https://antigravity.google/docs/browser.md
publisher: Google
fetched_at: 2026-12-05
content_sha256: 6e503b27b682c9e18a47511fddf13d04f21fae81a216318feb2661901f27135c
license_note: Official public documentation authoritative summary; copyright belongs to Google.
---

# Antigravity 官方指南：浏览器自动化验证与 IDE 扩展生态

> 只读声明：本文件属于 `01-raw-sources/` 原始数据层，严格依据 Google Antigravity 官方 `.md` 文档（`fetched_at: 2026-12-05`）结构化精编，零主观评价。实战经验请见 [[antigravity-overview-and-setup|Antigravity 概览]] 与 [[antigravity-pitfalls|Antigravity 避坑指南]]。

## 核心结论

- **浏览器自动化采用“内置浏览器 + Chrome DevTools MCP”双后端**：个人账号在 Antigravity App (`v2.30.0+`) 无需配置 Chrome 或 Node.js，自然语言或 `/browser` 即可在侧栏内置浏览器并发打开多标签页验证 UI（默认运行 Gemini Flash 节省高阶配额）；CLI、商业/企业账号 App 及本地 Antigravity IDE (`v2.6.0+`)/VS Code 扩展 (`v1.9.0+`) 则通过 `/browser` 经 Chrome DevTools MCP 驱动本地 Chrome (`v144+`)。
- **人机协同与零焦点窃取**：内置浏览器标签页支持并行运作、动画光标提示、随时点击红色 **Stop** 一键接管控制权，以及遇登录/MFA/Passkey/CAPTCHA 时自动暂停等待人工登录后由对话唤醒续接（按账号持久隔离 Cookie）。
- **纵深安全护栏**：内置浏览器阻断身份提供商与支付页操作并自动遮罩敏感 iframe，清洗网络日志中的 Cookie/Authorization/JWT，禁止全屏/指针锁定/重定向上内网或云元数据 IP，且 `localhost` 按端口严格隔离、`google.com` 通用放行不涵盖 `mail`/`docs`/`drive`/`console.cloud` 等敏感子域。
- **七大编辑器覆盖与独立 IDE 特性**：官方扩展覆盖 VS Code、Visual Studio 2026、JetBrains 全家桶、Android Studio（ACP）、Zed、Xcode、Eclipse 并支持通用 `agy acp`；独立 Antigravity IDE 提供 **Supercomplete**（文件级代码建议）、**Tab-to-Jump**、**Agent Side Panel** 与行内 Diff 审批（`Alt+Enter` / `Cmd+Alt+M`）。

## 1. Browser Use 跨端模式与工作流

### 1.1 三大端能力对比

| 能力维度 | Antigravity App（内置浏览器，个人账号 `v2.30.0+`） | CLI & App 商业/企业账号（`/browser`） | Antigravity IDE `v2.6.0+` & VS Code `v1.9.0+` |
| :--- | :--- | :--- | :--- |
| **底层引擎与依赖** | 内置侧栏浏览器（零外部浏览器或 Node.js 配置） | 本地 Google Chrome (`v144+`) + Chrome DevTools MCP (`npx`) | 本地 Google Chrome (`v144+`) + Chrome DevTools MCP（仅限本地工作区，Remote-SSH 不可用） |
| **启动方式** | 自然语言自动调用或 `/browser <task>` | `/browser <task>`（需在 Chrome 开启 `chrome://inspect/#remote-debugging`） | `/browser <task>` |
| **并行标签页** | 支持多 `browser` Subagent 并发在独立隔离标签页操作，互不干扰 | 单实例单连接 | 单实例单连接 |
| **Cookie 与登录** | 按 Antigravity 账号持久隔离的 Cookie 档案，支持暂停-登录-续接 | 复用当前运行中的 Chrome Profile | 复用当前运行中的 Chrome Profile |
| **录制与剖析** | 实时观摩 + 保存截图 Artifact；捕获 Console 错误与脱敏网络请求 | 截图 + 可选 MP4 会话录制（CLI `v1.5.9+`）+ 完整 DevTools 性能 Trace / Lighthouse / `evaluate_script` | 截图 + 可选 WebM 录制 + DevTools 性能 Trace / Lighthouse / `evaluate_script`（受 JS 策略控制） |

### 1.2 手动浏览与页面取证（Antigravity App）

- 侧栏 `Cmd+T`/`Ctrl+T` 打开内置浏览器；点击对话链接时：`Cmd`/`Ctrl`+点击为后台打开，`Cmd+Shift`/`Ctrl+Shift`+点击为前台打开，`Shift`/`Option`/`Alt`+点击在系统默认外置浏览器打开。
- 选中网页任意文本可右键 **Comment**（`C`）附加锚定批注或 **Quote**（`Cmd+L`/`Ctrl+L`）插入原文与 URL；工具栏提供视口截图插入对话、TLS 证书与单站 Cookie 清除及 WebUSB/WebHID/Web Serial 设备选择。

## 2. 浏览器权限规则（Allowlist / Denylist）与安全边界

1. **规则配置入口（`Browser Actuation Rules`）**：在 App（**Settings > Browser**）或 IDE（**Antigravity > Open Settings > Browser**）中可分别配置 **Execute URLs**（`execute_url`）与 **Download files**（`download_url`）。CLI/IDE 使用 Chrome DevTools MCP 时还可配置 **Browser Javascript Execution Policy**（`Request Review` 默认 / `Always Proceed` / `Disabled`）。
2. **匹配与优先级规则**：
   - **Deny > Allow**（即便在 **Turbo** 预设下 Deny 仍生效）；规则匹配域名与常规子域，忽略路径；每次跨域重定向跳都会重检权限。
   - **端口级 `localhost` 隔离**：`localhost:3000` 授权不覆盖 `localhost:8080`（仅写不带端口的 `localhost` 才匹配全端口）。
   - **敏感 Google 子域需单独显式授权**：`accounts.google.com`、`myaccount.google.com`、`mail.google.com`、`docs.google.com`、`drive.google.com`、`calendar.google.com`、`chat.google.com`、`colab.research.google.com`、`console.cloud.google.com` 不会被 `google.com` 或 `cloud.google.com` 覆盖。
   - **企业只读域名白名单**：管理员配置的域名显示在 **Organization Allowed Domains (Read-Only)** 下，Agent 无法打开名单外任何站点。
3. **文件上传与下载限制**：
   - **上传**：仅限任务暂存文件（最多 20 个、单文件 `<= 50 MiB`、总计 `<= 100 MiB`），且**每次上传都强制单次确认（Turbo 下也不免除）**。
   - **下载**：`data:` 与 `blob:` 下载始终需要单次确认；可执行、安装包、脚本与主动标记文件（`.exe`、`.dmg`、`.pkg`、`.msi`、`.bat`、`.cmd`、`.ps1`、`.sh`、`.dll`、`.so`、`.dylib`、`.html`、`.svg`、`.xml`、`.wasm`）一律自动阻断。
4. **常驻安全防护**：登录页与支付页（Stripe、PayPal、Adyen、Braintree、Google Pay 等）强制禁止代理操作并在截图前自动遮罩；内置浏览器 Worker 无工作区/Shell 权限且不执行任意页面内 JS。

## 3. IDE Extensions 与 Antigravity IDE 核心能力

### 3.1 官方支持的编辑器矩阵与认证

| 编辑器 | 最低版本/安装入口 | 认证与企业版支持 |
| :--- | :--- | :--- |
| **Visual Studio Code** | VS Code `1.90+`（VS Code Marketplace） | 个人账号 / Gemini Enterprise（GA） |
| **Visual Studio** | Visual Studio 2026 (`17.8+`) VSIX | 个人账号 / Gemini Enterprise（GA） |
| **JetBrains IDEs** | `2026.2.1+`（JetBrains AI > Settings > Agents） | 个人账号 / Gemini Enterprise（GA，JSON 配置） |
| **Android Studio** | 支持 Bring Your Own Agent (ACP) 的版本 | 个人账号 / Gemini Enterprise（Preview） |
| **Zed** | `0.140.0+`（External Agents Registry） | 个人账号 / Gemini Enterprise（GA，JSON 配置） |
| **Xcode** | Xcode `27 beta 6+`（Settings > Intelligence） | 个人账号 / Gemini Enterprise（GA，JSON 配置） |
| **Eclipse** | `2026-06+`（Eclipse Marketplace） | 个人账号 / Gemini Enterprise（GA） |
| **其他 ACP 编辑器** | 启动 CLI `agy acp` 作为 JSON-RPC 子进程 | 复用本地 `agy` 登录与配置 |

### 3.2 Antigravity IDE 编辑器工作流

- **Supercomplete 与 Tab-to-Jump**：光标附近提供跨文件多处同步修改建议（含缺失 import 补全，灰色插入 / 红色删除线预览，`Tab` 接受、`Esc` 放弃），接受后行尾提示 **Tab to Jump** 预测下一处编辑位置；可在状态栏 **Tab Settings** 调节 `Tab Speed`（`Fast` 默认 / `Slow`）。
- **Agent Side Panel 与行内变更审阅**：`Cmd+L`/`Ctrl+L` 将选中行送入侧栏对话；编辑完成后文件内高亮展示变更，单处可用 `Alt+Enter`（`Option+Enter`）接受或 `Alt+Shift+Enter` 拒绝，底部工具栏提供 **Accept all / Reject all**；选中代码按 `Cmd+Alt+M`（`Ctrl+Alt+M`）或点行号边栏 `+` 可直接向对话队列添加代码评审批注。

## 官方权威出处

| 官方页面 | 权威 URL | 核心覆盖内容 |
| :--- | :--- | :--- |
| Browser use | `https://antigravity.google/docs/browser.md` | 内置浏览器 vs Chrome DevTools MCP、并行标签页、接管与安全防护 |
| IDE browser overview | `https://antigravity.google/docs/ide/browser.md` | IDE 中 `/browser` 前置依赖、本地工作区限制与 JS 执行策略 |
| Allowlist and denylist | `https://antigravity.google/docs/ide/allowlist-denylist.md` | `execute_url`/`download_url` 规则匹配、端口隔离、敏感子域与企业白名单 |
| IDE extensions | `https://antigravity.google/docs/ide/extensions.md` | 七大编辑器扩展接入、ACP 与企业 SSO/BYOID 认证 |
| Antigravity IDE: Tab and navigation | `https://antigravity.google/docs/ide/tab.md` | Supercomplete、Tab-to-Jump 与 Tab Settings |
| Agent side panel | `https://antigravity.google/docs/ide/agent-side-panel.md` | 编辑器侧栏对话与变更审批栏用法 |
| Review changes in the editor | `https://antigravity.google/docs/ide/review-changes-editor.md` | 行内 Diff 快捷键与代码评审批注 |
