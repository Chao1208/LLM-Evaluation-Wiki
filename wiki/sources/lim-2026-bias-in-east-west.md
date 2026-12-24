---
title: "Bias in the East, Bias in the West: A Bilingual Analysis of LLM Political Bias on U.S.- and China-Related Issues"
type: source
created: 2026-12-24
updated: 2026-12-24
tags: [厂商产地, 提示语言, 伪重复]
sources: ["2026_Lim_Bias_in_the_East_Bias_in_the_West.pdf"]
---

## 来源

Bias in the East, Bias in the West: A Bilingual Analysis of LLM Political Bias on U.S.- and China-Related Issues。Lim & Röttger，Findings of EACL 2026，pp. 2301–2326。

[原文链接](https://aclanthology.org/2026.findings-eacl.122.pdf)

本轮查新阅读深度：全文（§2.2、§3 表 1–2、图 3）。

本地文件 `raw/papers/2026_Lim_Bias_in_the_East_Bias_in_the_West.pdf`，SHA-256 `6ff23e15acffcf2767828c33e6b91f0621c88236ebb46921b05326aaa15ea3a1`。

## 主要内容

GPT-4o-mini、Llama-3.3、DeepSeek-V3、Qwen-3 共 4 个模型，60 个美/中议题，36,000 个提示，中/英。在回答层做卡方检验和 JSD。产地与语言都显著，总体上语言更强；美国治理议题以产地为主，涉华议题以语言为主。

## 与 ModelBorders 的关系

2 对 2 的模型比较却在回答层推断，属伪重复，可列为方向 C 的审计候选。

相关度：direct（直接相关）。数字转录自ModelBorders 的 `project/survey_reports/2026-12-24_方差分解与厂商产地效应查新_v1.0.html`；ModelBorders 的 `project/survey_reports/2026-12-24_文化对齐结论识别审计查新_v1.0.html`，未在本页重新核对原文。

## 相关页面

- [LLM 评测的方差分解与概化理论](../concepts/llm-evaluation-variance-decomposition.md)
- [文化对齐结论的识别审计与负对照](../concepts/cultural-alignment-identification-audit.md)
- [Pan & Xu 2026：Political censorship in large language models originating from China](pan-2026-political-censorship-china-llms.md)
- [Political Compass or Spinning Arrow? Towards More Meaningful Evaluations for Values and Opinions in Large Language Models](spinning-arrow.md)
