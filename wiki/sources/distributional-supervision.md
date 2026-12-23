---
title: "Improving the Distributional Alignment of LLMs using Supervision"
type: source
created: 2026-12-23
updated: 2026-12-23
tags: [监督校准, 调查分布, 按题留出]
sources: [2026.acl-long.1583-distributional-supervision.pdf]
---

## 来源

Improving the Distributional Alignment of LLMs using Supervision。Kambhatla 等，ACL 2026，2026.acl-long.1583。核读定位：第 3–4 页 §3.1、§3.6 和第 6–8 页 §5–6。

[ACL Anthology](https://aclanthology.org/2026.acl-long.1583/)

## 主要内容

该研究使用监督回归校准模型的问卷选项概率，并按题划分训练、验证和测试。实验涵盖多个数据集和模型，报告监督量以及不同人口群体上的分布变化。它把模型适配后的跨题表现放入评测，而不只报告训练题拟合。

## 对现有研究的边界

本项目六地监督剂量与题量控制需要和校准方法、地区提示及强同答基线比较。单凭已见题标签适配器的拟合不能说明分布对齐的新增价值。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)
