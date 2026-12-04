---
id: playbook-research-and-writing
title: 工作域 Playbook：深度调研与高质量长文写作
layer: curated-knowledge
doc_type: domain-playbook
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - research-and-writing
tools:
  - antigravity
  - grok
  - notebooklm
models:
  - gemini
  - claude
  - grok
tags:
  - playbook
  - research-and-writing
  - long-context
  - anti-slop
summary: 以 Google Antigravity 超长上下文为全局统合与成文中枢，协同 Grok 实时情报、01-raw-sources 权威报告与去 AI 腔精修流完成高质量深度输出。
derived_from:
  - raw-google-antigravity-and-gemini-guide
  - raw-xai-grok-guide
implements:
  - template-writing-agents-md
  - prompt-de-ai-slop-editor
  - checklist-public-publish-gate
---

# 工作域 Playbook：深度调研与高质量长文写作

## 核心结论

- **Google Antigravity 超长上下文主场**：在深度行业/技术调研写作中，**Google Antigravity 凭借百万级超长上下文**作为核心统合与成文中枢——一次原生装入数十份权威一手报告、学术论文与调研笔记，彻底避免传统 RAG 切块导致的论据割裂与细节丢失。
- **多源互补**：**Grok** 补充实时动态与正反方一线争议；**NotebookLM** 可辅助前期海量资料的带引用聚类与主题问答；重要报告指针沉淀进 `01-raw-sources/`。
- **逻辑先于文采，去 AI 腔收尾**：先用 `/boost` 在长上下文中提炼共识/冲突矩阵与结构化大纲，在 Artifacts 中内嵌 Mermaid 图表与 KaTeX 公式成稿，最后必跑 [[prompt-de-ai-slop-editor|去 AI 腔精修提示词]]。

## 四步深度写作流水线

1. **情报采集与一手归档（Grok + `01-raw-sources` + 可选 NotebookLM）**：
   - Grok 捕捉最新行业争议与一线实践者声音；权威白皮书、官方报告与核心论文元数据沉淀为结构化材料。
2. **超长上下文全局统合（Google Antigravity + Gemini）**：
   - 将全量原始材料直接装载进 Antigravity 会话，开启 `/boost` 执行跨文档事实对齐，输出：
     - 核心事实清单（每条标明原始出处与日期）；
     - 跨信源冲突点矩阵；
     - 论证主线大纲（明确每节要回答的核心问题与支撑证据）。
3. **Artifact 结构化起草与可视化**：
   - 分节撰写并在 Artifact 中嵌入 Mermaid 架构/演进图、对比表与定量数据（禁止无出处的模糊形容词），学术引用可配合 `citation-checker` 复核。
4. **红队审稿与去 AI 腔精修**：
   - 删除“总而言之/值得注意的是/不仅如此/赋能抓手”等空洞模板套话（详见 [[prompt-de-ai-slop-editor|去 AI 腔精修]]），公开发布前走一遍 [[checklist-public-publish-gate|公开发布门禁清单]]。

## 反模式与避坑

- 未先对齐核心论点与一手证据表，就直接让模型“写一篇 5000 字深度研报”（必然堆砌正确废话与编造数据）。
- 使用传统小切片 RAG 撰写深度对比综述，导致同一概念在不同报告中的前提条件丢失。
