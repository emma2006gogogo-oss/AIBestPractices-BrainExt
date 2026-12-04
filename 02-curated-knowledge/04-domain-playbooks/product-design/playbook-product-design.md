---
id: playbook-product-design
title: 工作域 Playbook：产品设计与原型验证
layer: curated-knowledge
doc_type: domain-playbook
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - product-design
tools:
  - antigravity
  - grok
models:
  - claude
  - gemini
  - grok
tags:
  - playbook
  - product-design
  - grill-me
  - prototype
summary: 结合 Antigravity /grill-me 压力测试、Grok 竞品真实用户槽点挖掘与交互式 HTML 原型/PRD 快速验证的产品设计工作流。
derived_from:
  - raw-google-antigravity-and-gemini-guide
  - raw-xai-grok-guide
---

# 工作域 Playbook：产品设计与原型验证

## 核心结论

- **先反问、再画原型**：用 Antigravity 的 `/grill-me` 在写 PRD 前把模糊需求中的交互死角、异常状态与用户成本逼出来。
- **真实槽点取代想象需求**：用 Grok 检索过去数月真实用户在 X/社区对竞品的具体抱怨，作为差异化切入点。
- **可点击原型先于长篇 PRD**：用 Antigravity 生成可交互 HTML 原型（或 `generative_ui`）并通过 Browser 亲手点击走查核心路径。

## 三阶段产品闭环

1. **需求压力测试（Antigravity `/grill-me`）**：
   - 围绕目标用户、触发时机、冷启动体验、失败恢复与权限边界连续反问，收口成清晰的功能范围与 Non-goals。
2. **竞品吐槽与用户痛点校准（Grok）**：
   - 检索真实用户对同类产品“最常放弃的原因、付费犹豫点与高频抱怨”，修正设计假设。
3. **交互原型 + 结构化 PRD（Antigravity + `generative_ui` / Browser）**：
   - 先落地单文件可交互原型验证信息架构与状态流转，再同步定稿包含异常分支和埋点指标的 PRD Artifact。

## 反模式与避坑

- 跳过异常态（空状态、加载超时、权限拒绝）直接产出静态美观截图。
- 只凭个人主观喜好做需求，不验证真实目标用户是否真的存在该高频痛点。
