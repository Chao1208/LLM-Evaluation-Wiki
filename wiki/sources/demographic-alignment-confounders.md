---
title: "Robustness and Confounders in the Demographic Alignment of LLMs with Human Perceptions of Offensiveness"
type: source
created: 2026-12-23
updated: 2026-12-24
tags: [人口对齐, 标注敏感性, 混杂因素]
sources: [2025.findings-acl.1136-demographic-confounders.pdf, 2025_Alipour_Robustness_Confounders_Demographic_Alignment.pdf]
---

## 来源

Robustness and Confounders in the Demographic Alignment of LLMs with Human Perceptions of Offensiveness。Alipour 等，Findings of ACL 2025，2025.findings-acl.1136。核读定位：第 4–5 页 §4.5 和第 6–7 页 §5.3。

[ACL Anthology](https://aclanthology.org/2025.findings-acl.1136/)

## 主要内容

论文在多个冒犯性语言数据集上考察人口属性与模型对人类判断的对齐，并分析题目难度、个人标注敏感性和群体内一致性等因素。其结果提醒读者，模型与某组平均标签的接近不一定只由模型掌握了该组观点解释。

## 对现有研究的边界

这是 DICES 分析中总体题目难度、非线性均值结构与标注过程竞争解释的直接近邻。它不能确定本项目某一反例的因果来源，也不能据此把项目自己的复算结果归到文献。

## 2026-12-24 查新补记

本轮另存 arXiv 2411.08977v2 全文并核读 §1–3.5、表 2–3。5 个冒犯性数据集，在人口属性回归中加入文档难度（相对均匀分布的负 KL）、标注者敏感度和组内一致性作混杂变量，用自助法比较相关差。加入混杂后伪 R² 由 0.015 升到 0.213，难度系数 −1.747（表 2 p. 7）。表 3 p. 8 明确与 Sun 2023、NLPositionality 的已发表结论不一致。对方向 C：它是多数据集对照已发表群体对齐结论的先例，但用回归调整而非负对照，没有冻结入选规则，也没有用 DICES 或 CREHate。红队上调了它的重要性。

本地文件 `raw/papers/2025_Alipour_Robustness_Confounders_Demographic_Alignment.pdf`，SHA-256 `9e74e20539d68e2e6026ddbbabaa5d2335e3b83d91138e99a16cfa8c26c588b7`。

查新报告：ModelBorders 的 `project/survey_reports/2026-12-23_文化对齐结论识别审计查新_v1.0.html`。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [[dices-dataset-diversity-in-conversational-ai-evaluation-for-safety]]
- [文化对齐结论的识别审计与负对照](../concepts/cultural-alignment-identification-audit.md)
