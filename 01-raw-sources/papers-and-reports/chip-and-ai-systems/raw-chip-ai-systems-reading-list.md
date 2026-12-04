---
id: raw-chip-ai-systems-reading-list
title: AI 芯片架构与算子系统核心论文元数据卡
layer: raw-sources
doc_type: raw-source
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - paper-learning
  - scientific-research
tools:
  - antigravity
  - claude-code
  - codex
models:
  - gemini
  - gpt-and-codex
tags:
  - papers
  - ai-chips
  - microarchitecture
  - kernels
summary: 整理 Roofline 性能建模、IO 感知算子（FlashAttention）、NPU/TPU 脉动阵列微架构与大模型推理系统（PagedAttention）的公开论文元数据卡。
source_url: https://arxiv.org/
publisher: ACM / IEEE / arXiv
fetched_at: 2026-12-04
content_sha256: pointer-card
license_note: Metadata and public arXiv/DOI pointers only; full papers remain copyright of their respective authors/publishers.
---

# AI 芯片架构与算子系统核心论文元数据卡

> 只读声明：本文件仅存放公开文献元数据与核心瓶颈建模公式指针，芯片与算法科研流程见 [[playbook-scientific-research|科学研究 Playbook]]。

## 核心结论

- **Roofline 与算术强度**：现代 AI 芯片设计的首要约束往往不是峰值 FLOPS，而是 HBM/片上 SRAM 带宽与 KV-Cache 访存受限（Memory-bound）区间的转化。
- **软硬协同（Hardware-Algorithm Co-design）**：从 FlashAttention 到 FP8/FP4 量化与 Speculative Decoding，算法设计必须显式对齐片上 SRAM 容量、Tensor Core Tile 尺寸与片间互联拓扑。

## 代表性论文元数据卡

| 方向 | 代表论文 | 公开检索指针 | 核心硬件/系统洞察 |
| :--- | :--- | :--- | :--- |
| 性能建模基石 | *Roofline: An Insightful Visual Performance Model for Multicore Architectures* | `https://dl.acm.org/doi/10.1145/1498765.1498785` | 用算术强度（FLOPs/Byte）界定 Compute-bound 与 Memory-bound 边界 |
| TPU 微架构 | *In-Datacenter Performance Analysis of a Tensor Processing Unit* | `https://arxiv.org/abs/1704.04760` | 剖析 2D 脉动阵列、片上统一缓冲区与确定性执行对推理延迟的意义 |
| IO 感知算子 | *FlashAttention: Fast and Memory-Efficient Exact Attention with IO-Awareness* | `https://arxiv.org/abs/2205.14135` | 通过 Tiling 与 Online Softmax 将注意力中间矩阵留在片上 SRAM，大幅减少 HBM 读写 |
| LLM 推理内存系统 | *Efficient Memory Management for Large Language Model Serving with PagedAttention* (vLLM) | `https://arxiv.org/abs/2309.06180` | 借鉴操作系统虚拟内存分页机制消除 KV-Cache 外部碎片 |
| 高效硬件编译与量化 | *AWQ / SmoothQuant / Triton* 相关公开文献 | `https://arxiv.org/abs/2306.00978` | 面向 INT4/FP8 硬件乘加单元的激活异常值迁移与权重量化校准 |
