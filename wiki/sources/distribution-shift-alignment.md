---
title: "Distribution Shift Alignment Helps LLMs Simulate Survey Response Distributions"
type: source
created: 2026-12-23
updated: 2026-12-23
tags: [调查模拟, 分布迁移, 群体差异监督]
sources: [2026.findings-acl.457-distribution-shift-alignment.pdf]
---

## 来源

Distribution Shift Alignment Helps LLMs Simulate Survey Response Distributions。Huang 等，Findings of ACL 2026，2026.findings-acl.457。核读定位：第 3–4 页 §2.2–2.4、第 5–6 页表 1–2。

[ACL Anthology](https://aclanthology.org/2026.findings-acl.457/)

## 主要内容

论文提出 Distribution Shift Alignment。第一阶段学习给定背景组合下的回答分布，第二阶段对改变某一人口属性所导致的分位数变化施加跨组合约束。论文将既有样本上的分布增强和生成新响应分布视为不同任务。

## 对现有研究的边界

按不同背景人群间的变化设计训练目标已有近期先例，因而仅把人口标签用于监督不够形成新方法。该文的背景变量和共享变化假设需与各地调查题目是否评价不同对象分别核查。

## 相关页面

- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)
