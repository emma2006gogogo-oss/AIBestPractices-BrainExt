---
id: template-research-agents-md
title: 项目配置模板：科学研究与芯片/算法实验（AGENTS.md）
layer: reusable-assets
doc_type: project-config
status: proven
confidence: high
last_verified: 2026-12-04
domains:
  - scientific-research
  - data-analysis
tools:
  - antigravity
  - claude-code
  - codex
tags:
  - template
  - scientific-research
  - reproducibility
summary: 面向芯片微架构、算子优化与 AI 算法实验仓库的 AGENTS.md 模板，强调随机种子固定、基线对照与严禁编造实验指标。
derived_from:
  - raw-chip-ai-systems-reading-list
---

# 项目配置模板：科学研究与芯片/算法实验

## 核心结论

- **可复现性与零造假是科研仓库的生命线**：显式规定固定 Seed、配置落盘、不得篡改基线脚本与真实上报失败/NaN 结果。

## 可复用 `AGENTS.md` 模板

```markdown
# AGENTS.md (Scientific Research & Chip/AI Experiments)

## 1. Experiment & Verification Commands
- Unit & Numerical Equivalence Check: `<e.g., pytest tests/test_numerical.py>`
- Baseline Benchmark / Profiler: `<e.g., python scripts/bench.py --config configs/baseline.yaml>`

## 2. Tool Workflow
- **Google Antigravity**: Literature synthesis (`Scientific Literature`), `/boost` hypothesis stress-testing, `/goal` long-horizon runs, multimodal Spec/waveform review.
- **Claude Code**: Primary implementation of custom kernels (Triton/CUDA), RTL testbenches, and training/eval pipelines.
- **Codex**: Automated ablation matrix runs and adversarial verification.

## 3. Scientific Integrity Rules
- NEVER fabricate, extrapolate, or mentally estimate latency, throughput, PPA, or accuracy numbers. Only report metrics captured from actual stdout/logs.
- Pin random seeds and save exact config + git commit hash with every experiment artifact.
- Report failed, diverged, or NaN ablation runs explicitly; never silently drop outliers.
```
