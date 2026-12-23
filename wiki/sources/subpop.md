---
title: "Language Model Fine-Tuning on Scaled Survey Data for Predicting Distributions of Public Opinions"
type: source
created: 2026-12-23
updated: 2026-12-23
tags: [调查模拟, 人口群体, 分布对齐]
sources: [2025.acl-long.1028-subpop.pdf]
---

## 来源

Language Model Fine-Tuning on Scaled Survey Data for Predicting Distributions of Public Opinions。Suh 等，ACL 2025，2025.acl-long.1028。核读定位：第 4–5、8–9 页，§3.2–3.3、§4.3 和图 4。

[ACL Anthology](https://aclanthology.org/2025.acl-long.1028/)

## 主要内容

SubPOP 以调查回答分布为目标训练语言模型，文中使用 3,229 道 ATP 题训练和 133 道 GSS 题分析。作者固定一种目标群体，再把提示中的人群属性改为其他群体，使用 Wasserstein 距离比较预测与各组人类分布，进一步检查人群之间的距离结构。论文直接讨论训练后表现是否只是一般总体改善。

## 对现有研究的边界

与本项目有关的是群体提示条件和人群间距离矩阵已经进入方法比较。项目的多地 LoRA 使用不同地区标签训练，不等于 SubPOP 的提示矩阵。要主张地区特异增量，需要把题目均值基线、错配标签和提示基线放在一起比较。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)
