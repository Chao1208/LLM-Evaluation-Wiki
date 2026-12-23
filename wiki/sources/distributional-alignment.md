---
title: "Benchmarking Distributional Alignment of Large Language Models"
type: source
created: 2026-12-23
updated: 2026-12-23
tags: [调查模拟, 概率分布, 人类基线]
sources: [2025.naacl-long.2-distributional-alignment.pdf]
---

## 来源

Benchmarking Distributional Alignment of Large Language Models。Meister 等，NAACL 2025，2025.naacl-long.2。核读定位：第 2 页式 1、第 3–5 页和第 7 页。

[ACL Anthology](https://aclanthology.org/2025.naacl-long.2/)

## 主要内容

这项基准逐题比较模型选择概率与人类响应分布，并以总变差距离汇总。作者分别考察下一词元对数概率、采样回答和直接生成概率分布等输出形式，也设人类估计基线。其目标是调查回应分布是否对齐，平均距离不直接回答哪一地区信息带来了增益。

## 对现有研究的边界

本项目共同轮廓与地区偏离的拆分可以补充“整体有多近”的常见问题，但只有在独立题和人类来源中证明地区标签的额外信息才构成更强发现。距离指标本身已有系统基准。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)
