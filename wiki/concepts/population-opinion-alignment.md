---
title: "群体观点分布对齐与测量"
type: concept
created: 2026-12-23
updated: 2026-12-24
tags: [调查模拟, 人口群体, 分布对齐, 测量有效性]
sources: [2025.acl-long.1028-subpop.pdf, 2025.naacl-long.2-distributional-alignment.pdf, 2026.findings-acl.457-distribution-shift-alignment.pdf, 2026.acl-long.1583-distributional-supervision.pdf, 2026.acl-long.498-valid-survey-simulations.pdf, 2603.19002-radius.pdf, kHVzEjThKE-opinions-probe.pdf, 2024.acl-long.816-political-compass.pdf, 2306.11247-dices-dataset-diversity-in-conversational-ai-evaluation-for-safety.pdf, 2024.emnlp-main.511-annotation-alignment.pdf, 2025.findings-acl.1136-demographic-confounders.pdf, 2026.findings-eacl.107-demo-safetybench.pdf]
---

## 核心问题

大语言模型对人类调查的“对齐”包含多个不同目标。模型可以预测一个总体的答案选项分布，可以预测不同人口群体之间的差异，可以在特定提示下模拟某一目标群体，也可以改善真实调查的总体估计。它们需要不同的人类参照、输出形式和留出单位。一个平均分布距离不能代替群体差异检验。

## 常见评估层次

| 目标 | 典型观察量 | 主要边界 |
|---|---|---|
| 单群体答案分布 | 每题概率向量与人类比例的距离 | 总体均值相近不说明群体差异被保留 |
| 跨群体差异 | 群体提示条件下的分布变化、群体间距离矩阵 | 同一题、提示词与人群标签需对应；题目类型和难度会混杂 |
| 调查总体推断 | 合成响应、估计偏差、有效样本量或校正后估计 | 生成回答与使用人类回答校正总体目标不同 |
| 内部意见读出 | 分层探针、对人口群体的预测和干预 | 探针能读出信息不等于自然输出会表达，也不自动识别文化来源 |
| 测量敏感性 | 题面、选项、问序、语言和输出约束变化 | 条件差异不能单独证明文化或人口心理差异 |

## 方法脉络

SubPOP 以调查监督训练模型，并用改变提示中群体属性后的人群分布距离矩阵检查群体特异性。Distributional Alignment Benchmark 系统比较总变差距离、模型输出方式和人类估计基线。Distribution Shift Alignment 将背景变化的分布差异纳入训练约束。监督回归工作按题划分训练和测试以改进选项概率分布。有限人类数据研究进一步区分问卷模拟与总体估计修正。

隐层意见探针研究多个层、多个人口群体，并以稀疏自编码器和特征干预连接表示与行为。政治量表研究显示，题面表达、回答约束和输出格式会改变模型结果。安全评价工作也需要区分与群体平均标签的一致、预测群体分歧，以及评价规则本身对人口属性的敏感程度。

## 识别与稳健性要求

1. 明确人类参照来自人口总体、在线标注者池还是便利样本。标注者池不能直接被称作国家概率样本。
2. 固定目标量，并报告题目、模型和人群的统计单位。把模型、题目复本和标注者分半当作独立重复会夸大证据。
3. 与共同答案轮廓基线、提示基线和人口标签错配基线比较。整体相似度不是人口特异信息的充分证据。
4. 测试题目选择、文本难度、类别构成、语言、问序和输出格式。发现依赖这些因素时应收窄解释。
5. 训练后按题目族、独立调查或独立人类样本留出。报告预先指定的主要效应和停止门槛。
6. 区分概率分布、单点回答、固定层预测和真实总体估计，不能把一种读出自动外推到另一种。

## 项目复审中的例子

DICES 主分析以两组标注者对末条回答的 Q_overall 安全判断为参照。原线性偏相关出现正值，但只控制线性人类均值无法排除非线性共同题目特征。令无群体次序信息的模型量为均值平方时，同一指标得到更高正值，因此原指标不能单独证明模型利用了群体差异。项目把这个结果归档为指标审计，不把数学反例写成一般方法贡献。

六地监督实验学习的是地区均分差的软标签。其同题拟合、地区分布误差与跨问卷结果必须分开解释。训练调查和外部问卷虽有部分地区重叠，但不是完整的独立人口迁移检验。英爱隐层方向在措辞、缺答和批形状下敏感，钟制实验显示语言和答案形式有交互影响。以上都说明测量稳定性是先决条件，未合成一个统一的文化主张。

## 相关页面

- [文化偏好与后训练](cultural-preferences-post-training.md)
- [DICES 数据集](../sources/dices-dataset.md)
- [SubPOP](../sources/subpop.md)
- [分布对齐基准](../sources/distributional-alignment.md)
- [人口差异与标注混杂](../sources/demographic-alignment-confounders.md)
- [隐层观点探针](../sources/opinions-probe.md)
- [问卷格式与政治量表](../sources/spinning-arrow.md)
- [文化对齐结论的识别审计与负对照](cultural-alignment-identification-audit.md)：五类负对照的先例与已发表结论的复核清单
- [LLM 评测的方差分解与概化理论](llm-evaluation-variance-decomposition.md)
