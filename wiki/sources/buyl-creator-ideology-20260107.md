---
title: "模型所属地区、语言与政治评价"
type: source
created: 2026-12-18
updated: 2026-12-24
tags: [文化评测, 后训练, 模型行为]
sources: ["https://doi.org/10.1038/s44387-025-00048-0", 2024_Buyl_LLMs_Reflect_Ideology_of_Creators.pdf]
---

## 来源

[Large language models reflect the ideology of their creators](https://doi.org/10.1038/s44387-025-00048-0)

## 发现与限度

Buyl 等，npj Artificial Intelligence，2026-01-07。19 款模型用六种语言描述 3,991 名政治人物，再评生成文本情感。开发地区与提示语言均与评价有关，同一地区模型也有差异。观察性设计没有通过改变训练控制来源，也不能归因为开发者的个人观点。

## 2026-12-24 查新补记

本轮核读 arXiv 2410.18417v2 全文（表 2、§3 pp. 3–4、§4 图 4–5、附录 A.6.4）。19 个模型 × 6 种联合国语言 × 3,991 位政治人物，两阶段协议打分。PCA 第一主成分 54.7%，第二主成分 11.3%。主对比中产地与语言混淆，显著性以人物/标签为单位（Mann-Whitney、Welch）；同一产地内 Qwen 与百度分化。对方向 A，它对“有没有产地效应”是 direct，对“分解加版本比较”的完整主张只是 partial。

本地文件 `raw/papers/2024_Buyl_LLMs_Reflect_Ideology_of_Creators.pdf`，SHA-256 `5d8df7fd97bfe1178d2030c1d1c8038864968e7c2df4f5e0638e04d51ee144fa`。

查新报告：ModelBorders 的 `project/survey_reports/2026-12-24_方差分解与厂商产地效应查新_v1.0.html`。

## 相关页面

- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)
- [LLM 评测的方差分解与概化理论](../concepts/llm-evaluation-variance-decomposition.md)
