---
title: "两阶段标注噪声建模立论查证（thesis-verification）"
type: analysis
created: 2026-08-07
updated: 2026-08-12
tags: [标注噪声, 两阶段流水线, 可识别性, 众包质检, verification-bias, LLM-as-Judge, 立论查证, ICML-2027]
sources: [dawid-skene-1979-observer-error-rates-em.pdf, hcomp2013-baba-kashima-statistical-quality-estimation-crowdsourcing.pdf, lu-joseph-2010-bayesian-verification-reference-standard-bias.pdf, dendukuri-joseph-2001-bayesian-conditional-dependence-multiple-diagnostic-tests.pdf, 2607.15455-design-based-supervised-learning-noisy-human-labels.pdf, 2606.15031-partial-identification-from-llm-prompts.pdf, 2603.00039-care-confounder-aware-aggregation.pdf, 2601.22336-dependence-aware-label-aggregation-ising.pdf, 2605.29800-nine-judges-two-effective-votes.pdf, 2502.04313-great-models-think-alike.pdf, pvldb2015-argonaut-macrotask-crowdsourcing-complex-data-processing.pdf, 1605.04481-anchoring-and-agreement-in-syntactic-annotations.pdf, aij2013-turkontrol-pomdp-control-crowdsourcing-workflows.pdf, jmlr2016-spectral-methods-meet-em-optimal-crowdsourcing.pdf, 2503.05965-validating-llm-judge-rating-indeterminacy.pdf, 2405.19707-genvideo-demamba-ai-generated-video-detection.pdf]
---

# 两阶段标注噪声建模立论查证

> 撰写者：调研 Agent（workflow: thesis-verification）
> 时间：2026-08-07 16:35
>
> 增补：调研 Agent，2026-08-10 13:19（北京时间）——第六节补三条付费墙论文的「核实结果」（Tai & Zhou / Sato & Miyazawa / Hansen et al.），并更新第七节落盘清单与未知量清单。

本页记录一轮完整的立论查证（thesis verification）：对「两阶段标注流水线噪声建模 v0.1」这一论文立论做六维度文献查证、三路先验工作猎手、三视角对抗评审，并收录首席裁定全文。**结论是需换方向**——v0.1 作为「无 gold 标注流水线可识别性理论」论文已经死了，但项目资源足以支撑另一条能过的路线。

## 一、研究问题与立论 v0.1（简述）

**研究场景**：真实工业标注流水线是「标注 → 抽检质检」的两阶段串行结构。设潜真值 $Y$、第一阶段标注结果 $A$、第二阶段质检结论 $Q$、抽检指示 $R$、LLM 辅助通道 $Z$、样本特征 $x$。

**v0.1 认定的三项结构缺陷**：

| 缺陷 | v0.1 表述 | 声称后果 |
|---|---|---|
| (a) 有向锚定 | 质检员看得到标注结果 $A$，是串行而非并行 | Dawid-Skene 的条件独立性假设失效 |
| (b) 抽检非随机 | 抽检哪些样本依赖标注结果 | 非随机缺失（MNAR） |
| (c) 全链条无 gold | 没有任何一层可信真值 | 可识别性无从建立 |

**v0.1 的四项声称贡献**：

1. **形式化**：首次把「标注→质检」两阶段流水线形式化为带有向依赖的潜真值噪声模型。
2. **可识别性**：给出无 gold label 条件下的可识别性边界，以「有向排除性约束」为识别杠杆。
3. **LLM 第三通道**：利用近乎无限的 LLM token 引入第三条「弱相关」通道，恢复识别力。
4. **实证**：在真实流水线（caption 质量判断 + 合成视频真伪）上验证。

**任务背景**：目标会议 ICML 2027（推断截止约 2027 年 1 月下旬）。可用资源：大量非专家（本科毕业生级）人力、近乎无限 LLM token、两条真实业务标注线。

## 二、六个维度的文献查证结论

### 维度 1：两阶段/串行标注流水线的既有形式化

**结论：贡献 1 被完整覆盖，不能作为独立贡献计数。** 跨 5 个社区、36 年时间跨度均有对应工作，最致命的一篇恰在项目自认的盲区（众包系统方向）。

| 标题 | 年份 | 会议/期刊 | ID | 关键假设 | 与我们的差异 |
|---|---|---|---|---|---|
| Statistical Quality Estimation for General Crowdsourcing Tasks | 2013 | KDD（HCOMP 有 WiP 摘要版） | 10.1145/2487575.2487600 | 两阶段 creation+review 无监督潜变量模型；review 覆盖完整；**审阅者看产物而非看 $A$**，故给定质量条件独立 | 唯一干净差异：其潜变量是 IRT 阈值下的连续质量标量而非类别真值；无抽检选择机制；不建模有向锚定 |
| Maximum Likelihood Estimation of Observer Error-Rates Using the EM Algorithm | 1979 | Applied Statistics（JRSS-C） | JSTOR 2346806 | 并行多标注者、给定真值条件独立 | 原文第 2 节已自我批评存在 intervening variables，条件独立只是「为了能估出错误率而目前必需」 |
| A Bayesian approach to simultaneously adjusting for verification and reference standard bias | 2010 | Statistics in Medicine | 10.1002/sim.4018 | 同时处理核验偏差与参考标准不完美；依赖项恰是「初检与参考检验之间」 | 我们的 (a)(b)(c) 三项在同一模型里已被覆盖；二值下与我们的参数化观测等价 |
| Detection Controlled Estimation（附核电站违规研究） | 1989/1990 | J. Law & Economics 等 | 10.1086/467205 | 无 gold 的串行两阶段潜变量模型（检测受控） | 计量经济学侧同构模型，比我们早 36 年 |
| POMDP-based control of workflows for crowdsourcing（TurKontrol） | 2013 | Artificial Intelligence | AIJ 2013 | 迭代改进-投票工作流，显式建模 review 决策 | 面向控制/调度而非识别，但形式化不缺 |
| Interval estimation for a proportion using a double-sampling scheme with two fallible classifiers | 2017 | SMMR | 10.1177/0962280216681599 | 两个 fallible 分类器的双抽样，明确给出「有/无条件独立」两套推断 | 直接对应我们的两阶段+抽检结构 |
| Quantifying and Adjusting for Verification Bias ... Conditional Reference Standards | 2026 | preprint | rs-9483308/v1 | check-the-negatives 抽检，带条件相关参数 | 抽检依赖第一阶段结果这件事已被建模 |
| Design-Based Supervised Learning with Noisy Human Labels（PA-DSL） | 2026 | arXiv | 2607.15455 | 自动标注/审计/裁定三层；容许人类编码者间任意相关；抽检概率**由前瞻性设计已知** | 我们是回顾式、抽检规则未记录；且其 Assumption 3 要求裁定者正确 |
| Data Programming: Creating Large Training Sets, Quickly | 2016 | NeurIPS | 1605.07723 | 标注函数间 fixing/reinforcing 有向依赖 | 有向依赖建模在弱监督侧已有 |
| Argonaut: Macrotask Crowdsourcing for Complex Data Processing | 2015 | PVLDB | vol8/p1642 | 两层 review hierarchy + TaskGrader | §4.4 已写明按可疑度选样偏向高错误分、不能用于无偏估计，并给出「30% 复核预算里留 5% 随机抽检」解法 |
| Quality control mechanisms for crowdsourcing: peer review, arbitration, & expertise at FamilySearch indexing | 2013 | CSCW | 10.1145/2441776.2441848 | 仲裁者看到双方结果 | 该有向机制是否被形式化尚未确证（见未知量） |

### 维度 2：通道间依赖建模与条件独立性放松

**结论：放松条件独立是一条完整活跃支线，v0.1 的「主流只建模单阶段并行冗余标注」表述过于粗糙。** 但既有依赖建模几乎全部是**无向的**（共享潜因子或对称协方差），且都把第二通道覆盖当作已知设计或随机缺失——这是唯一还剩的缝隙。

| 标题 | 年份 | 会议 | ID | 关键假设 | 与我们的差异 |
|---|---|---|---|---|---|
| Bayesian Classifier Combination（DBCC） | 2012 | AISTATS | v22/kim12 | 分类器间依赖用共享潜结构建模 | 无向 |
| Unsupervised Ensemble Learning with Dependent Classifiers | 2015 | arXiv/AISTATS | 1510.05830 | 条件依赖用潜因子分解 | 无向；要求精确条件独立于潜因子 |
| Exploiting Worker Correlation for Label Aggregation（EBCC） | 2019 | ICML | v97/li19i | 工作者相关性用子类型建模 | 无向；且已批评参数量随人数平方增长 |
| Dependence-Aware Label Aggregation for LLM-as-a-Judge via Ising Models | 2026 | arXiv | 2601.22336 | Ising 对称耦合建模 judge 间依赖 | 对称=无向 |
| CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation | 2026 | arXiv | 2603.00039 | 共享混淆变量下的聚合与识别 | 无向；已占「无 gold 可识别性」话语 |
| Bayesian Approaches to Modeling the Conditional Dependence Between Multiple Diagnostic Tests | 2001 | Biostatistics | Dendukuri & Joseph | 条件协方差 $\{cov_p, cov_n\}$ 参数化 | 二值下与我们的有向参数化同维、观测等价 |
| Anchoring and Agreement in Syntactic Annotations | 2016 | EMNLP | 1605.04481 | 预标注造成锚定，一致率虚高 | 锚定是 NLP 常识而非新洞见 |
| （反向证据）Mikulová et al. | 2022 | LREC | — | 预标注未显著损害质量 | 结论方向相反，效应量必须自测 |
| Identifiability of Models for Multiple Diagnostic Testing in the Absence of a Gold Standard | 2009 | Biometrics | Jones et al. | 引 Goodman 1974 | **明确否掉「自由度 ≥ 参数个数 ⇒ 可识别」** |
| （负面结果）Albert & Dodd | 2004 | Biometrics | — | 通道少时似然无法区分依赖结构 | 有向 vs 无向在纯观测下不可辨别 |

### 维度 3：核验偏差 / 选择性标注 / 无 gold 可识别性

**结论：贡献 2 双重死亡——既被占，又在技术上拿不到。**

被占：Tai & Zhou（AoAS 2025）在同一篇里做了非可忽略核验偏差 + 参考标准精度未知（不需先验）+ 第三通道作 IV + 可识别半参模型 + 一致性与渐近正态性。

拿不到：核对 R1 的关键论断成立——二值下 $P(A|Y)$ 的 2 个参数加 $P(Q|Y,A)$ 的 4 个参数恰好等于 $P(A,Q|Y)$ 的 6 个自由度，与 Lu 2010 的 $\{Se_1, Sp_1, Se_2, Sp_2, cov_p, cov_n\}$ 同维、观测等价。**「有向排除性约束」不对可观测分布施加任何限制**，有向性是语义/因果解释，不是识别杠杆。

| 标题 | 年份 | 会议/期刊 | ID | 关键假设 | 与我们的差异 |
|---|---|---|---|---|---|
| Simultaneous adjustment of nonignorable verification bias and imperfect gold standard bias（Alzheimer 应用） | 2025 | Annals of Applied Statistics | 10.1214/25-AOAS2081 | 非可忽略核验 + 参考标准精度未知 + 外生 IV 识别 | (i) 第二阶段不观测第一阶段结果 (ii) 二值+低维协变量 (iii) IV 外生且本身不测量潜状态 |
| Partial Identification from LLM Prompts（CRT） | 2026 | arXiv | 2606.15031 | 误差任意相关时 prevalence 识别集为 $[0,1]$ | 理论天花板：识别力只能来自外部校准 |
| Assessment of Diagnostic Tests When Disease Verification is Subject to Selection Bias（Begg-Greenes） | 1983 | Biometrics | JSTOR 2530820 | MAR 核验 + 已知/可估倾向 | 若我们的抽检是 MAR，Begg-Greenes/IPW 配 Lu 2010 已够用，setting 塌陷 |
| Identification, Doubly Robust Estimation ... Nonignorable Missing Data With a Shadow Variable | 2015 | arXiv | 1509.02556 | shadow variable 识别 MNAR | 要求精确条件独立 |
| Identification and estimation of nonlinear models with misclassification error using instrumental variables | 2008 | J. Econometrics | 10.1016/j.jeconom.2007.12.001 | IV 识别误分类模型 | Hu 2008，理论层已占 |
| From Biased Selective Labels to Pseudo-Labels: An EM Framework | 2024 | arXiv | 2406.18865 | 选择性标注下 EM 伪标签 | 有决策者层但假设不同 |
| Robust Design and Evaluation of Predictive Algorithms under Unobserved Confounding | 2022 | arXiv | 2212.09844 | 未观测混淆下的部分识别 | 敏感性分析路线 |
| Learning with Selectively Labeled Data from Multiple Decision-makers | 2023 | arXiv | 2306.07566 | 多决策者选择性标注 | 决策者异质性作识别源 |
| Improving estimation of VUS when data are missing not at random | 2019 | arXiv | 1906.08735 | 非可忽略核验 + IV | 同一 IV 家族 |
| Estimation of diagnostic test accuracy without full verification: a review of latent class methods | 2014 | 综述 | PMID 24910172 | LCA 综述 | 说明该领域成熟度 |
| Bayesian analysis of diagnostic test accuracy when disease state is unverified for some subjects | 2011 | Stat. Med. | PMID 21830925 | 部分未核验的贝叶斯 LCA | 同族 |
| Repeated audit controls | 2000 | Statistica Neerlandica | 10.1111/1467-9574.00122 | 重复审计、双检查 fallible 审计员（含 Raats 系列 2003/2005/2006） | 审计学侧同构工作 |
| Quantifying the bias associated with use of discrepant analysis | 1998 | Clinical Chemistry | 10.1093/clinchem/44.1.108 | 只复核不一致样本会引入偏差（Miller/Hadgu/Hawkins 系列争论） | 「按分歧触发复核」的偏差 28 年前已被量化 |

### 维度 4：LLM 作为第三通道的可用性

**结论：贡献 3 三层全部不成立。** 操作层已范式化并 benchmark 化，理论层已被 IV/shadow variable 占满，经验层有实测反证。更根本的是**「弱相关」不是可用的数学假设**：Kruskal/张量与 shadow variable 两条路径都要求精确条件独立，任意 $\varepsilon$ 违背一般就不一致，偏差不自动是 $O(\varepsilon)$。

| 标题 | 年份 | 会议 | ID | 关键假设 | 与我们的差异 |
|---|---|---|---|---|---|
| Nine Judges, Two Effective Votes: Correlated Errors Undermine LLM Evaluation Panels | 2026 | arXiv | 2605.29800 | 实测 $\bar\varphi = 0.391$，Kish $n_{eff} = 2.18$ | 直接反证「无限 token = 更多有效通道」 |
| Great Models Think Alike and this Undermines AI Oversight | 2025 | arXiv | 2502.04313 | CAPA 度量模型间误差相似度 | 同向反证 |
| Language Models in the Loop: Incorporating Prompting into Weak Supervision | 2022 | arXiv | 2205.02318 | prompt 即标注函数 | 操作层已范式化（Smith 2022） |
| Leveraging LLMs for Structure Learning in Prompted Weak Supervision | 2024 | arXiv | 2402.01867 | LLM 学依赖结构 | 操作层已 benchmark 化（Su 2023 线） |
| Using Imperfect Surrogates for Downstream Inference（DSL） | 2023 | arXiv | 2306.04746 | 代理标签 + 已知概率 gold 子样本 | 需要真 gold audit |
| Prediction-Powered Inference with IPW | 2025 | arXiv | 2508.10149 | PPI + 倾向加权 | 需要已知倾向 |
| Best Arm Identification with LLM Judges and Limited Human Audit | 2026 | arXiv | 2601.21471 | LLM judge + 少量人工审计 | 需要 gold audit 层 |
| Fast and Three-rious（FlyingSquid） | 2020 | arXiv | 2002.11955 | 三元组方法，需条件独立三元组 | 精确条件独立要求 |
| Spectral Methods meet EM: A Provably Optimal Algorithm for Crowdsourcing | 2016 | JMLR | 17/14-511 | 条件独立下最优 | 精确条件独立要求 |
| Identifiability of Label Noise Transition Matrix | 2022 | arXiv | 2202.02016 | 转移矩阵可识别性条件 | 界定单通道极限 |

### 维度 5：实证验证路径与 gold 的可获得性

**结论：贡献 4 是唯一能救、救活后是全案主体的一项。** 当前三条验证路径全循环（半合成把待验证假设写进生成器；专家裁定集本身是又一个串行两阶段；下游评测集与训练标签同源）。但**合成视频真伪的真值可由 provenance 免费获得**——GenVideo/GenVidBench 的标签全部来自 provenance，零人工标注。把已知 provenance 的探针双盲混入真实流水线，就得到一个带真 gold 的完整两阶段闭环。「没有 gold label」在这条腿上有相当一部分是自我设定的。

| 标题 | 年份 | 会议 | ID | 关键假设 | 与我们的差异 |
|---|---|---|---|---|---|
| DeMamba: AI-Generated Video Detection on Million-Scale GenVideo Benchmark | 2024 | arXiv | 2405.19707 | 标签全来自 provenance，零人工标注 | 直接给出免费 gold 来源 |
| Beyond Seeing Is Believing: On Crowdsourced Detection of Audiovisual Deepfakes | 2026 | arXiv | 2605.04797 | 众包检测 deepfake 的人类表现 | 提供难度谱与人类基线 |
| Learning Human-Perceived Fakeness in AI-Generated Videos（DeeptraceReward） | 2025 | arXiv | 2509.22646 | 人类感知伪造点标注 | 相关标注协议参考 |
| Active label cleaning for improved dataset quality under resource constraints | 2021 | arXiv | 2109.00574 | 预算约束下主动清洗 | 清洗 vs 识别目标不同 |
| Benchmarking Instance-Dependent Label Noise with Controlled Corruptions（CILN） | 2026 | arXiv | 2606.14965 | instance-dependent 噪声可控注入 | 半合成设计参考，避免自证循环 |
| Analyzing Dataset Annotation Quality Management in the Wild | 2024 | Computational Linguistics | 2024.cl-3.1 | 真实标注质量管理调研 | 说明工业流水线普遍形态 |
| Generalizable Error Modeling for Human Data Annotation | 2024 | **ACM JDIQ**（10.1145/3688394；非 PACMHCI/CSCW） | 2310.05286 | 工业级搜索标注错误建模 | 引用信息 v0.1 记错，投稿前必须更正 |
| On Efficient and Statistical Quality Estimation for Data Annotation | 2024 | arXiv | 2405.11919 | 抽检量的统计效率 | 质量估计而非识别 |
| Position: Early-Stage QA in Annotation Pipelines Is More Cost-Effective Than Late-Stage Validation | 2026 | arXiv | 2605.15714 | 立场论文 | 证明立场/经验论文能收，但概率低 |

### 维度 6：目标 estimand 与目标会议

**结论：~~caption 腿的 estimand 存在性本身可疑~~ caption 腿的 estimand 可识别性可疑（2026-08-12 更正：原文证的是不可识别，非不存在，详见下表）；ICML 2027 时间线只能外推。**

| 标题 | 年份 | 会议 | ID | 关键假设 | 与我们的差异 |
|---|---|---|---|---|---|
| [Validating LLM-as-a-Judge Systems under Rating Indeterminacy](../sources/2503.05965-validating-llm-judge-rating-indeterminacy.md) | 2025 | **NeurIPS 2025** | 2503.05965 | ~~存在 rating indeterminacy 时 $Y^*$ 不是良定义单一潜真值~~ **2026-08-12 已核实更正：原文把响应集分布 $\theta^\star$ 明确设为存在的目标参数（*"is our target parameter"*），证的是 Thm 3.1/C.4 $\theta^\star$ 从强制单选数据不可识别（可识别 ⟺ 任务 fully specified）与 Thm C.7 度量不秩一致；全文无存在性证明（`no single`/`single correct`/`one true` 命中 0 次）** | ~~若 caption 腿属此情形，可识别性定理只是在刻画误设模型的伪真参数~~ **改判：若 caption 腿属此情形，问题是 $\theta^\star$ 不可识别，而不是不存在 —— 这留出设计空间（完全指定任务 / 改引出方式可恢复识别），依据见摘要页** |
| Transparent Human Evaluation for Image Captioning（THumB 1.0） | 2021 | arXiv | 2111.08940 | 分解式人工 caption 评测 | caption 腿协议参考 |
| CapArena: Benchmarking Detailed Image Captioning in the LLM Era | 2025 | arXiv | 2503.12329 | caption 评测 arena | 同上 |
| DOCCI: Descriptions of Connected and Contrasting Images | 2024 | arXiv | 2404.19753 | 高质量 caption 数据集 | 同上 |
| Adversarial NLI（ANLI） | 2019 | arXiv | 1910.14599 | writer-validator 两阶段 benchmark 构建 | 两阶段结构在 benchmark 构建侧已存在 |

## 三、先验工作冲撞：三路猎手的结论与杀死概率

| 猎手 | 主攻线 | 杀死概率 | 核心一击 |
|---|---|---|---|
| 猎手 A | 理论线（统计/计量/诊断） | 78 | Tai-Zhou 2025 已同时解决 (b)+(c)；有向约束在二值下与 Lu 2010 饱和表观测等价，是空杠杆 |
| 猎手 B | 众包/系统线（项目自认盲区） | 78 | Baba & Kashima KDD 2013 图 1 标题即 "two-stage workflow comprising a creation stage and a review stage"，无监督 MAP 联合估计真值与两阶段可靠性，基线直接对 Dawid-Skene |
| 猎手 C | 定位线（新颖性 vs 可验证性） | 82 | 新颖性与可验证性互斥：所有验证路径都需要它试图证明不存在的东西；Argonaut 十一年前已给出「留随机抽检层」的实践解法 |

三路杀死概率 78/78/82，且**致命一击互不重叠**——这是「换方向」而非「补实验」的判据。

### 最危险的三篇先验工作

**一号：Tai & Zhou, Simultaneous adjustment of nonignorable verification bias and imperfect gold standard bias**（AoAS 2025, 10.1214/25-AOAS2081）。杀贡献 2 与贡献 3。

> Tai and Zhou (2025) simultaneously address nonignorable verification and an imperfect reference standard whose accuracy is unknown, achieving identification through an exogenous instrument. Our setting differs in three respects that their identification argument does not cover: (i) their second-stage measurement does not observe the first-stage result, so no directed anchoring channel is modelled; (ii) their model is binary with low-dimensional covariates, whereas our stage-wise error operators are instance-dependent, T₁(x) and T₂(x,A); (iii) their instrument is exogenous and does not itself measure the latent state, whereas our auxiliary channel is simultaneously a noisy measurement and a candidate identification device—a dual role for which no existing result applies. We therefore do not claim a new identification principle; we characterise which process interventions restore identification and at what cost.

注意：必须先取到全文核实它是否允许 index test 与参考标准条件相关。若允许，(i) 也没了，差异线只剩 instance-dependent。

**二号：Baba & Kashima, Statistical Quality Estimation for General Crowdsourcing Tasks**（KDD 2013）。杀贡献 1，且在盲区。

> Baba and Kashima (2013) already model a two-stage creation-and-review crowdsourcing workflow as an unsupervised latent-variable model and jointly estimate artifact quality with both stages' reliability, using Dawid-Skene as a baseline. We do not claim novelty for formalising the two-stage pipeline. Three structural differences matter for identification: their latent variable is a continuous quality scalar with IRT thresholds rather than a categorical truth with class-conditional error operators; review coverage is complete, with no sample-selection mechanism; and their reviewers observe the artifact rather than the first-stage label, so that conditional independence holds given quality—precisely the assumption we set out to break.

第三点是最干净的差异，务必写在最前面。

**三号：Chew & Williams, Design-Based Supervised Learning with Noisy Human Labels**（PA-DSL, arXiv:2607.15455）。占据 ML 侧的 pipeline 形式化与估计器，且与 arXiv:2604.07591 同一团队，抢发风险实在。

> PA-DSL establishes design-valid inference for an automatic-label / audited / adjudicated hierarchy while allowing arbitrary correlation among human coders and non-uniform, disagreement-driven adjudication. Its validity rests on two premises we cannot satisfy: audit and adjudication probabilities must be known by prospective design (the paper explicitly excludes retrospective pipelines with unrecorded selection rules), and Assumption 3 requires adjudicator correctness. Our contribution is complementary rather than incremental: we quantify how much identification is lost when each of those two premises is removed, and which minimal intervention restores it.

硬要求：若最终仍保留任何一层 gold，则相对 PA-DSL 零增量——它自己在 Discussion 已把 imperfect adjudication 列为 natural next step。

### 两个必须同时处理的次级威胁

- **CRT（Chen-Rambachan-Tamer, arXiv:2606.15031）是理论天花板**：误差任意相关时 prevalence 识别集为 $[0,1]$，识别力只能来自外部校准。它与 Tai-Zhou 形成夹击二难——要么承认外生性（落进既有定理），要么不承认（落进不可识别）。出路只能是把「外部校准」实体化为 provenance 探针，而不是声称发现新识别原理。
- **Argonaut（PVLDB 2015 §4.4）是定位杀手**：十一年前就写明按可疑度选出的样本偏向高错误分、不能用于无偏估计，并给出解法（30% 复核预算里留 5% 随机抽检）。审稿人会问「为什么不留随机层」，唯一可辩护的回答是把「留与不留的识别力差」做成论文的定量结论。

## 四、对抗评审：三个审稿人视角的致命问题汇总

| 审稿人 | 视角 | 裁决 | 致命问题 |
|---|---|---|---|
| R1 | 理论严谨性 | reject | 有向排除性约束不对可观测分布施加任何限制：二值下 $P(A|Y)$ 2 参数 + $P(Q|Y,A)$ 4 参数 = $P(A,Q|Y)$ 的 6 自由度，与 Lu 2010 同维观测等价。叠加 Albert & Dodd (2004) 与 Jones et al. (2009)，这条路上没有定理可拿。 |
| R2 | 实证可验证性 | reject | 三条验证路径全部循环：半合成把待验证假设写进生成器；专家裁定集本身是又一个串行两阶段；下游评测集与训练标签同源。验证闭环不存在。 |
| R3 | 定位与实践价值 | reject | 理性实践者读完的最优行动是修流程（加随机抽检层、盲化质检）而非采用估计器。Argonaut 2015 已给出解法，新颖性与可验证性互斥。 |

## 五、首席裁定全文

### 一、立论体检结论

整体判断：**需换方向**。不是措辞问题，不是补实验问题——贡献轴心必须迁移。v0.1 作为一篇「无 gold 标注流水线可识别性理论」论文已经死了：三路猎手给出 78/78/82 的杀死概率，三个红队审稿人一致 reject，且他们的致命一击互不重叠（理论线说杠杆是空的，实证线说验证闭环不存在，定位线说新颖性与可验证性互斥）。但项目本身不必放弃：现有数据与资源足以支撑另一篇能过的论文，只是不是这一篇。

逐条裁定：

| 贡献 | 裁决 | 核心理由 |
|---|---|---|
| 1 形式化 | 被覆盖，删除 | 跨 5 个社区、36 年时间跨度的既有工作 |
| 2 可识别性 | 双重死亡，重写 | 既被占，又在技术上拿不到 |
| 3 LLM 第三通道 | 三层全不成立，降级 | 操作层/理论层/经验层各有致命对照 |
| 4 实证 | 唯一可升级为主贡献 | 但当前设计是自证循环，必须重构 |

贡献 1（形式化）：被覆盖，不能作为独立贡献计数。最致命的是 Baba & Kashima（KDD 2013），它在项目自认的盲区里：图 1 标题就是 "two-stage workflow comprising a creation stage and a review stage"，图 2 是两阶段生成模型，纯无监督 MAP 联合估计真值与两阶段可靠性，基线直接对 Dawid-Skene。外围还有 Lu et al.（Statist. Med. 2010，(a)(b)(c) 同一模型且其依赖项恰是「初检与参考检验之间」）、Feinstein 的 Detection Controlled Estimation（1989/1990，无 gold 的串行两阶段潜变量模型）、Qiu 系列（两个 fallible 分类器的双抽样，明确给出「有/无条件独立假设」两套推断）、Hudak et al.（2026，check-the-negatives 且带条件相关参数）、data programming 的 fixing/reinforcing 依赖、PA-DSL、TurKontrol。没有任何写法能救「首次形式化」。

贡献 2（可识别性）：两条独立的死亡路径，任一成立即足。第一条是被占：Tai & Zhou（AoAS 2025）在同一篇里做了非可忽略核验偏差 + 参考标准精度未知（不需先验）+ 第三通道作 IV + 可识别半参模型 + 一致性与渐近正态性；周边有 Lu 2010、Dendukuri-Joseph 2001、CARE、Liu et al. ICML 2023、Guerdan et al. 2025、Obradović 2024。第二条更致命，是拿不到：我核对了 R1 的关键论断，它成立——二值下 P(A|Y) 的 2 个参数加 P(Q|Y,A) 的 4 个参数恰好等于 P(A,Q|Y) 的 6 个自由度，与 Lu 2010 的 {Se₁,Sp₁,Se₂,Sp₂,covp,covn} 同维、观测等价。也就是说立论押注全部理论新意的那个「有向排除性约束」不对可观测分布施加任何限制，有向性是语义/因果解释，不是识别杠杆。叠加 Albert & Dodd（2004，通道少时似然与常规诊断无法区分依赖结构）与 Jones et al.（2009，否掉自由度充分性论证），这条路上没有定理可拿。

贡献 3（LLM 第三通道）：操作层（Smith 2022、Su 2023 已范式化并 benchmark 化）、理论层（Hu 2008 IV 识别 / Miao shadow variable / Tai-Zhou 的实例化）、经验层（Nine Judges 实测 φ̄=0.391、n_eff 2.18；Great Models Think Alike；CRT 证明误差任意相关时识别集为 [0,1]）三层全部不成立。更根本的是「弱相关」不是可用的数学假设：Kruskal/张量与 shadow variable 两条路径都要求精确条件独立，任意 ε 违背一般就不一致，且偏差不自动是 O(ε)。

贡献 4（实证）：唯一还能救、而且救活后是全案主体的一项。当前三条验证路径全循环（半合成把待验证假设写进生成器；专家裁定集本身是又一个串行两阶段；下游评测集与训练标签同源）。但合成视频真伪的真值可由 provenance 免费获得——GenVideo / GenVidBench 的标签全部来自 provenance，零人工标注。把已知 provenance 的探针双盲混入真实流水线，就得到一个带真 gold 的完整两阶段闭环。「没有 gold label」在这条腿上有相当一部分是自我设定的。

一个必须先回答的存在性问题：若抽检只依赖已观测的（标注标签 A，特征 x），机制就是 MAR，Begg-Greenes/IPW 配 Lu 2010 已经够用，整个 setting 塌陷。这不是修辞问题，是 setting 是否存在的问题，必须在写任何东西之前自查。

### 二、必须修正的事实性错误

1. 「主流噪声标注理论建模的是单阶段、多冗余标注者」。事实描述基本准确但过于粗糙，粗糙到会被读成没读文献。DS 1979 原文第 2 节自己就指出存在 intervening variables、条件独立只是「为了能估出错误率而目前必需」；放松条件独立是一条完整活跃支线（DBCC 2012、Jaffe 2016、Shaham 2016、EBCC 2019、Mazzetto 2021、Ising 2026、CARE 2026）。改写为：已有的通道间依赖建模几乎全部是无向的（共享潜因子或对称协方差），且都把第二通道的覆盖当作已知设计或随机缺失。

2. 「(a) 串行而非并行 ⇒ 条件独立性假设失效」作为新洞见。这是 1979 年原作者的自我批评，也是 NLP 的常识（anchoring / pre-annotation bias，Berzak et al. EMNLP 2016）。改写为已知现象，贡献只能落在「给出可估计的机制与可辨别性检验」。注意 Mikulová et al.（LREC 2022）结论方向相反，效应量必须自测，不能援引一句「锚定使质检失效」。

3. 「(b) 抽检哪些样本依赖标注结果，是非随机缺失（MNAR）」。这是全篇最危险的一处，是定义性错误。依赖已观测的 (A,x) 是 MAR，不是 MNAR。只有抽检者动用了 (A,x) 之外关于真值的信息才是真 MNAR。改写前必须先举证；举证不成就删掉全部 MNAR 表述，把贡献退守到 (a)+(c)。

4. 「没有 gold label」。在合成视频腿上不成立——provenance 就是真值，且可无限生成、难度可控。改写为：caption 质量判断无 gold；合成视频真伪可通过 provenance 探针构造 gold 子集，我们主动利用这一点做校准。

5. 「无 gold label 条件下的可识别性边界」是空白。不成立：Dendukuri-Joseph 2001、Lu 2010、Tai-Zhou 2025、CARE 2026、Liu et al. ICML 2023、Guerdan et al. 2025、Obradović 2024 已占满。

6. 隐含的自由度论证。Jones et al.（Biometrics 2009，引 Goodman 1974）明确否掉「自由度 ≥ 参数个数 ⇒ 可识别」。精确表述是：参数维数大于可观测维数可以证明不可识别，反向不成立。所以 Dendukuri-Joseph 的自由度计数只能被我们当作否定性论证用，不能当正面边界。

7. 「利用近乎无限的 LLM token 引入第三条弱相关通道」。两处错：一是「弱相关」不可用（见上）；二是无限 token 买到的是高度相关的重复，不是有效通道数增长（Nine Judges 的 Kish n_eff 就是这个量）。改写为：LLM 通道的条件独立性/外生性是待检验的经验命题，先测量，再决定是否使用，测不过就退到部分识别界。

8. 「有向依赖是我们的识别杠杆」。在二值下是 Lu 2010 饱和表的重参数化，观测等价。若要保留有向性作为杠杆，必须额外施加可检验的结构（单调性、跨 x 共享的锚定强度参数、或 K≥3 类别下的过度识别约束），并明说这是额外假设而非有向性的推论。

9. 引用错误：Apple 的 error modeling 那篇是 ACM JDIQ（10.1145/3688394），D2 记为 PACMHCI/CSCW，投稿前必须更正。

### 三、最危险的三篇先验工作

一号：Tai & Zhou, Simultaneous adjustment of nonignorable verification bias and imperfect gold standard bias（Annals of Applied Statistics 2025, 10.1214/25-AOAS2081）。杀贡献 2 与贡献 3。
differentiation statement 该这样写：「Tai and Zhou (2025) simultaneously address nonignorable verification and an imperfect reference standard whose accuracy is unknown, achieving identification through an exogenous instrument. Our setting differs in three respects that their identification argument does not cover: (i) their second-stage measurement does not observe the first-stage result, so no directed anchoring channel is modelled; (ii) their model is binary with low-dimensional covariates, whereas our stage-wise error operators are instance-dependent, T₁(x) and T₂(x,A); (iii) their instrument is exogenous and does not itself measure the latent state, whereas our auxiliary channel is simultaneously a noisy measurement and a candidate identification device—a dual role for which no existing result applies. We therefore do not claim a new identification principle; we characterise which process interventions restore identification and at what cost.」注意：必须先取到全文核实它是否允许 index test 与参考标准条件相关。若允许，(i) 也没了，这条差异线就只剩 instance-dependent。

二号：Baba & Kashima, Statistical Quality Estimation for General Crowdsourcing Tasks（KDD 2013）。杀贡献 1，且在盲区。
differentiation statement：「Baba and Kashima (2013) already model a two-stage creation-and-review crowdsourcing workflow as an unsupervised latent-variable model and jointly estimate artifact quality with both stages' reliability, using Dawid-Skene as a baseline. We do not claim novelty for formalising the two-stage pipeline. Three structural differences matter for identification: their latent variable is a continuous quality scalar with IRT thresholds rather than a categorical truth with class-conditional error operators; review coverage is complete, with no sample-selection mechanism; and their reviewers observe the artifact rather than the first-stage label, so that conditional independence holds given quality—precisely the assumption we set out to break.」第三点是最干净的差异，务必写在最前面。

三号：Chew & Williams, Design-Based Supervised Learning with Noisy Human Labels（PA-DSL, arXiv:2607.15455）。占据 ML 侧的 pipeline 形式化与估计器，且与 arXiv:2604.07591 同一团队，抢发风险实在。
differentiation statement：「PA-DSL establishes design-valid inference for an automatic-label / audited / adjudicated hierarchy while allowing arbitrary correlation among human coders and non-uniform, disagreement-driven adjudication. Its validity rests on two premises we cannot satisfy: audit and adjudication probabilities must be known by prospective design (the paper explicitly excludes retrospective pipelines with unrecorded selection rules), and Assumption 3 requires adjudicator correctness. Our contribution is complementary rather than incremental: we quantify how much identification is lost when each of those two premises is removed, and which minimal intervention restores it.」硬要求：若我们最终还是保留任何一层 gold，则相对 PA-DSL 零增量——它自己在 Discussion 已把 imperfect adjudication 列为 natural next step。

两个必须同时处理的次级威胁。CRT（Chen-Rambachan-Tamer, arXiv:2606.15031）是理论天花板：误差任意相关时 prevalence 识别集为 [0,1]，识别力只能来自外部校准。它与 Tai-Zhou 形成夹击二难——要么承认外生性（落进既有定理），要么不承认（落进不可识别）。我们的出路只能是把「外部校准」实体化为 provenance 探针，而不是声称发现了新识别原理。Argonaut（PVLDB 2015 §4.4）是定位杀手：它十一年前就写明按可疑度选出的样本偏向高错误分、不能用于无偏估计，并给出解法（30% 复核预算里留 5% 随机抽检）。审稿人会问「为什么不留随机层」，唯一可辩护的回答是把「留与不留的识别力差」做成论文的定量结论。

### 四、收窄后的立论建议

备选 A（推荐）：设计-识别格点——不同的流程干预各买回多少识别力

一句话主张：标注→质检流水线的三项缺陷（有向锚定、outcome-dependent 抽检、全链条无 gold）在纯回顾式数据上不可分离；我们给出每项缺陷对应的最小充分干预，证明随机化「质检员是否看得到标注结果」是恢复阶段间条件独立的最小干预，并量化每种干预把识别集收窄多少。

核心技术贡献：(1) 识别定理——在随机隐藏 A 的臂上，(A,Q,Z) 恢复给定 Y 的条件独立，DS/Kruskal 识别 π、T₁ 与「未锚定」的 T₂；在可见臂上点识别锚定算子 P(Q|Y,A)；说明 K=2 时模型恰好饱和不可检验、K≥3 时过度识别（这是一个具体的标注 schema 设计建议）。(2) 无任何干预时的 sharp 部分识别集刻画，宽度对抽检倾向下界 inf π 与混淆矩阵条件数的显式依赖。(3) 结构可辨别性——给出可见性随机化下区分「有向 A→Q」与「共享潜难度 D 造成的无向相关」的可观测检验，并诚实说明纯观测下不可辨别，正面点名回应 Albert & Dodd (2004) 与 Jones et al. (2009)。(4) instance-dependent T₁(x)、T₂(x,A) 的参数化与稀疏抽检下的可行性（回应 Li et al. ICML 2019 对参数量随人数平方增长的批评）。

最小可信实验：合成视频腿为主——植入已知 provenance 的真/假探针（对标注者与质检员双盲，覆盖难度谱）+ 质检可见性两臂随机化 + 10% 已知概率随机抽检层，3–5k 条量级；报告 provenance-gold 校准下的偏差与区间覆盖率，逐一对照 majority vote、DS、EBCC、CARE、STABLEVAL、Begg-Greenes/IPW、PA-DSL（估计倾向）、Lu 2010 弱先验贝叶斯 LCA、单 LLM 判定。caption 腿做同样的可见性随机化，但 estimand 先改为 response-set 泛函以回应 Guerdan et al.。半合成必须 instance-dependent，且「锚定强度」与「抽检选择强度」两个旋钮独立可调，跑 misspecification 网格（共享隐因子 / 对称协方差 / LLM-人类误差重叠 0→高 / 难度驱动抽检），报告覆盖率崩塌区如何退化为部分识别界。

最大 reject 风险：「靠随机化买识别就是标准实验设计，理论不新」。反制有三层：一是定理写成负-正配对（无干预不可识别 + 每种干预的识别增量），负面结果本身有价值；二是承认可见性操纵本身不新（Berzak et al. 2016、Mikulová et al. 2022 做过对比，arXiv:2306.07466 提议过 A/B），我们的主张严格限于「它作为恢复条件独立的排除性约束在潜真值模型里的识别作用」；三是承认植入控制样本是众包老做法，我们的主张限于「用 provenance 而非专家标签做无限量、难度可控的外部校准」。次风险：Tai-Zhou 全文若允许阶段间条件相关，(2) 需重新定位。

工作量：7–9 人月。理论 2 个月；前瞻性数据采集 2–3 个月（日历时间不可压缩，需标注团队配合）；实验与基线 2 个月；写作 1 个月。对 2027 年 1 月下旬的推断截止：现在启动，采集必须在 2026 年 11 月前收尾。

推荐理由：它把三个红队的致命一击各自转成论文主体。R1 说有向约束是空的——A 承认，改用随机化提供真正的排除性约束；R2 说验证闭环不存在——A 用 provenance 探针建立闭环；R3 说理性实践者读完的最优行动是修流程而不是用估计器——A 让「修流程能买回多少识别力」成为定理。同时它把项目在 v0.1 里价值为零的两项资源（大量非专家人力、无限 token）转成真实优势：人力用来做前瞻性随机化，token 用来做通道诊断。

备选 B：测量学审计——工业标注流水线里三个从未被测过的量

一句话主张：在真实两阶段流水线上首次测量锚定效应量、抽检倾向对 (A,x) 的可解释比例、以及 LLM 与非专家标注员的误差重叠度，并定量证明 PPI/DSL/weak supervision 的 gold-audit 与已知倾向假设在工业流水线上失效。核心贡献是三个经验量（其中 LLM-人类误差重叠度是文献完全空白）+ 四条外部文献线到 ML 标注流水线的映射表 + 「设计基 vs 回顾式」的识别力代价对照。最小实验与 A 相同的采集，但不需要新定理。最大风险：ICML 主会对纯经验/立场论文不友好（arXiv:2605.15714 证明能收，但概率低），以及「你们公司的流程刚好长这样」的普适性质疑。工作量 4–5 人月。它是 A 的真子集，因此无论最终选 A 还是 B，采集都要先做——建议把 B 当作 A 的 fallback，而不是并行的另一条路。

备选 C：转场，把半参识别定理投 AISTATS/UAI 或应用统计期刊

一句话主张：有向锚定 + 未知 outcome-dependent 抽检 + 全链条无 gold 下的 sharp 部分识别与敏感性分析。最大风险最高：与 Tai-Zhou 正面对撞，R1 的自由度分析说明点识别拿不到，纯部分识别界的宽度由 1/inf π 支配、很可能平凡地宽。工作量 4–6 人月，我估成功率不到三成。只在 A 的定理 (2)(3) 做出来但采集来不及时，作为理论分拆的去处。

### 五、下一步必须先做的三件事

第一，setting 存在性自查（两周内必须出结论，其余一切都在它之后）。用现有历史数据做三件具体的事：(i) 拟合一个从 (A, x) 预测 R 的模型，报告 AUC 与校准曲线。AUC 接近 1 说明抽检基本是已观测量的函数，机制是 MAR 甚至倾向可完全恢复，立即按 MAR 重写并砍掉 (b)；AUC 明显低于 1 说明存在未记录信息，但这只是必要条件，还需论证未记录部分与真值相关而非纯随机。(ii) 报告经验倾向的分布与下分位数，标出 P(R=1|A,x)≈0 的层占多少比例——那些层的第二阶段可靠性任何方法都救不回来，是整个识别论证的作用区。(iii) 出一页数据卡：N、抽检覆盖率、质检翻案率、标注者与质检员人数与人均条数、类别分布、(A,Q,R) 三元交叉表 cell counts。翻案事件若只占百分之几，承载整个识别论证的参数有效样本极小，这一点必须自己先知道。同时并行访谈质检组长与调取工单系统日志，找出任何未写进文档的口头规则。产出：一句明确结论（MNAR 有据 / 疑似 MAR / 不可判），以及对应的 go 或 pivot 决定。

第二，启动前瞻性 pilot（日历时间最长，所以必须与第一件事同时启动，不等结论）。两周内交付协议与 300–500 条的可行性 pilot：合成视频腿，植入已知 provenance 的真/假探针（对标注者与质检员双盲，按生成器与难度分层）+ 质检可见性两臂随机化（选择层与判定层分离，使抽检仍按原规则进行、但判定者不见 A）+ 10% 已知概率随机抽检层，全程保留原始记录与人员 ID。这个 pilot 要验证的是执行可行性（双盲能不能守住、可见性两臂会不会被标注团队串通）而非统计结论。同时确认标注 schema 能否表述为 3 类以上——K=2 时三通道模型恰好饱和、所有关键假设不可检验，K≥3 才有过度识别约束可用。产出：可执行协议 + 锚定效应量的初步点估计 + 双盲失守率。

第三，LLM-人类误差重叠度测量（最便宜，且本身是可独立发表的经验结果）。在 provenance 探针子集上直接测：LLM（多模型 × 多 prompt 变体）与本科毕业生标注员在同一样本上的误差重叠（CAPA、φ、Kish n_eff），并检验难度分层后重叠是否消失；同时报告 prompt 变体之间的 n_eff，用它回答「无限 token 是否等于更多有效通道」。产出：一张表 + 对贡献 3 的 go/no-go。这一量文献里完全空白（Nine Judges 只测 LLM 之间），做出来无论结论如何都有价值；若重叠很高，就在 A 里把 LLM 通道从识别装置降级为诊断量与部分识别界的收窄工具。

### 六、还没查清的关键未知量

Tai & Zhou（AoAS 2025）是否允许 index test 与不完美参考标准在给定真值后条件相关。这是全案唯一的翻盘点：若允许，贡献 2 的最后一角也没了，A 的定理 (2) 必须重新定位。查法：机构订阅或 Project Euclid 购买全文，或直接联系作者索取；同时检索 2026 年引用它的论文里对其假设集的复述。这是优先级最高的一条文献任务，一天内可以有结果。

> **核实结果（2026-08-10，调研 Agent）：不允许——它假设 index test 与不完美参考标准条件独立。**
> 结论等级：**高置信但非全文确证**（全文付费墙 $30，未购买；证据来自 Google Scholar 已索引的全文片段与出版页元数据，不是二手复述）。
> 关键直接证据（Scholar 全文索引返回的原文片段，逐字）：
> - 「Assumption 2 is commonly used in existing literature when solely addressing imperfect gold standard bias (Zhou, Castelluccio and Zhou (2005), Wang and Zhou (2014)).」
> - 「This assumption is plausible when T and S derive information from distinct sources. Due to the complete missingness of D, Assumptions 1 and 2 cannot be empirically validated.」
> - 「To validate Assumption 2, we note that, in our application, PET scans detect amyloid plaques through imaging techniques, while CST assesses cognitive and functional performance, re…」
> - 「Scenario G: In this scenario we analyze the impact of violating Assumption 2. … Thus, T and S are correlated and the correlation coefficient is 0.355. The remaining aspects are consistent with Scenario E.」
> 判读：Assumption 2 是加在 index test $T$（CST）与不完美参考标准 $S$（amyloid PET）之间的条件独立假设——它被归给「只处理 imperfect gold standard bias」的既有文献（Zhou-Castelluccio-Zhou 2005、Wang-Zhou 2014，均属条件独立 LCA 传统），其合理性论证是「$T$ 与 $S$ 取自 distinct sources」（典型的条件独立辩护话术），且模拟里专设 Scenario G 用 $\mathrm{corr}(T,S)=0.355$ 来「违背 Assumption 2」。**能被相关性违背的假设就是条件独立假设。**
> 反向排查（对抗性检索，均为**零命中**，用以排除「其实允许条件相关」）：`"Craft Story 21" "conditionally dependent"`、`"conditional dependence"`（仅命中其他 AD 论文）、`"conditionally independent given D"`、`"copula"`、`"Conditional independence"` 与唯一锚句的合取式检索。即全文中没有任何「放松条件独立 / 条件协方差参数化」的痕迹。
> **对备选 A 的影响：差异线 (i) 成立，A 的定理 (2) 给 go（不必重新定位）。** 但注意两处收窄：(a) 它的 Assumption 1 是「$R \perp S \mid T, X, D$」型的非可忽略核验建模（片段：「the probability of undergoing verification through S is independent of the result of S, conditional on T , X, …」），即抽检可依赖真值 $D$——这一块我们没有增量；(b) 「Assumptions 1 and 2 cannot be empirically validated」是它自己承认的软肋，正是我们「随机化可见性使假设可检验」的攻击面，应写进 differentiation statement。
> 仍未确证的部分：Assumption 2 的完整数学表述（条件集是 $D$ 还是 $(D,X)$）、Theorem 编号与识别论证细节。要闭环需买全文或索取 SUPPA（`10.1214/25-AOAS2081SUPPA`，Project Euclid 对该 PDF 有 Imperva 拦截 + 订阅墙双重限制，本轮 8 种路径全部失败）。检索关键词留给下一轮：`Tai Zhou Assumption 2 conditional independence T S given D`、`aoas2081suppa`、联系作者 `pkutqc@pku.edu.cn` / `azhou@math.pku.edu.cn`。

Sato & Miyazawa（Language Resources and Evaluation 2022, 10.1007/s10579-022-09617-0）是否含二次审核阶段。它是 Baba-Kashima 的同名后继且明确搬到 classification 任务上。若含审核阶段，贡献 1 在「离散类别 + 主观性 + 无 gold」这一层也被完整占掉，猎手 B 自己说概率应上调到 85 以上。查法：Springer 机构订阅、ResearchGate、联系作者。

> **核实结果（2026-08-10，调研 Agent）：含审核（review）阶段，已确证。**
> 证据等级：**已确证**——通过其会议前身 [LREC 2020 全文 PDF](../../raw/papers/lrec2020-sato-miyazawa-quality-estimation-partially-subjective-classification.pdf)（`2020.lrec-1.29`，同作者同方法，LRE 2022 属 "LREC 2020: Selected Papers" 专辑扩展版）+ Springer 版 Fig.1/Fig.2 图注 + 官方开源实现的输入格式三方交叉确证。
> - LREC 2020 原文 §2：「we suppose a two-stage workflow of crowdsourcing that consists of a creation stage and a review stage」；Fig.1 标题即 "Two-stage workflow of crowdsourcing"。
> - Springer LRE 2022 版 Fig.1 图注（从 `link.springer.com/.../figures/1` 取得）仍是 "Two-stage workflow of crowdsourcing"，Fig.2 为 "Graphical model of the proposed method"——两阶段结构在期刊版保留。
> - 官方实现 `github.com/FairyDevicesRD/statistical-quality-estimation` 的输入就是 `creation.tsv`（creator_id, class_id, artifact_id）+ `review.tsv`（artifact_id, reviewer_id, class_id），另有可选 `qualification_review.tsv`——数据契约层面确认 review 阶段是模型的一等公民。
> **对贡献 1 的影响：确认贡献 1 在「离散类别 + 主观性 + 无 gold」这一层也被占满**，猎手 B 的杀死概率应按其自述上调（78 → 85+）。但三处结构差异仍成立，且比 Baba-Kashima 更干净地支持我们：(1) 其潜变量是单纯形上的连续 quality 向量 $q_u$（Dirichlet 生成 + reviewer 端 `softmax(β·arctanh(q))`），不是类别真值 + 类条件误差算子；(2) **reviewer 看的是 artifact（语音）而非 creator 的标签**——原文明确「The reviewers were not notified of the speaker's attitude at the recording time」，即刻意盲化，与我们要打破的有向锚定正好相反；(3) review 覆盖完整（每条 2–3 名 reviewer，共 80,472 条 review / 32,148 条 artifact），**无抽检选择机制**；(4) 其「专家参照」只有 342 条、由作者之一亲自打，作者自己说众包工人做不了（认知负荷 + 需专业知识）——这恰好佐证我们「非专家人力 + 固化 rubric」路线的必要性。
> 未获取：LRE 2022 期刊版正文 PDF（Springer 订阅墙，$39.95；Unpaywall/S2/OpenAlex 均 closed，无 repository 副本）。差异是否在期刊版被改写尚未逐字核对，但图注与开源代码一致，风险低。检索关键词留给下一轮：`Sato Miyazawa LRE 2023 57 31-56 full text`、`fairydevices 品質推定`。

Hansen et al.（CSCW 2013, FamilySearch indexing）里 arbitrator 看到双方结果这一有向机制是否被形式化。查法：ACM DL 订阅或 BYU ScholarsArchive。据 CSCW 该时期范式判断很可能是描述性机制比较，但没读到正文之前不能在 related work 里下断言。

> **核实结果（2026-08-10，调研 Agent）：未获全文；间接证据一致指向「未被形式化建模」，但按铁律不下断言。**
> 已确证的元信息（Crossref + Semantic Scholar + Scholar 摘要）：作者 Derek L. Hansen, Patrick J. Schone, Douglas Corey, Matthew Reid, Jake Gehring；CSCW 2013 pp. 649–660；DOI `10.1145/2441776.2441848`；被引 59（S2）/ 77（Scholar）。
> 摘要逐字（Scholar 全文页）：「Using historical data, we show the relationship between prior experience and native language on transcriber agreement. We then present **a field experiment comparing the effectiveness (accuracy) and efficiency (time) of two quality control mechanisms**: (1) Arbitration -- the existing mechanism wherein two volunteers independently transcribe records and disagreements go to an arbitrator, and (2) Peer Review -- a mechanism wherein one volunteer's work is reviewed by another volunteer. Peer Review is significantly more efficient, though not as effective for certain fields as Arbitration. **Design suggestions** for FamilySearch Indexing and related crowdsourcing initiatives are provided.」
> 间接证据（S2 引文上下文，59 篇引用者的原文片段）：所有可见复述都把它当作**机制对比的经验研究**（"found that peer review is significantly more efficient than arbitration in terms of time, but is not as effective in terms of accuracy in certain fields"；"filter outputs based on output agreements (with/without arbitration) and peer review"；ACM CSUR 2018《Quality Control in Crowdsourcing》综述亦如此归类）。**没有任何一篇引用者提到它提出了生成模型、潜变量模型、估计量或可识别性结论**；后续把 arbitration 当方法用的工作（如 UbiComp 2018 的 "a-b-arbitrate"）也只是当流程用。
> 关键点：它的 arbitration 机制里 arbitrator 只在**两名志愿者不一致时**被触发，这与「按分歧触发复核」的偏差文献（Miller 1998 discrepant analysis，本页维度 3）同构；这层偏差 28 年前已被量化，我们不能把它当新洞见。
> 获取失败路径（记录以免重复劳动）：ACM DL 全文与 PDF 均 Cloudflare 拦截 + 订阅墙；Unpaywall/OpenAlex/S2 三方均报 closed 且 `any_repository_has_fulltext: false`；BYU ScholarsArchive 站内检索接口持续 HTTP 500；ResearchGate 有条目页（`publication/262296282`）但 Cloudflare 拦截。检索关键词留给下一轮：`Hansen Schone CSCW 2013 familysearch preprint`、`scholarsarchive.byu.edu Hansen 2013 crowdsourcing`、直接联系 Derek Hansen（BYU School of Technology）。
> **写作约束：related work 里只能写「Hansen et al. (2013) compare arbitration and peer review empirically in a field experiment」，不得断言「未形式化」，也不得断言「已形式化」。**

我们自己的抽检机制究竟是 MNAR 还是 MAR。这是最重要的未知量，且它不是文献问题。查法见第五节第一项；注意「R 依赖 Y 而不仅依赖 (A,x)」这一命题本身在无 gold 时构成循环，所以只能靠三条侧证：R 对 (A,x) 的不可完全预测性、访谈得到的未记录规则、以及 provenance 探针子集上的直接检验（这是唯一的直接手段，也是必须做 pilot 的另一个理由）。

positivity 是否失效，以及失效层的占比。若存在结构性零抽检概率的层，那些层的第二阶段混淆矩阵完全不可识别、任何第三通道都救不回，sharp bounds 宽度由 1/inf π 支配。查法：经验倾向分布的下分位数与零覆盖层的样本占比。

caption 质量判断的 estimand 是否~~存在~~**可识别**。~~若属 Guerdan et al. 刻画的 rating indeterminacy 情形，Y* 不是良定义的单一潜真值，可识别性定理只是在刻画一个误设模型的伪真参数。~~ **2026-08-12 更正**：查原文（[摘要页](../sources/2503.05965-validating-llm-judge-rating-indeterminacy.md)）后改判 —— Guerdan et al. 把响应集分布 $\theta^\star$ 明确设为**存在的**目标参数，证的是它从强制单选数据中**不可识别**（Thm 3.1/C.4：可识别 ⟺ 任务 fully specified）以及强制单选度量与多标签度量**不秩一致**（Thm C.7），**没有做存在性证明**。所以这一未知量应当读作"estimand 是否可识别"，而不是"是否存在"；**这个区别是决定性的：不可识别有设计空间**（完全指定任务、加 Maybe/Tie 选项、改引出方式引出 response-set 都能恢复识别），"不存在"才是无路可走。查法：在几百条样本上采集允许多选/区间的 response-set 标注，用 Guerdan 的框架或 Chew et al.（arXiv:2604.07591）的方差成分判别法区分 global-truth 与合法变异 —— 方向仍成立，但**须注明：Guerdan 原文并未提供任何检测判据**（全文 `hypothesis test`/`statistical test`/`diagnos*` 命中均为 0，它给的恰是不可检测性定理），判据是我们自建的，见 GTbyLLM `specs/03`。结论若不利，就把 caption 腿降级为泛化性展示，estimand 改为 response-set 泛函，主实验全部压在合成视频腿上。

有向 A→Q 与共享潜难度 D 在纯观测数据上是否可辨别。Albert & Dodd 的结论是通道少时不可辨别；我们需要知道在 K≥3、instance-dependent、且有 LLM 通道时是否仍然如此。查法：先做数值可辨别性实验（两个 DGP 各自生成、用对方模型拟合，看似然比与后验能否区分、需要多少样本），再决定是否值得投入证定理。这个实验一周内可以跑完，而它直接决定 A 的定理 (3) 有没有东西可证。

LOKI（ICLR 2025 Spotlight）与 LongCap-Arena/VELA（EMNLP 2025）的标注协议细节。D6 未能确证它们是否已含质检结构与标注者级释放。查法：直接读全文附录或联系作者。这两篇若含两阶段结构，会成为「为什么不用公开数据」的新压力点。

ICML 2027 的具体截止日期与 track 结构。目前只确认地点为南美洲，会议站点尚未建立，其余全是基于三届节奏的外推。查法：2026 年 10 月起每两周检查 icml.cc/Conferences/FutureMeetings 与 2027 会议站点；按 2027 年 1 月下旬硬截止倒排。

## 六、待查清的未知量（清单化）

| 未知量 | 为何关键 | 查法 | 优先级 |
|---|---|---|---|
| ~~Tai & Zhou 是否允许 index test 与参考标准条件相关~~ **已核实：不允许（假设条件独立）** | 全案唯一翻盘点 | 2026-08-10 已查（Scholar 全文片段 + Euclid 元数据）；差异线 (i) 成立，定理 (2) go | ~~最高~~ **已结（残留：Assumption 2 完整表述待全文/SUPPA）** |
| 我们的抽检机制是 MNAR 还是 MAR | 决定 setting 是否存在 | (A,x)→R 的 AUC + 访谈未记录规则 + provenance 探针直测 | 最高（2 周） |
| ~~Sato & Miyazawa (LRE 2022) 是否含二次审核阶段~~ **已核实：含 review 阶段** | 若含，贡献 1 在离散类别层也被占满 | 2026-08-10 已查（LREC 2020 全文 + Springer 图注 + 官方代码输入格式） | ~~高~~ **已结：贡献 1 确认被占，猎手 B 概率上调至 85+** |
| positivity 是否失效及失效层占比 | 决定 sharp bounds 是否平凡地宽 | 经验倾向下分位数 + 零覆盖层占比 | 高 |
| caption 腿的 estimand 是否~~存在~~**可识别** | ~~若属 rating indeterminacy，定理只刻画伪真参数~~ **2026-08-12 更正：若属 rating indeterminacy，$\theta^\star$ 是不可识别（Thm 3.1/C.4）而非不存在——有设计空间** | response-set 标注 + Guerdan 框架 / Chew 方差成分判别（**判据须自建：Guerdan 原文无检测判据**，见 [摘要页](../sources/2503.05965-validating-llm-judge-rating-indeterminacy.md) 与 GTbyLLM `specs/03`） | 高 |
| 有向 A→Q 与共享潜难度 D 是否可辨别 | 直接决定备选 A 的定理 (3) | 数值可辨别性实验（两 DGP 交叉拟合，1 周） | 高 |
| Hansen et al. (CSCW 2013) 的 arbitrator 机制是否被形式化 | related work 不能下断言 | 2026-08-10 **未获全文**：ACM DL/RG 均 Cloudflare+订阅墙、BYU ScholarsArchive 检索 500、三方 OA 查询均 closed。间接证据（摘要 + 59 篇引文上下文）一致指向 field experiment 式经验对比，无建模痕迹，但**仍不下断言** | 中（转为「联系作者」路径） |
| LOKI / LongCap-Arena / VELA 标注协议是否含质检结构 | 「为什么不用公开数据」的压力点 | 全文附录 / 联系作者 | 中 |
| ICML 2027 截止日期与 track 结构 | 倒排时间线 | 2026 年 10 月起每两周查 icml.cc/Conferences/FutureMeetings | 中 |

## 七、核心 PDF 落盘状态

本轮新增落盘（`raw/papers/`）：

| 文件 | 论文 |
|---|---|
| `1605.04481-anchoring-and-agreement-in-syntactic-annotations.pdf` | Anchoring and Agreement in Syntactic Annotations |
| `aij2013-turkontrol-pomdp-control-crowdsourcing-workflows.pdf` | POMDP-based control of workflows for crowdsourcing |
| `jmlr2016-spectral-methods-meet-em-optimal-crowdsourcing.pdf` | Spectral Methods meet EM |
| `pvldb2015-argonaut-macrotask-crowdsourcing-complex-data-processing.pdf` | Argonaut（含 TaskGrader 与两层 review hierarchy） |
| `hcomp2013-baba-kashima-statistical-quality-estimation-crowdsourcing.pdf` | Baba & Kashima（HCOMP 2013 摘要版；KDD 2013 正文版未获取） |

2026-08-10 补充落盘（付费墙论文核实轮）：

| 文件 | 论文 | 说明 |
|---|---|---|
| `aoas2025-tai-zhou-simultaneous-adjustment-verification-imperfect-gold-firstpage.pdf` | Tai & Zhou（AoAS 2025）**首页预览版**（1 页，含题名/作者/摘要/引言首段/关键词） | 全文与 SUPPA 仍在订阅墙内；来源 Project Euclid `PreviewFirstPage` 端点 |
| `lrec2020-sato-miyazawa-quality-estimation-partially-subjective-classification.pdf` | Sato & Miyazawa, Quality Estimation for Partially Subjective Classification Tasks via Crowdsourcing（LREC 2020，6 页全文，CC-BY-NC） | LRE 2022 期刊版（10.1007/s10579-022-09617-0）的会议前身，用于确证两阶段 creation+review 结构 |

**未获取**（付费墙 / 无开放 PDF，留 URL）：

| 论文 | URL |
|---|---|
| Simultaneous adjustment of nonignorable verification bias and imperfect gold standard bias（Tai & Zhou, AoAS 2025） | https://doi.org/10.1214/25-aoas2081 |
| Statistical Quality Estimation for General Crowdsourcing Tasks（KDD 2013 正文版） | https://doi.org/10.1145/2487575.2487600 |
| A Bayesian approach to simultaneously adjusting for verification and reference standard bias（Lu et al. 2010 出版版；已有作者站 PDF） | https://pubmed.ncbi.nlm.nih.gov/20799249/ |
| Estimation of diagnostic test accuracy without full verification: a review of latent class methods | https://pubmed.ncbi.nlm.nih.gov/24910172/ |
| Bayesian analysis of diagnostic test accuracy when disease state is unverified for some subjects | https://pubmed.ncbi.nlm.nih.gov/21830925/ |
| Identification and estimation of nonlinear models with misclassification error using IV（Hu 2008） | https://doi.org/10.1016/j.jeconom.2007.12.001 |
| Detection Controlled Estimation | https://doi.org/10.1086/467205 |
| Statistical quality estimation for partially subjective classification tasks through crowdsourcing（Sato & Miyazawa 2022） | https://doi.org/10.1007/s10579-022-09617-0 |
| Quality control mechanisms for crowdsourcing: peer review, arbitration, & expertise at FamilySearch indexing | https://doi.org/10.1145/2441776.2441848 |
| Truth discovery and copying detection in a dynamic world（及姊妹篇 PVLDB 2(1):550-561、SIGMOD 2014） | https://doi.org/10.14778/1687627.1687691 |
| Interval estimation for a proportion using a double-sampling scheme with two fallible classifiers（Qiu 系列） | https://doi.org/10.1177/0962280216681599 |
| Quantifying the bias associated with use of discrepant analysis（及 Miller 1998 / Hadgu / Hawkins 2001 争论系列） | https://doi.org/10.1093/clinchem/44.1.108 |
| Quantifying and Adjusting for Verification Bias with Conditional Reference Standards | https://doi.org/10.21203/rs.3.rs-9483308/v1 |
| Identifiability of Models for Multiple Diagnostic Testing in the Absence of a Gold Standard（及 Albert & Dodd 2004、Spencer 2011、Albert 2021、Dendukuri-Hadgu-Wang 2009） | https://doi.org/10.1111/j.1541-0420.2009.01330.x |
| Repeated audit controls（及 Raats 系列 2003/2005/2006） | https://doi.org/10.1111/1467-9574.00122 |
| Training Complex Models with Multi-Task Weak Supervision（本地已有同族 1903.05844） | https://arxiv.org/abs/1903.05844 |

## 相关页面

- [LLM-as-Judge](../concepts/llm-as-judge.md) — LLM 作为评审者的一致率基准与校准方法，本页维度 4 的 LLM 通道讨论直接建立在其上
- [标注噪声与标注流水线质量](../concepts/annotation-noise-and-pipeline-quality.md) — 本页调研结论沉淀成的常驻概念页（七大主题簇 + 84 篇文献索引）
- [评测方法论基础](../concepts/evaluation-methodology-foundations.md) — IRA/Kappa 统计方法与幻觉分类，标注一致性度量的基础
- [Rubric-Based 评测方法论](../concepts/rubric-based-evaluation.md) — 标注 schema 设计（K≥3 类别的过度识别约束与 rubric 粒度直接相关）
- [多模态大模型评测](../concepts/multimodal-evaluation.md) — caption 腿与合成视频腿的评测背景
- [数字人视频重建质量评测方法](../concepts/digital-human-video-evaluation.md) — 视频侧人工评测与 VLM-as-Judge 现状
- [Rubric 数据生产调研](rubric-data-production-survey.md) — 标注生产流水线的既有调研
- [vadioPK 数字人视频评测调研](digital-human-video-eval-survey.md) — 同类调研页格式参照
- [视觉模型评测方法全景研究](../analyses/visual-model-evaluation-methods.md) — 分解式评测与 VLM-as-Judge 局限
- [数字人视频重建人工评测量表 v1.0](../analyses/digital-human-eval-rubric-v1.md) — 人工评测 SOP 与校准培训设计，前瞻性 pilot 协议可复用其流程
- [HealthBench 论文摘要](../sources/healthbench.md) — grader-医师一致性≈医师间一致性，两阶段标注质量的对照数据点
