---
title: "009 Hui–Walter 空地：多总体识别机制未用于 LLM judge 面板（位置说明 + 要填的两块空白）"
type: analysis
created: 2026-08-29
updated: 2026-08-29
tags: [Hui-Walter, 多总体识别, 无gold识别性, judge面板, 条件独立, 空白填补, 无标签诊断, 研究纪律]
sources: [raw/papers/1303.3257.pdf, raw/papers/1510.05830.pdf, raw/papers/1903.05844.pdf, raw/papers/2604.18547.pdf, raw/papers/2601.22336.pdf, raw/papers/2603.00039.pdf, raw/papers/2608.08002.pdf, raw/papers/2605.29800-nine-judges-two-effective-votes.pdf, raw/papers/dendukuri-joseph-2001-bayesian-conditional-dependence-multiple-diagnostic-tests.pdf]
---

# 009 Hui–Walter 空地：位置说明与要填的两块空白

> **本页的目标是填一块空白，不是解决 judge 依赖问题。**
>
> 这个区别决定了整页的标尺：**成功的交付物是「一次干净的测量 + 一个诚实的裁定」，
> 不是「一个能用的方法」。** 负面结果同样填空白——
> 「把多总体识别机制用在 LLM judge 面板上，结果是 X，原因是 Y」本身就是没人报过的东西。
>
> 依 [研究纪律](../../CLAUDE.md) 第 1 条，本页**仍不写任何立论主张**（数值验算先于文字，
> 而本页尚未做任何验算）。降低的是**主张的野心**，不是验算的要求。

## 1. 空地的确切位置

**不是**「没人建模 judge 之间的依赖」——那已经很拥挤（见
[标注噪声与流水线质量](../concepts/annotation-noise-and-pipeline-quality.md) 簇 1/4，
以及本轮摄取的七篇）。空地在**买识别力的方式**上：

| 买识别力的方式 | 代表工作 | 付什么代价 |
|---|---|---|
| **对依赖结构做假设** | [Parisi 2014](../sources/1303.3257-parisi-spectral-meta-learner.md)（条件独立⇒秩一）、[Jaffe 2016](../sources/1510.05830-jaffe-dependent-classifiers.md)、[Varma 2019](../sources/1903.05844-learning-dependency-structures-weak-supervision.md)（稀疏+低秩）、[FUSE 2026](../sources/2604.18547-fuse-ensembling-verifiers-zero-labels.md)（TCI）、[Ising 2026](../sources/2601.22336-dependence-aware-label-aggregation-ising.md)（pairwise 耦合）、[CARE 2026](../sources/2603.00039-care-confounder-aware-aggregation.md)（混杂低秩） | 假设本身不可从数据判定方向；多数需要源数很多 |
| **用先验率的外生变化买识别力** | **Hui & Walter 1980**（2 检测器 × 2 总体 = 6 方程 6 未知，无 gold 点识别） | 要求 Se/Sp 跨总体恒定 + 总体内条件独立 |

**空地 = 第二行从未被用在 LLM judge 面板上。** 七篇里没有一篇用「跨分层的 prevalence 变化」
作为识别力来源；它们全部把识别力压在依赖结构的形状假设上。
而 Hui–Walter 机制在流行病学 / 诊断检验文献里是标准工具（本 Wiki
[007](007-audit-allocation-playbook.md) §已引 Hui & Walter, *Biometrics* 36(2):167–171, 1980）。

**为什么这个差别是实质的**：前者要求「judge 之间的相关有某种形状」，
后者要求「judge 的 Se/Sp 在不同难度层上稳定，而各层通过率不同」。
后者是**关于设计的假设**，不是关于相关结构的假设——它换了一个完全不同的可信度问题。

### 1.1 有一条定理说明为什么恰好只有这两支

[2608.08002 的 **Proposition 4**](../sources/2608.08002-evaluator-ensembles-covariance-geometry.md#二proposition-4identification-limitp4)（p.4）：
对任意零均值 $h$，把它从真质量挪到误差（$q+h$、$\mathbf e - h\mathbf 1$），
**观测分数不变、judge 间分歧也不变**，只有 ensemble 均值的误差变。

> ⇒ **judge 的分数与其分歧，无法识别响应依赖的共模误差，
> 除非引入外部锚点或结构假设。**

这比本 Wiki 既有的裁定（「弱相关不是可用的数学假设」）更精确：
**问题不在相关有多弱，而在共模那一维根本不在 judge 内部信息里。**

**Prop 4 同时把出路穷举了**：外部锚点，或结构假设。于是：

| 出路 | 状态 |
|---|---|
| 结构假设 | **已被六篇穷尽探索**（上表第一行） |
| 外部锚点 | 有零星工作（CARE 的 human-anchor、2608.08002 的双锚点 Corollary 10） |
| **用设计（跨层 prevalence 变化）提供结构** | **空白** |

**⇒ 本页要填的就是第三行。** 它不与 Prop 4 冲突——它是 Prop 4 允许的一种结构假设，
只是来源从「相关矩阵的形状」换成了「分层设计」。

## 2. ⚠ 最重要的自我约束：我们已经拒过它一次

**在写任何"机会"之前必须先摆这个。**
[008 QMP 落到真实交付数据](008-qmp-on-delivery-data.md) §F11 已在真实交付数据上试过 Hui–Walter，
结论是**拒**：

| npop | G² | df | p |
|---|---|---|---|
| 3 | 4.45 | 2 | 0.108（拟合） |
| **4** | **14.91** | 4 | **0.0049** |
| 5 | 13.43 | 6 | 0.037 |

**条件独立在高分辨率下被拒**；且 npop=3 的解里审核 **Sp = 1.0000 是边界解**（红旗）；
**换一次分层就换一组 Se/Sp**。008 已把 F11 的全部 Se/Sp 点估计列入
[禁引清单](008-qmp-on-delivery-data.md#8)（本页因此**不复述那些点估计值**，只引 GOF 与边界解这两条否证证据）。

三点必须记住：

1. **npop=3 拟合、npop=4 被拒**这个模式本身就是坏消息：df=2 时拟合可能只是自由度不够，
   一旦有检验力就拒。**"能拟合"不等于"假设成立"**。
2. 那次是**人类标注员 + 审核员**的两通道设定，**不是 judge 面板**。
   所以 F11 否掉的是「HW 在那份数据上的应用」，**不等于**「HW 机制在 judge 面板上必然失败」。
3. 它把举证责任反转了，但**只反转"它能用"这一侧**：
   声称 HW 在 judge 面板上给出可用的估计，需要证据；
   而**去测一遍并报出结果**不需要——那正是本页要填的空白，负面读数照样是内容。

## 3. 三问筛（研究纪律第 3 条）

对 HW 机制在 judge 面板上的两条承重假设逐条过筛：

| 承重假设 | 被测量还是被假设？ | 违背是变宽还是失效？ | 违背能否从我们会采集的数据里检出？ |
|---|---|---|---|
| **层内 judge 条件独立** | **被假设** | **失效**（不是变保守） | **能** ⇒ 见下 |
| **Se/Sp 跨层恒定** | **被假设** | **失效** | **部分能**（npop≥3 有 df 可做 GOF） |

**"失效"这一列的依据**（本轮摄取新增的硬证据）：

- [Ising 2026](../sources/2601.22336-dependence-aware-label-aggregation-ising.md) **Theorem 1**：
  存在情形使 CI 预测器**塌回先验、完全忽略数据**，风险恒为 $\min\{\pi,1-\pi\}$；
  **Theorem 2** 进一步给出「每个 judge 都优于随机、CI 仍在正类常数比例上出错」的例子。
  Appendix B 的三-annotator 例子里，CI 后验**以近乎确定性预测相反标签**，即使每个人的边缘都建对了。
  ⇒ 违背条件独立**不是变保守，是可以任意错**。这与本 Wiki 既有裁定一致
  （[006](006-final-verdict-stop.md)、[标注噪声页](../concepts/annotation-noise-and-pipeline-quality.md) 簇 4：
  **「弱相关」不是一个可用的数学假设**）。
- [Parisi 2014](../sources/1303.3257-parisi-spectral-meta-learner.md) Theorem 1 + Fig. S5：
  一个占比 **20–25%** 的 cartel 就足以让谱方法崩溃；M=9 时**2 个 judge 就是 22.2%**。

**"能检出"这一列是本轮摄取带来的唯一实质进展。**
在读这七篇之前，我们只有「条件独立被拒」的 GOF；现在多了三个**无标签、可计算**的诊断：

| 诊断 | 来源 | 性质 |
|---|---|---|
| $\hat S(\boldsymbol\tau)$ = TCI 违背的经验度量（Prop 2.4） | [FUSE](../sources/2604.18547-fuse-ensembling-verifiers-zero-labels.md) | **单向证伪**：值大 ⇒ 条件独立不成立；值小**推不出**成立 |
| 扣除 label 不确定性后的**残余相关** | [Ising §5](../sources/2601.22336-dependence-aware-label-aggregation-ising.md) | 论文自己建议但**没做** |
| CI vs Ising/factor 模型在 holdout item 上的**伪似然比较** | [Ising §5](../sources/2601.22336-dependence-aware-label-aggregation-ising.md) | 同上 |
| $\lambda_1/\sum\lambda$ 秩一诊断 | [Parisi](../sources/1303.3257-parisi-spectral-meta-learner.md) Table S3 | **不可用**——LASTFM 上与条件独立结论互相矛盾 |

**三问筛结论：不命中「失效 + 不可检」，因此不硬停。**
但两条承重假设都是「失效」，所以**可检性必须先跑，且必须在立论之前跑**。
这正是纪律第 6 条要求的「kill test 与立论并行采集」。

## 4. 要填的空白，与填它需要的测量

有**两块**空白，成本差一个数量级。**先填便宜的那块，它本身独立成立，且是另一块的前置。**

### 空白 A（便宜，且独立成立）：这些诊断从没有人在 judge 面板上报过

2026 年这三篇各自给出了无标签诊断，但**都没有把诊断本身作为结果报出来**：

| 诊断 | 出处 | 原文的状态 |
|---|---|---|
| $\hat S(\boldsymbol\tau)$ = TCI 违背度量（Prop 2.4） | [FUSE](../sources/2604.18547-fuse-ensembling-verifiers-zero-labels.md) | 只当**内部优化目标**用，**从未作为面板诊断值报出** |
| 扣除 label 不确定性后的**残余相关** | [Ising §5](../sources/2601.22336-dependence-aware-label-aggregation-ising.md) | **论文自己建议，明确没做** |
| CI vs Ising/factor 在 holdout item 上的**伪似然比较** | [Ising §5](../sources/2601.22336-dependence-aware-label-aggregation-ising.md) | 同上 |
| leading factor 是否真对应质量 | [CARE E.8](../sources/2603.00039-care-confounder-aware-aggregation.md) | 做了，但用 **test set**，footnote 自称 "optimistic"、非可部署规则 |

**⇒ 「在一个真实 judge 面板上，把这四个量算出来并报出来」本身就是没人填过的空白。**
它不需要新方法、不需要新数据采集、不需要 HW，且**无论数值是什么都有内容**：
诊断说条件独立还站得住 → 那是关于 LLM judge 面板的一个正面事实；
说站不住 → 那是 Ising §5 那个建议第一次被执行的结果。

这块空白的交付物是**一张诊断表**，不是一个方法。

### 空白 B（贵）：用设计买识别力从没在 judge 面板上试过

即 §1.1 表格第三行。填它需要下面三级测量。
**这里的「判读」不是「停或不停」，而是「报什么」**——
每一级的任何结果都是可交付的内容，负面结果同样填空白。

### Level 0：分层的 prevalence 变化到底存不存在

HW 的识别力**完全来自跨层通过率差异**。若各层通过率相近，方程组接近奇异，
点识别在数值上不存在（这也是 008 F11 出现 Sp=1.0000 边界解的可能来源之一）。

- **量**：按 case 类型 / 维度 / 难度分层后各层的 good 率谱宽。
- **读数与判读**：
  - 谱宽 **< 0.15** 或最小层 **< 50 样本** ⇒ **报「judge 面板上没有可买的识别力」**，
    B 支到此为止，**这就是 B 的结论**，不再往下走。
  - 谱宽足够 ⇒ 进 Level 1。
- 对照：008 已实测**交付数据的评分层 p 谱宽 4.83x**，说明分层差异在那份数据里存在，
  但那是标注评分层，**judge 维度上的谱宽尚未测**。

### Level 1：条件独立的可检性（= 空白 A 的那张表，在此复用）

- **量**：空白 A 的四个诊断，在原始分数与自适应二值化后各算一次；外加分层 GOF（npop=3/4/5，同 008 F11 口径）。
- **读数与判读**：
  - GOF 在 npop≥4 被拒（p<0.01）**且**残余相关存在 |ρ| > 0.3 的对
    ⇒ **HW 点识别不成立**，转 Level 2 的部分识别版本。
  - $\hat S$ 需先在**已知条件独立的合成数据**上定标，否则绝对值不可解释
    （原文只给"大值证伪"，没给阈值）。**没定标就不许引用这个数。**
- ⚠ **不得把 $\hat S$ 小当成条件独立成立的证据**——Prop 2.4 是单向的。

### Level 2：CI 被拒之后，退到部分识别

换成**允许条件依赖的版本**：**Dendukuri & Joseph 2001**
（Bayesian，多检测器条件依赖；本地已有 PDF
`raw/papers/dendukuri-joseph-2001-bayesian-conditional-dependence-multiple-diagnostic-tests.pdf`，
**尚未建 source 页**）。代价是从点识别退到**部分识别 / 需要先验**。

⚠ 这与本 Wiki 既有裁定（[006](006-final-verdict-stop.md)：CRT 证明任意相关下 identified set → [0,1]）
**直接冲突**，所以 Level 2 的第一件事是**算出 identified set 的宽度**，而不是拟合模型。

- **读数与判读**：宽度 > 0.20 ⇒ **报「在本项目的分层与 judge 数下，该机制给不出可用的界」**。
  这同样是可交付内容——它把 006 的一般性结论落到一个具体设定上。

### Level 3（仅在 0/1/2 都给出正面读数时才做）

与 [Ising](../sources/2601.22336-dependence-aware-label-aggregation-ising.md) 做**同一 observable 上的对照**
（纪律第 4 条：竞品划界在 observable 层用计算完成，不在 prose 层用 estimand 对比完成）。
问题形式：**给定同一份 judge 投票矩阵，HW-多总体的 identified set 与 Ising 的
是不是同一个集合。** 若相同 ⇒ 报「无增量」。

## 5. 读数 → 报什么（不是「停或不停」）

| 读数 | 交付内容 |
|---|---|
| 分层通过率谱宽 < 0.15 或最小层 < 50 | 「judge 面板上没有可买的识别力」——B 支的结论 |
| npop≥4 GOF 被拒 **且** 残余相关 \|ρ\|>0.3 | 「点识别不成立」+ Ising §5 建议的首次执行结果 |
| identified set 宽度 > 0.20 | 「该机制在本设定下给不出可用界」——把 006 落到具体设定 |
| identified set 与 Ising 相同 | 「无增量」 |
| $\hat S$ 未在合成数据上定标 | **禁引该数字**（这一条是禁引，不是读数） |

**唯一真正的硬停**：没有验算就写立论（纪律第 1 条）。其余全是可报内容。

## 6. 本页当前状态与下一步

**空白的存在性**：已确认。七篇均不用 prevalence 变化买识别力；
四个诊断均未被作为面板结果报出；
[2605.29800](../sources/2605.29800-nine-judges-two-effective-votes.md) 也未引 Parisi / Jaffe / Varma / Hui–Walter。

**先验**：偏负——008 F11 已在真实交付数据上拒过一次，006 已证任意相关下界会退化到 [0,1]。
**但这不影响填空白**：负面读数照样是没人报过的内容。

**下一步（按成本排序）**：

1. **空白 A 的诊断表**——最便宜，独立成立，且是 B 的前置。**先做这个。**
2. **Level 0**——只测分层通过率谱宽。若不过，B 支就地收束成一句结论。
3. 其余按 Level 1→2→3。

⚠ **在 1 与 2 出数之前，本页不得升级为任何形式的立论大纲。**

## 相关页面

- [008 QMP/USP 落到真实交付数据](008-qmp-on-delivery-data.md) — §F11 是本页最重要的负面先例
- [007 审计分配 playbook](007-audit-allocation-playbook.md) — Hui–Walter 的既有引用位置
- [006 最终裁定：停](006-final-verdict-stop.md) — 研究纪律来源；CRT 的 [0,1] 结论
- [标注噪声与标注流水线质量](../concepts/annotation-noise-and-pipeline-quality.md) — 簇 1/3/4
- [LLM-as-Judge](../concepts/llm-as-judge.md) — §误差相关性
- 本轮摄取七篇：[Parisi](../sources/1303.3257-parisi-spectral-meta-learner.md)、[Jaffe](../sources/1510.05830-jaffe-dependent-classifiers.md)、[Varma](../sources/1903.05844-learning-dependency-structures-weak-supervision.md)、[FUSE](../sources/2604.18547-fuse-ensembling-verifiers-zero-labels.md)、[Ising](../sources/2601.22336-dependence-aware-label-aggregation-ising.md)、[CARE](../sources/2603.00039-care-confounder-aware-aggregation.md)、[协方差几何](../sources/2608.08002-evaluator-ensembles-covariance-geometry.md)
