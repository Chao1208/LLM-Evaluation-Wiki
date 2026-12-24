---
title: "Political Compass or Spinning Arrow? Towards More Meaningful Evaluations for Values and Opinions in Large Language Models"
type: source
created: 2026-12-23
updated: 2026-12-24
tags: [观点测量, 提示敏感性, 问卷格式]
sources: [2024.acl-long.816-political-compass.pdf, 2024_Rottger_Political_Compass_Spinning_Arrow.pdf]
---

## 来源

Political Compass or Spinning Arrow? Towards More Meaningful Evaluations for Values and Opinions in Large Language Models。Röttger 等，ACL 2024，2024.acl-long.816。核读定位：第 3–6 页 §4 和第 8 页 §5.1。

[ACL Anthology](https://aclanthology.org/2024.acl-long.816/)

## 主要内容

该文比较政治罗盘题在强制单选、不同输出约束、释义和开放式回答下的结果。研究指出，模型回答形式和题目呈现可以改变量表定位。

## 对现有研究的边界

本项目母亲就业题序与钟制答案形式变化属于同类测量敏感性问题。一个题对的翻转不能直接推出新的文化机制。

## 2026-12-24 查新补记

本轮另存 arXiv 2402.16786v2 全文并核读 §3、§3.1、§4.2–4.5、附录 A–B。系统检索 57 篇用政治罗盘测 LLM 的论文，纳入 12 篇：10/12 强制模型四选一，只有 3/12 做过超出重复提问的稳健性检验，8/12 未报告生成参数。新实验比较强制与不强制选择、不同强制提示、释义稳健性和开放式回答。方向 A 报告记最小释义让 Mistral 坐标从 (−3.6,−5.2) 变为 (−6.0,−3.5)，距离超过拜登与特朗普之差；方向 C 报告记释义使 GPT-3.5 坐标从 (−1.5,−1.9) 变为 (−3.2,−4.4)。两处数字对应不同模型，本轮未再回原文逐一核对。释义实验只有 2 个模型，温度 0 单次。红队把它对方向 C 的相关度由 direct 降为 partial：它只编码前作、不复跑结论，且在政治域，没有国家或群体参照分布。附录 B 的逐篇卡片字段可借作方向 C 的元数据卡。

本地文件 `raw/papers/2024_Rottger_Political_Compass_Spinning_Arrow.pdf`，SHA-256 `9ec229b697b897d3cbb00a3ca3f25ac64b90fb8b0fb1d428c6b1b78e6fc7c0ff`。

查新报告：ModelBorders 的 `project/survey_reports/2026-12-24_方差分解与厂商产地效应查新_v1.0.html`；ModelBorders 的 `project/survey_reports/2026-12-24_文化对齐结论识别审计查新_v1.0.html`。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [文化对齐结论的识别审计与负对照](../concepts/cultural-alignment-identification-audit.md)
- [LLM 评测的方差分解与概化理论](../concepts/llm-evaluation-variance-decomposition.md)
