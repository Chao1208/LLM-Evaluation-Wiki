---
title: "005 ICML 2027 论文大纲 v2：all-pass 泛函的部分识别与 benchmark 报告审计"
type: analysis
created: 2026-08-13
updated: 2026-08-13
tags: [ICML-2027, 论文大纲, 部分识别, all-pass, 混合分布, benchmark审计, 评审裁定, 数值验算]
sources: [004-icml-corpus-verdict.md, 2606.15031-partial-identification-from-llm-prompts.pdf, 2608.00205-averaging-bias-human-faithfulness-not-locally-faithful.pdf, feds2008-21-gordy-juneja-nested-simulation-portfolio-risk.pdf, 1709.06181-rainforth-on-nesting-monte-carlo-estimators.pdf]
---

# 005 ICML 2027 论文大纲 v2

> 依据：[004 语料交集裁定](004-icml-corpus-verdict.md) + v1 的 GATE 1 数值验算 + 五路对抗评审裁定
> 状态：v1 判 **not-viable**（4 位 reviewer 全给 3 分），本页是替代落点的 v2 大纲

## 0. v1 的死亡记录（必读，避免第五次重复）

v1 押注「聚合顺序（vote-then-aggregate vs average-then-aggregate）决定偏差可消除性」
+「estimand 二义性（θ_annot vs θ_gold）」。五路评审判 **not-viable**，四位 reviewer 全给 3 分。
**我已逐条一手复算，裁定成立。** 三条致命发现：

### 0.1 招牌现象是 ρ=0 的产物（我复算确认，但机制轴需更正）

v1 §0.3 的招牌是「AVG 偏差在 m 上恒定（16384 次不动），VOTE 衰减」。裁定说注入跨 criterion
相关后现象消失。我做了两个方向的复算：

| 相关性注入的轴 | 结果 |
|---|---|
| **跨 m 次重复**（同一 criterion 的重复间相关） | ρ=0→0.9，AVG 偏差全部 ≈ −0.075，**现象不变** |
| **跨 criterion**（同一标注者读整个 item，per-repeat 共享效应） | **现象消失**（下表） |

跨 criterion 相关（K=8, pass=0.75, θ_gold=0.1004）：

| ρ | m=1 | m=2 | m=4 | m=8 | m=32 |
|---|---|---|---|---|---|
| 0.0 AVG | −0.0768 | −0.0767 | −0.0774 | −0.0773 | −0.0772 |
| 0.6 AVG | **+0.0264** | −0.0280 | −0.0535 | −0.0659 | −0.0746 |
| 0.9 AVG | **+0.0897** | +0.0070 | −0.0384 | −0.0589 | −0.0730 |
| 0.6 VOTE | +0.0264 | −0.0736 | −0.0632 | −0.0521 | −0.0320 |

**ρ≥0.6 时 AVG 在 m=1 处翻正号，且小 m 时 AVG 比 VOTE 更接近 θ_gold。**
「AVG 恒定 vs VOTE 衰减」这个二分在任何真实相关水平上塌成「两者都随 m 走、只是常数不同」。
RADAR（arXiv 2608.01810）实测 rubric criterion 间 r>0.84，即真实场景就在 ρ 高的一侧。
v1 §5 的 R6 写「AVG 偏差恒定性不依赖独立性」是**错的**——恒定性正来自跨 criterion 独立。

### 0.2 m=1 时两个估计量恒等（更硬的一条）

m=1 时 p̂_k ∈ {0,1}，故 `∏_k p̂_k = ∏_k 1(y_k=1)` = all-pass 指示。
**θ̂_avg 与 θ̂_vote 是同一个数。** 我复算确认：ρ=0 与 ρ=0.6 下 `E[AVG]=E[VOTE]=0.023235 / 0.023020`，
逐位相同。而我们**全部内部资产都是 m=1**（见 §0.3），
所以论文的中心区分在这些数据上不是「难测」，是「不存在」。

### 0.3 「医疗 550 case 双标注 gold」不存在（资产核实错误）

我逐文件核实 `project/rd/data/Medbench/gt_corrected/`：

- 547 条 = **50 个 distinct case_id × 11 个模型批次**；`(case_id, batch)` 最大计数 = **1**，**零重复标注**
- 每条一份 `gt`，per-dimension 是单一 adjudicated 数值 + 扣分理由文本，不是 K 条独立 criterion 判定
- `dispatch_good_bad` = 543 good / 3 bad → 无区分度，实际 K=3
- 392 集：`十批数据整理（修正评分版）.xlsx` 3920 行 = 392 item × **10 个系统**（不是 10 次重复），
  每行 label_1..5 五条二值 criterion 各判一次；且 label_5 列混入垃圾字符串（"The quick brown fox…"）

「550 case 双标注」这个措辞源自 `001` §5.1 的资产表（"550 case，11批×50 case"），
从来没有 replicate 的意思，在 004→005 的传递里被我读成了双标注。
**v1 §4 的 E2「零采集成本」不是低估工作量，是不可执行。**

### 0.4 v1 两条主张的最终判定

| 主张 | 判定 | 死因 |
|---|---|---|
| A：estimand 二义性是结构性问题、实践在无声选错 | **死** | 五条独立先发占位：Disagreement Deconvolution (CHI 2021，toxicity ROC AUC 从 .95 修正到 .73)、arXiv 2608.00205（同季度，**有 Thm 1 + Cor 1–3 + 可执行诊断**）、PerceptionRubrics (2606.28322，已在对比 gated vs linear-average)、Plank (EMNLP 2022 position)、quantification 线的 CC-vs-PCC |
| B：偏差可消除性由聚合顺序决定 | **死** | (a) m=1 恒等；(b) m≥2 时两者从同一份数据都能算、切换成本为零；(c) 承重现象是 ρ=0 产物 |

**另外两条 v1 的自评也要更正**：

- v1 §0.2 说「K=20 时常数 K·q^(K−1) 比 K=8 更小，故合取放大在偏差侧不成立」——
  **只在 q=0.75 这一个数值下成立**。c(K)=K·q^(K−1) 在 K\*≈−1/ln q 取最大：q=0.90 时 argmax=9、
  q=0.95 时 argmax=19、q=0.98 时 argmax=50。这是错误的一般化。
- v1 §0.4 判 004 的「margin 指数族」为「须重定位」是对的，判**死**是过头的：
  单边 f∼|δ|^a 实测斜率 a=0/0.5/1/2 → −0.497/−0.745/−0.993/−1.487，精确符合 −(1+a)/2。

---

## 1. v2 落点：all-pass 泛函的部分识别

### 1.1 一句话主张

> rubric benchmark 报告的 all-pass 数值**不是一个点估计，而是一个区间**：
> 在每 criterion 每 item 只有 m 次二值判定时，`θ_gold = E_i[∏_k 1(p_ik > 1/2)]` 只被**部分识别**；
> 该识别集的宽度随 m 按 ≈ m^(−2/3) 收缩，**完全不随 item 数 N 收缩**；
> 而当前实践普遍 m=1，此时区间宽到连「soft 聚合分数低估还是高估 all-pass」的符号都不可定。

### 1.2 为什么这一稿与前四稿不同

前四稿的失败模式完全一致：**主张一个已被占的正面结果**（K 次幂放大 → 仿射性分界 →
单边性破坏抵消 → 聚合顺序决定可消除性）。v2 主张的是**否定/识别结果**——你报不出点估计。
这类主张的先发风险面小得多，且我已一手确认以下检索全空：

| 检索式 | 命中 |
|---|---|
| `abs:"moment problem" AND abs:"mixing distribution" AND abs:"identified set"` | 0 |
| `abs:"true score distribution" AND abs:"bounds"` | 0 |
| `all:"all-pass" AND abs:rubric` | 0 |
| `ti:"aggregation order"` | 1（密度融合，无关） |
| ICML 4127 篇全量：`per-criterion` / `criterion-level` / `all-pass` / `conjunctive` | 各 0 |

### 1.3 数值证据（我已一手验算，LP sharp bounds）

设 δ 的密度在 1/2 上方三倍质量（θ_gold=0.7484，θ_annot=E[p]=0.6253，真 gap=−0.1232），
观测量是 m 次二值判定的计数分布，对混合分布 F 做 LP 得 sharp bounds：

| m | 识别集 [lo, hi] | 宽度 | 局部斜率 | gap 的识别集 | 符号 |
|---|---|---|---|---|---|
| 1 | [0.2516, 1.0000] | 0.7484 | — | [−0.375, +0.374] | **未定** |
| 2 | [0.2942, 0.9546] | 0.6604 | −0.180 | [−0.329, +0.331] | **未定** |
| 4 | [0.4565, 0.8901] | 0.4336 | −0.607 | [−0.265, +0.169] | **未定** |
| 8 | [0.5671, 0.8389] | 0.2718 | −0.674 | [−0.214, +0.058] | **未定** |
| 12 | [0.6177, 0.8143] | 0.1965 | −0.800 | [−0.189, +0.008] | **未定** |
| **16** | [0.6467, 0.7999] | 0.1532 | −0.867 | [−0.175, **−0.022**] | **负，已定** |
| 32 | [0.6878, 0.7796] | 0.0918 | −0.493 | [−0.154, −0.063] | 负 |
| 64 | [0.7075, 0.7694] | 0.0620 | −0.490 | [−0.144, −0.082] | 负 |

**m=1 时区间是 [0.25, 1.00]——宽度 0.75。m≤12 连 gap 的符号都报不出来。**
这一条同时把 v1 的两条主张钉死（它们要报的 gap 是 0.077，落在未定区内）
并给出 v2 的承重定理。

**关键区别**：宽度不随 N 收缩、只随 m 收缩。这才是 "irreducible" 这个词的正确数学形式——
v1 用它形容一个 ρ=0 才成立的偏差常数，v2 用它形容一个可证的识别集下界。

---

## 2. 修订后的 section 骨架

### §1 Introduction
不问「你的聚合顺序是什么」（顺序免费、切换成本为零，R3 的攻击成立）。改问：
**你报的 all-pass 数是点估计吗？** 给一个真实 benchmark 的数 + m=1 的识别区间 [0.25, 1.00]。
弃权段放 intro 末尾，把 Disagreement Deconvolution (CHI 2021)、arXiv 2608.00205、
quantification 线、教育测量 conjunctive-vs-compensatory 线**同时**署名让人。

### §2 Setup: what does an all-pass number identify?
记号；`θ_annot = E[∏p]` 是一阶矩、**点识别**；`θ_gold = E[∏1(p>1/2)]` 不是。
**第一个 remark 就写 m=1 时 θ̂_avg ≡ θ̂_vote**（把 v1 的隐患变成本文的起点）。
标注者总体一次钉死：建议用 **LLM judge 在固定 prompt/温度下的采样分布**，
并单列 θ_expert 说明三者关系。

### §3 Partial identification（承重定理）
定理：给定每 item 每 criterion m 次二值重复，`θ_gold` 的 sharp identified set 由 LP 刻画；
宽度 = Θ(m^(−α))，**不依赖 N**；`θ̂_avg → θ_annot`，后者离开识别集的临界 m（本设定实测 m≈16）。
推论：任何 m 小于临界值的 benchmark，其 soft-vs-all-pass 比较**连符号都不可报**。
证明方向：Binomial(m,p) 只识别 F 的前 m 阶矩 ⇒ 阶跃函数的 degree-m 多项式 L1 逼近
（Jackson 型，BV 函数 Θ(1/m)），两侧对上。

### §4 Why you cannot just deconvolve
最优线性去偏把偏差从 C/√m 降到 C/m，但系数 ‖c‖_∞ 在 m=31 时达 7.6e6（方差爆炸）的量化论证。
逐条划界 Lord (1969) / Kiefer-Wolfowitz (1956) / Rogan-Gladen (1978)。
这一节吃掉「MLMC/jackknife 可去偏所以你的不可消除是错的」这条攻击。

### §5 What the rate depends on（v1 §3 降级为 Proposition + Restatement）
全部用 **Proposition** 而非 Theorem，逐条标注 Gordy-Juneja / Rainforth / KOS 的精确出处：
- 跳变档精确常数 `ε_m·√m → −[f(0+)−f(0−)]/(2√(2π))`（三个密度 4 位有效数字吻合；
  GJ Assumption 1 要求密度光滑，边界跳变时其 1/N 展开失效变 N^(−1/2)，这是文献真空）
- margin 指数族 −(1+a)/2（实测 a=0/0.5/1/2 → −0.497/−0.745/−0.993/−1.487）
- **平票规则是一档独立的 Θ(1/m) 偏差源**：对称密度下奇数 m 精确 0、偶数 m 的 tie=fail/pass
  各给 ±Θ(1/m)（斜率 −0.952）。**双标注就是 m=2，这条最有实践价值**
- 合取只贡献乘性常数 K·q^(K−1)，在 K < −1/ln q 上**放大**、其后衰减（修掉 v1 §0.2 的错误一般化）

### §6 Audit: which functional does each benchmark report?（新的实证内核）
10–15 个 rubric/verifiable benchmark 逐个读聚合代码，四分类。**我已一手核到三条**：
- `HealthBench-simple-evals/healthbench_eval.py` L139–153：judge 吐 `criteria_met` 布尔 →
  `achieved_points / total_possible_points` → clip 到 [0,1] 取均值 + bootstrap。
  **这是第三类 estimand（加权点数），2×2 框架覆盖不到，必须承认**
- `AdvancedIF/processor.py` L475–476：**同时**报 `overall_pass_rate` 与 `micro_pass_rate`
- IFEval：prompt-level（all-pass）与 instruction-level（均值）各含 strict/loose，四个数并排

### §7 Experiments（见 §3）
### §8 Limitations
独立性、标注者总体是 LLM 而非人、加权点数未覆盖、α 的确切值。

**明确删掉**：全部「Order Matters」标题候选、v1 §1.2 的一句话主张、§2.2(A)(B)、
§2.3 对 Forest vs Tree 的映射、§4 推论、§5 防御清单的 R2/R3/R6/R9。

---

## 3. 目标会场（按期望值排序）

1. **ICML 2027 主会** —— 仅当 §5 的 arXiv 2606.15031 划界成功关闭（见 U1）
2. **ICML 2027 Position track** —— 若划界失败但审计结果强。主张「rubric benchmark 必须声明
   目标泛函与冗余度，否则数值不可比」，把 §0.4 的五条先发全部当**盟友**而非竞品
3. **NeurIPS 2027 D&B** —— 若 LLM-judge m≥32 台跑通并出「目标偏差 δ ⇒ 所需 m」查表

---

## 4. 最小可信论文（MVP）

| # | 事项 | blocking | 说明 |
|---|---|---|---|
| **M1** | 证明 §3 的识别集宽度速率 α | **BLOCKING** | 目前只有实测 ≈m^(−0.7)（局部斜率 −0.49…−0.87），无证明。承重定理不能只给 LP 数字 |
| **M2** | 关掉 arXiv 2606.15031 的划界 | **BLOCKING** | 见 U1。关不掉则降 Position track |
| **M3** | 建 LLM judge m≥32 台 | **BLOCKING** | 唯一能产出 m≥16 数据且不依赖人工采集的路线。200 item × 5 criterion × 32 replicate = 32,000 judge 调用，Ray 上边际成本近零。**必须在 §2 与 abstract 钉死：这测的是 LLM 总体的合取** |
| **M4** | §6 的 benchmark 聚合审计（10–15 个） | 高 | 零成本，新的实证内核，已有三条 |
| M5 | 修 §5：全部 Theorem → Proposition + 平票档 + c(K) 的 q 扫描 | 中 | 各半天 |
| M6 | 392 集结果写进 §6 | 中 | 已算：10 系统上 all-pass 排序 vs criterion 均值排序 Kendall τ=0.867；但 **all-pass 排序 vs 人工全局标签排序 τ=0.156, p=0.60**；item 级 corr(human, crit-mean)=0.333 > corr(human, all-pass)=0.244，即 Averaging Bias 在中文语音助手数据上**复现**。而医疗 547 条上 ρ(Y,min)=0.887 > ρ(Y,mean)=0.882，**给相反结论**。两个内部数据集诊断结论相反，这是诚实且有信息的发现 |
| M7 | 医疗数据降级用法 | 中 | session_good 0.603 vs 4 维 all-pass 0.541；34 条 session=good 但非 all-pass、**0 条反向**（单边）。**注意 min(solution,style) 与 session 在全部 547 条上完全相同——那是构造公式，不能用来做对比（循环）**。须按 50 个 case 聚类 bootstrap、排除 dispatch、明说 K=3 |
| M8 | 撤回 v1 的 E2/E3/E4 措辞 | 高 | E2 改判断级对比；E3 降为 related work（理由是**轴不同**：FvT 的 K 是每 item 标注者数，全文无 criterion 无合取，TV/KL 是分布距离不含阈值步骤——不要用显著性做理由）；E4 只能测 LLM 通道 |

---

## 5. 两周内必须关闭的未知量

| # | 未知量 | 动作 | 优先级 |
|---|---|---|---|
| **U1** | **arXiv 2606.15031《Partial Identification from LLM Prompts》(2026-06)** —— 全文已在 `/tmp/pi.pdf`（14 页）。它做：从 LLM 报告面板部分识别 prevalence θ=P(X\*=1)，误差可任意依赖；Prop 1 无识别性、Thm 1 distribution-free impossibility、Thm 3 sharp bounds via calibrated score；显式覆盖 "thresholds, unanimity, weighted ensembles"。grep：conjunct=0、rubric=0、all-pass=0、"multiple criteria"=0。**结构差别（唯一活路）**：它的潜变量是**二值** X\*（两成分混合，弱序下识别集=[0,1]，必须靠外部校准）；我们的是**连续** p 加 1/2 阈值（Binomial(m,p) 识别前 m 阶矩，重复标注本身买识别力，集宽按 m^(−0.7) 收缩）。**必须逐条写出划界并在 intro 引用** | **最高** |
| U2 | Busemeyer & **Jones** 1983, Psych. Bulletin 93(3):549–562, DOI 10.1037/0033-2909.93.3.549（citationCount 484）——三库摘要全空（出版商 elided）。按 ~30 条引用正文重建：乘积项信度≈各分量信度之积、测量误差**衰减**而非放大乘法效应。**判定：不覆盖 v2 任何一条**（连续变量+加性误差下的信度衰减，无阈值判定、无泛函 estimand 二义、无 m 标度）。**从生死项降级为必引项**，且其「衰减而非放大」与 §5 的 c(K) 结论同向，应正面引用。v1 §6 标为「写作前必须读」是过度保守。**修署名：一作漏了 Jones** | 中（已降级） |
| U3 | **Ballou & Pazer 1990, Decision Sciences 21(4), DOI 10.1111/j.1540-5915.1990.tb01248.x** —— Crossref 摘要字面含「conjunctive rule … impacts of error in evaluation … keeping the number of decision criteria to a minimum」。**1990 年就有 §5 c(K) 的静态骨架 + K 大有害的观察，必须进弃权表** | 高（已核，只需写入） |
| U4 | Disagreement Deconvolution (CHI 2021) 全文 —— 摘要已从 OpenAlex 重建，全文取不到（ACM DL 403）。**未核实**：它是否显式证明该 gap 不随标注者数衰减。若是，连「识别集不随 N 收缩」的 framing 也要划界 | 高 |
| U5 | **Tax et al. 2000 PR《Combining multiple classifiers by averaging or by multiplying?》**（citationCount 427）+ Kittler 1998 TPAMI + Kittler-Alkoot 2003 —— 摘要在 Crossref/S2 全部 NOABS。**标题字面就是 v1 的两个轴**，该族经典结论正是「乘积规则对分量概率估计误差极敏感、和规则更稳健」。若正文含显式一阶偏差展开，§5 的机制有 1998–2003 先例 | 高 |
| U6 | 教育测量线署名更正：Park/Kim/Lee = **JEM 2022** DOI 10.1111/jedm.12338（不是 v1 写的 "Park, JEM 2023"）；JEM 2023 是 Setzer/Cheng/Liu（compensatory 侧）。Yocarini EMIP 2018 标题是 **Compensatory**，被用来支撑 conjunctive 是错配 | 中（低成本必修） |
| U7 | Metrics Reloaded (2206.01653) / 2302.01790 是否已把「per-case vs pooled 聚合」列为具名 pitfall —— PDF xref 损坏，换 v1 链接重下（004 §2 记录过 FvT 同类问题） | 中 |
| U8 | 392 集 label_1..5 各自语义、是否真是独立 criterion；且 label_5 列含垃圾字符串需清洗 | 中 |

**执行侧的元级判断**：004 §9 记录团队停摆 3.5 个月、v2 pilot 未收口；v1 把「全部实验零内部采集」
当成绕开该风险的设计，而 §0.3 证明那个判断建立在一份不存在的资产上。
**M3（LLM judge m≥32 台）是唯一不依赖人工采集且能产出 m≥16 数据的路线**，
应与 M1/M2 并行启动——它同时是「标注者总体是谁」这个问题的唯一自洽答案。

## 6. 验算脚本落盘

`project/rd/` 下：`gate1.py`（三档速率）、`gate1d.py`（合取只改常数）、`gate1e.py`（K=1 决定性测试）、
`gate1f.py`（AVG 恒定性）、`verify_f1.py`（跨重复相关，现象不变）、
`verify_f1b.py`（跨 criterion 相关，现象消失）、`verify_f4.py`（LP sharp bounds）。

## 相关页面

- [ICML 2025+2026 全量语料交集裁定](004-icml-corpus-verdict.md)
- [两阶段标注噪声建模立论查证](two-stage-annotation-noise-survey.md)
- [Rubric 评测方法论](../concepts/rubric-based-evaluation.md)
- [LLM-as-Judge](../concepts/llm-as-judge.md)
- [标注噪声与流水线质量](../concepts/annotation-noise-and-pipeline-quality.md)
