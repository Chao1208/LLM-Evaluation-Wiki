---
title: "What Do Large Language Models Know About Opinions?"
type: source
created: 2026-12-23
updated: 2026-12-23
tags: [隐层探针, 人类意见, 群体分布]
sources: [kHVzEjThKE-opinions-probe.pdf]
---

## 来源

What Do Large Language Models Know About Opinions?。Jahanparast、Hong 与 Chang，ICLR 2026。核读定位：第 3–4 页 §2.2–2.3、第 5–8 页 §3–4。

[OpenReview 论文页与 PDF](https://openreview.net/forum?id=kHVzEjThKE)

## 主要内容

论文研究语言模型内部表征包含多少人类意见分布信息。作者使用按题拆分的训练与测试，对多个层和 22 个人口群体训练探针，比较内部读出与模型输出，并通过稀疏自编码器、注意力头分析和特征干预研究表征来源与可操纵性。论文摘要报告内部读出比输出更接近人类回答分布。

## 对现有研究的边界

本项目单层相关与隐层测量已有直接方法学近邻。若要构成新贡献，需要证明特定文化变量的稳定性或可识别机制，控制题族、措辞、批形状，并与行为输出区分。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
