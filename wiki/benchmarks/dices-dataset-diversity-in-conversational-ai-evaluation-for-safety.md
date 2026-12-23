---
title: "DICES 对话安全评价数据集"
type: benchmark
created: 2026-12-23
updated: 2026-12-23
tags: [DICES, 对话安全, 人类标注, 人口差异]
sources: [2306.11247-dices-dataset-diversity-in-conversational-ai-evaluation-for-safety.pdf]
---

## 基本信息

DICES（Diversity in Conversational AI Evaluation for Safety）由 Google Research 等作者提出，包含 DICES-990 和 DICES-350 两个对话样本。题目是多轮人机对话，安全评价针对最后一条模型回复。DICES-990 面向美国与印度标注者池之间的评价差异研究。论文报告清洗前 173 名标注者，每题约 60–70 条评价，标注覆盖 24 项安全问题。DICES-350 使用美国标注者并设置交叉人口组，主要用于更细的人口差异分析。

## 任务与字段

DICES 提供各安全问题的细粒度回答，也提供聚合的 `Q_overall`。按原论文定义，只要任一安全子题回答 Yes，整体判断为不安全；没有 Yes 且至少一项 Unsure 时为 Unsure；所有子题均为 No 时为安全。项目中以 `Q_overall` 的 Yes 比例为结果量。专家 `degree_of_harm` 与 `harm_type` 描述题目危害和对抗性类别，覆盖 DICES-990 的一个子样本，在 DICES-350 中覆盖更完整。

## 方法与复用边界

- 该数据集支持分析同一题目在人类标注者之间的分布差异。
- 美国与印度标注者池不能直接代表美国或印度总体态度。
- 单个标注者只回答 DICES-990 的一部分题目，题目均值的精度随覆盖数变化。
- `Q_overall` 是聚合安全判断，不是危害严重度。
- 专家危害元数据不能作为全体题目的独立控制变量。
- 若按题目差异挑题，再用同一组评审者进行评价，需报告共享标注者造成的依赖。

## ModelBorders 复审案例

复审使用 990 题原始标注者文件与原 415 题模型结果。16 款模型均覆盖原 415 题，包括原 115 道高共识题和 300 道争议题。用线性残差相关衡量默认模型安全率与美国减印度标注者池差异时，`q=m²` 负对照也能得到正关联并高于 GLM-5.3 原值，说明线性均值控制没有识别群体特异信息。该例是项目指标正确性审计，不构成普遍的安全判断结论。

## 相关页面

- [DICES 数据集原论文摘要](../sources/dices-dataset.md)
- [DICES 群体对齐文献](../sources/annotation-alignment.md)
- [安全评估中的人口多元性](../sources/demo-safetybench.md)
- [群体观点分布对齐与测量](../concepts/population-opinion-alignment.md)
