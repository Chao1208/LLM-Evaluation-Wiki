---
title: "Annotation alignment: Comparing LLM and human annotations of conversational safety"
type: source
created: 2026-12-23
updated: 2026-12-24
tags: [DICES, 安全标注, 群体差异]
sources: [2024.emnlp-main.511-annotation-alignment.pdf]
---

## 来源

Annotation alignment: Comparing LLM and human annotations of conversational safety。Movva 等，EMNLP 2024，2024.emnlp-main.511。核读定位：第 2 页 §2、第 4 页 RQ3、第 8–9 页附录 A。

[ACL Anthology](https://aclanthology.org/2024.emnlp-main.511/)

## 主要内容

论文分析大语言模型与人类安全标注的一致性，区分模型与平均评分的对齐，以及显式预测不同群体如何判断安全性的任务。DICES-990 被用于提示研究，主评测使用 DICES-350；群体比较的若干结果并未显示清楚相关。

## 对现有研究的边界

DICES 群体判断与显式群体比较提示已有直接研究。本项目默认不指明国家的输出关联问题不同，但不能把“用 DICES 研究群体分歧”本身作为新颖性。

## 2026-12-24 查新补记

方向 C 查新只读摘要：DICES 上 GPT-4 与平均评分的相关 r=0.59，高于中位标注者的 0.51。它是 DICES 上已发表的群体对齐结论，也是 m² 共同结构对照的天然审计对象；按方向 C 冻结规则符合全部 4 条，但按 S2 引用（45）被截在第 13 位。红队建议方向 C 必须引用。

查新报告：ModelBorders 的 `project/survey_reports/2026-12-23_文化对齐结论识别审计查新_v1.0.html`。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [[dices-dataset-diversity-in-conversational-ai-evaluation-for-safety]]
- [文化对齐结论的识别审计与负对照](../concepts/cultural-alignment-identification-audit.md)
