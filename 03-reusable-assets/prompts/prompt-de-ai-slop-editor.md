---
id: prompt-de-ai-slop-editor
title: 元提示词：深度长文去 AI 腔精修编辑器
layer: reusable-assets
doc_type: prompt
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - research-and-writing
  - product-design
tools:
  - antigravity
  - claude-code
models:
  - claude
  - gemini
tags:
  - prompt
  - writing
  - editing
summary: 清除长篇调研报告与技术文章中的空洞模板套话、伪平衡排比与无证据形容词，提升信息密度与可读性。
---

# 元提示词：深度长文去 AI 腔精修编辑器

## 核心结论

- 删除空心连接词与“正确但无信息量”的对称排比，保留硬核数据、一线反例与清晰立场。

## 可直接复制使用的 Prompt

```text
请担任苛刻的主编，在不改变任何事实数据与引用出处的前提下，对以下长文草稿进行“去 AI 腔”重写精修：

精修规则：
1. 彻底删除空洞过渡套话（如“值得注意的是”“总而言之”“不仅如此”“赋能”“抓手”“是一把双刃剑”“在当今飞速发展的时代”）。
2. 把抽象形容词（“大幅提升”“显著改善”）替换为原文中真实存在的具体数值、比例或条件边界；若原稿无数据支撑，则标注 `[待补一手数据]`。
3. 打破机械的三段式排比和每段必带“一方面……另一方面……”的八股句式，长短句交替，直给核心判断。
4. 只保留能推动论证前进的句子，允许删减 20%~30% 冗余铺垫。
```
