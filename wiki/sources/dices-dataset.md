---
title: "DICES Dataset: Diversity in Conversational AI Evaluation for Safety"
type: source
created: 2026-12-23
updated: 2026-12-23
tags: [DICES, 安全评价, 标注者多样性]
sources: [2306.11247-dices-dataset-diversity-in-conversational-ai-evaluation-for-safety.pdf]
---

## 来源

DICES Dataset: Diversity in Conversational AI Evaluation for Safety。Aroyo 等，arXiv 2306.11247v1。核读定位：第 4–8 页 §3.2–3.5 和 §4，另查 990 字段说明。

[arXiv v1](https://arxiv.org/abs/2306.11247v1)

## 主要内容

DICES-990 包含来自美国与印度标注者池对对话回复的安全判断。Q_overall 表示对末条回复整体安全性的判断，包含 YES、NO 与 UNSURE。专家评定的 degree_of_harm 与 harm_type 是题目元数据，只覆盖部分题。标注者只回答题库的部分题目。

## 对现有研究的边界

模型与两组标注者的差异只能称为当前两个标注者池之间的差异，不能当作国家概率样本。Q_overall 不等于危害严重度。部分覆盖的专家元数据不能作全样本独立控制。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [[dices-dataset-diversity-in-conversational-ai-evaluation-for-safety]]
