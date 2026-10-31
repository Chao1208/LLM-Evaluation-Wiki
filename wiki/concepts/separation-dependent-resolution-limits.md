---
title: "分离度决定的分辨极限：五个学科对「两个成分靠近时精度如何退化」的答案"
type: concept
created: 2026-08-27
updated: 2026-08-28
tags: [超分辨, 分辨极限, Cramer-Rao, 混合模型, 可识别性, 奇异学习理论, RLCT, 稳健统计, Huber污染, minimax, 样本复杂度, 条件数, Hadamard extension]
sources: [1904.09186-super-resolution-of-near-colliding-point-sources.pdf, 2212.00536-super-resolution-of-positive-near-colliding-point-sources.pdf, 1912.05430-a-mathematical-theory-of-computational-resolution-limit-in-one-dimension.pdf, 2003.02917-a-theory-of-computational-resolution-limit-for-line-spectral-estimation.pdf, 2211.13541-a-mathematical-theory-of-resolution-limits-for-super-resolution-of-positive-sources.pdf, 1507.04313-optimal-rates-for-finite-mixture-estimation.pdf, heinrich-2018-strong-identifiability-and-optimal-minimax-rates-for-finite-mixture-estimation.pdf, 1609.02655-singularity-structures-and-impacts-on-parameter-estimation-in-finite-mixtures-of-distributions.pdf, 1912.13289-bayesian-generalization-error-of-poisson-mixture-and-simplex-vandermonde-matrix-type-singularity.pdf, 1511.04144-a-general-decision-theory-for-hubers-epsilon-contamination-model.pdf, 1211.2265-optimal-detection-for-sparse-mixtures.pdf, 2309.13993-identification-of-mixtures-of-discrete-product-distributions-in-near-optimal-sample-and-time-complexity.pdf, 2012.14540-source-identification-for-mixtures-of-product-distributions.pdf, 1212.1527-learning-mixtures-of-arbitrary-distributions-over-large-discrete-domains.pdf, 1311.2972-learning-mixtures-of-discrete-product-distributions-using-spectral-decompositions.pdf, 2101.11688-hadamard-extensions-and-the-identification-of-mixtures-of-product-distributions.pdf, 2306.16293-frontiers-to-the-learning-of-nonparametric-hidden-markov-models.pdf]
---

# 分离度决定的分辨极限：五个学科对「两个成分靠近时精度如何退化」的答案

## 问题

一个观测分布由若干成分叠加而成。当其中两个（或 `p` 个）成分**互相靠近**、分离度记作 `δ`
（或 `h`、`Δ`、`d_min`、`ζ`）时，估计各成分参数的精度会随 `δ → 0` 退化。

- 退化是**幂律**吗？幂是多少？
- 幂**由什么决定**（靠近的成分个数？可用矩的个数？似然的奇异性阶数？）
- 常数是**显式**的还是只写成「存在 `C`」？

五个互不常引的学科分别给出了答案，而 **它们的指数可以互相换算**。
⚠️ 其中第五个（TCS 的算法-样本复杂度）计的不是「误差随 `δ` 放大多少倍」，
而是「达到固定精度所需**样本条数**随 `1/δ` 涨多快」——⇒ 换算时须先对齐这一点。

---

## 一、应用调和分析 / 信号处理：超分辨的 minimax 率

设 `F = Σ_{j=1..d} a_j δ(x − x_j)`，只知其频谱在带宽 `Ω` 内、绝对误差 ≤ `ε`（**确定性**噪声球）。
定义 super-resolution factor `SRF = (ΩΔ)^{-1}`，`Δ` 是节点最小间距。

### Batenkov–Goldman–Yomdin（arXiv 1904.09186）

设 `p ≤ d` 个节点聚成一个直径 `h` 的簇（`h < 1/Ω`，即小于 Rayleigh 极限 `1/Ω`），
簇内两两间距 ∈ `[τh, h]`，其余节点良好分离。则在 `ε ≲ (Ωτh)^{2p−1}` 时：

| 被估量 | 上界（Theorem 2.6，p.7） | 下界（Theorem 2.8，p.8） |
|---|---|---|
| 簇内**节点位置** `x_j` | `C₁·(ε/Ω)·(Ωτh)^{−2p+2}` | `C₁′·(ε/Ω)·(Ωτh)^{−2p+2}` |
| 簇内**幅度** `a_j` | `C₂·ε·(Ωτh)^{−2p+1}` | `C₂′·ε·(Ωτh)^{−2p+1}` |
| 簇外节点 / 幅度 | `ε/Ω` / `ε` | `ε/Ω` / `ε` |

⇒ 幂律**上下界同阶**，幂只由**簇内节点个数 `p`** 决定：位置 `2p−2`，幅度 `2p−1`。
`p = 2`（两个靠近的源）⇒ 位置 `h^{−2}`、幅度 `h^{−3}`。

⚠️ **常数不显式**：`C₁ … C₅` 只被写成「依赖 `d, p, m`（下界另依赖 `M`）的正常数」。
⚠️ **该文摘要与其自身 Theorem 2.6 的节点指数不一致**（摘要写 `SRF^{2p−1}`，定理写
`(Ωτh)^{−2p+2} = SRF^{2p−2}`）。Liu & Ammari（2212.00536 摘要）转述 BGY 时用的是
`SRF^{2p−2}`，与定理一致 ⇒ 引用时应以 **Theorem 2.6/2.8 的正文** 为准。

### Liu & Ammari（arXiv 2212.00536）：正源版本

同一设定但要求 `a_j > 0`。结论与 BGY **同阶**：节点 `(1/Ω)·SRF^{2p−2}·ε`，幅度 `SRF^{2p−1}·ε`。
⇒ **正性先验不改善分辨极限的阶**。

### Liu & Zhang（arXiv 1912.05430）：computational resolution limit，**常数显式**

把「分辨极限」定义成 `D_num` ＝ 使得**源个数**能被精确恢复的最小间距。`n` 个源、噪声 `σ`、
最小幅度 `m*_min`、支撑在 `[−d/Ω, d/Ω]`：

```
0.9·e^(−1/2)/Ω · (σ/m*_min)^{1/(2n−2)}  ≤  D_num  ≤  4.7(1+d)/Ω · (3σ/(σ_min(s*)·m*_min))^{1/(2n−2)}
```

（§2.3，双边界；上界来自 Theorem 2.2 的分离条件 (2.12)，下界来自 Proposition 2.1）

而**位置**的稳定恢复要求更强的分离（Theorem 2.5，(2.20)）：

```
d*_min ≥ 6.24(1+d)/Ω · (3σ/(σ_min(s*)·m*_min))^{1/(2n−1)}
```

且此时位置误差 `|y_j − y*_j| < C(n,d)/Ω · SRF^{2n−2} · 3σ/(σ_min(s*)·m*_min)`，
其中 `C(n,d) = 7.73·√(4n−1)·(2n−1)·(4+4d)^{2n−1}/(4eπ)^{2n−1}` —— **写成了闭式**。

⇒ 两个门槛的指数**不同**：**数目检测** `1/(2n−2)`，**位置恢复** `1/(2n−1)`。
反过来读：给定间距 `δ`，可容忍的噪声为 `σ ≲ (Ωδ)^{2n−2}`（数目）与 `σ ≲ (Ωδ)^{2n−1}`（位置）。
若把 `σ` 换成统计采样误差 `σ ~ N^{−1/2}`，则样本量门槛为
**`N ≳ δ^{−2(2n−2)}`（数目）与 `N ≳ δ^{−2(2n−1)}`（位置）**；`n = 2` 即 `δ^{−4}` 与 `δ^{−6}`。

多维版本见 arXiv 2103.11632（Liu & Zhang），line spectral estimation 版本见 arXiv 2003.02917，
正源的多维推广见 arXiv 2211.13541（Liu, He & Ammari，另给出「正性有时反而**恶化**分辨极限」的结论）。

### 更早的 CRB 一支（题录已核，全文未获）

信号处理界从 1990 年代起就有「两个靠得很近的源的 Cramér–Rao 下界近似式」专门文献，例如
IEEE Trans. Signal Processing 上的 *The Cramer-Rao bound on frequency estimates of signals
closely spaced in frequency*（1992，DOI `10.1109/78.139253`；1994 的 unconditional case 版
DOI `10.1109/78.286979`）、*Frequency Estimation for Closely Spaced Sinusoids: Simple
Approximations to the Cramer-Rao Lower Bound*（1993，DOI `10.1109/tsp.1993.193185`）、
*Statistical Angular Resolution Limit for Point Sources*（IEEE TSP 2007，DOI
`10.1109/tsp.2007.898789`）。**以上仅核到 Crossref/OpenAlex 题录，未获全文**，其具体幂次
与常数形式在本页不作断言。

---

## 二、有限混合模型的统计学：同一个指数换个说法

### Heinrich & Kahn（arXiv 1507.04313 = 投稿版；正式发表版见下）

**正式出处**：*Strong identifiability and optimal minimax rates for finite mixture estimation*,
**The Annals of Statistics 46(6A):2844–2870, 2018**, DOI `10.1214/17-AOS1641`
（PDF 已落 `raw/papers/heinrich-2018-strong-identifiability-and-optimal-minimax-rates-for-finite-mixture-estimation.pdf`）。
⚠️ arXiv 版题名不同（*Optimal rates for finite mixture estimation*），且**页码与定理编号两套，不能混引**。

摘要（发表版 p.2844）：在正则性与 strong identifiability 条件下，在一个有 `m₀` 个成分的混合分布**附近**，
用 `m` 个成分估计混合分布的**局部** minimax 率是

```
n^{−1/(4(m−m₀)+2)}    发表版记作 n^{−1/(4d₀+2)}，其中 (6) d₀ = m − m₀
```

并**更正了 Chen (1995, AoS 23:221–233) 的结论**。同时指出：存在（非一致的）**逐点**率 `n^{−1/2}` 的估计量
—— ⇒ 「局部一致率」与「逐点率」是两件不同的事，这一区分是该文的要点之一。

引用时的三个坑（2026-08-27 逐字核）：

1. **编号**：这五条要点在 arXiv v1 是 `Remarks 3.4`（印刷 p.11），在发表版是 **`REMARKS 3.5`（印刷 p.2851）**。
2. **`4m−2` 而非 `4m+2`**：最坏情形 `m₀ = 1` 的 **global** minimax 率，arXiv v1 的 Remarks 3.4 写成
   `n^{−1/(4m+2)}`，而同一版 p.8 与 Theorem 3.3 式 (9) 都写 `n^{−1/(4m−2)}`（代入 `4(m−m₀)+2` 也得 `4m−2`）
   ⇒ v1 该处系排印错，**发表版已改为 `n^{−1/(4m−2)}`**。
3. **global ≠ local**：`n^{−1/(4m−2)}` 是 global minimax（最坏 `m₀`），**不是** local minimax。
   local 的那个数是 `n^{−1/(4d₀+2)}`。

**δ 的指数出自哪一侧**（发表版 §5，p.2853）：逐点率写成 `C_G n^{−1/2}`，**指数恒为 1/2**，
退化的代价全在常数 `C_G`（「the constant `C_G` exploding when `G` is close to certain `G₀`」）
与「进入渐近区的时刻」里。而 δ 的指数只出现在 local minimax 一侧——原文给的例子是：
三个成分的支撑点都落在 `θ₀` 的 `δ` 邻域内时，需要约 `δ^{−(4(3−1)+2)} = δ^{−10}` 个观测才能把误差压到 `δ`。
⇒ **从逐点率读数推不出任何 δ 的指数。**

### Ho & Nguyen（arXiv 1609.02655）

引入**奇异性水平** `ℓ(G₀|G) = r`（Definition 3.3，p.13 附近）：`G₀` 相对于环境类 `G`
是 `r`-singular 的最大 `r`。结论（§1.1 p.3，及 Theorem 3.3 p.14）：

```
Wasserstein 意义下 MLE / 无信息先验 Bayes 的率 = n^{−1/2(r+1)}，且是 minimax 下界（差一个 log 因子）
```

`r = 0` ⇒ `n^{−1/2}`；Fisher 信息奇异对应 `r ≥ 1` ⇒ `n^{−1/4}, n^{−1/6}, n^{−1/8}, …`。
更细的**奇异性指数** `κ`（向量值）给出逐分量率 `n^{−1/2κ_j}`，**奇异性矩阵**再进一步。
该文强调参数空间可被划分成奇异性水平 0,1,2,…,∞ 的不交子集 ⇒ 同一模型类内部出现
**「相变」式的统计效率跳变**。

### 指数换算：三支说的是同一件事

把超分辨的门槛式 `δ^{2p−1} ~ ε` 与统计的 `ε ~ n^{−1/2}` 并起来：

```
δ ~ ε^{1/(2p−1)} ~ n^{−1/(2(2p−1))} = n^{−1/(4p−2)}
```

与 Heinrich–Kahn 的 `n^{−1/(4(m−m₀)+2)}` 在 `m−m₀ = p−1` 时**逐字相同**。
⇒ **「`p` 个成分合并 ⇒ 需要 `2p−1` 阶矩才能分辨」是三支共同的机制**：
超分辨那边叫「能稳定恢复的多极/Vandermonde 矩个数 `s*`」，混合模型那边叫「`r`-minimal form
的阶」，本质都是 Chebyshev / Vandermonde 系统的条件数在节点合并时的爆炸。

✅ **原「未解」已解（2026-08-27 逐字核）**：Ho–Nguyen 的 `n^{−1/2(r+1)}`（`r=1` ⇒ `n^{−1/4}`）与
Heinrich–Kahn 的 `n^{−1/6}`（`m−m₀=1`）表面不一致，**主因不是度量阶数**——H&K 发表版 REMARKS 3.5
第一条逐字说该速率对「any transportation distance `W_p` with `p ∈ [[1, 2d₀+1]]`」都成立，
即在该范围内换度量**不改指数**。真正的差是**三个不同的 limit**：

| limit | 出处 | 量词结构 | `m−m₀ = 1` / `r = 1` 时的数 |
|---|---|---|---|
| 收缩邻域上的 local asymptotic minimax | H&K Thm 3.2（发表版 p.2850） | `sup` over `{G ∈ G_m : W₁(G,G₀) < ε_n}`，`ε_n = n^{−1/(4d₀+2)+κ}` ⇒ **真值随 `n` 一起动** | `n^{−1/6}` |
| 固定真值上的 `O_P` 上界（pointwise 型） | Ho–Nguyen Thm 3.3(b)（p.14） | `G₀` **固定**，只让 `n → ∞` | `n^{−1/4}` |
| 整个筛子 `G_r` 上的 inf-sup | Ho–Nguyen Thm 3.3(a)（p.13） | `inf_{Ĝₙ} sup_{G₀ ∈ G_r}`，**既非收缩球也非固定真值** | `n^{−1/2s}`, `s ∈ [1, r+1)` |

⇒ 第二行慢不过第一行并不矛盾：`W₁ ≤ W₂` 看似让固定真值的 `W₂` 上界蕴含一个更快的 `W₁` 上界，
但**那个 `O_P` 常数依赖 `G₀`**，在球收缩时爆掉——正是 H&K p.2853 的 `C_G exploding`。
⇒ **同一现象、三个 limit、三个数，无矛盾。**

⚠️ **仍未解**：一阶度量（TV / `L¹` / `W_1`）与二阶度量（`χ²` / KL / Hellinger² / `W_2`）之间的指数换算，
本页仍不给出统一公式；上表只说明在 H&K 允许的 `p ∈ [[1, 2d₀+1]]` 范围内换度量不改指数。

---

## 三、奇异学习理论（Watanabe 一支）：给的是**另一个形状**

Watanabe《Algebraic Geometry and Statistical Learning Theory》(Cambridge University Press,
2009) 建立的框架里，核心量是 **RLCT（real log canonical threshold，又称 learning coefficient）**。
Sato & Watanabe（arXiv 1912.13289，摘要 p.1）把它说得最直白：

> "it is known that Real Log Canonical Threshold (RLCT) is equal to the coefficient of the
> asymptotically main term of the Bayesian generalization error"

⇒ RLCT `λ` 给的是 **在一个固定的（奇异的）真分布处**，Bayes 泛化误差的渐近主项系数 `λ/n`。
它是**点上的**代数几何不变量（由 KL 函数零点集的奇异性经消解得到），**其中不含分离度 `δ`**。

因此该支的产出形状是 `E[泛化误差] ≈ λ/n`（以及 WBIC / sBIC 之类的模型选择准则），
**不是** `1/δ^a`。混合模型确实是它的标准例子（Poisson 混合的 RLCT 归结为
"simplex Vandermonde matrix type singularity"，见 1912.13289；LDA / NMF / 张量分解另有
arXiv 1709.04212、1612.04112、2303.05731），Drton & Plummer 的 sBIC 一支
（Ho & Nguyen p.2 提到）也在这个框架上做有限混合的模型选择。

⚠️ **Ho & Nguyen 只在 p.2 为「模型选择」引 Watanabe [64] 与 Drton–Plummer [22]，
并未把奇异性水平 `r` 与 RLCT 建立等式。** 该桥（`1/δ^a` 里的 `a` 由 RLCT 决定）在
本轮检索条件下未见现成结论 —— 见本页末「检索条件」。

**近年相关分支**：local learning coefficient（LLC，arXiv 2308.12108 / 2402.03698）把 RLCT
局部化并做数值估计，用于神经网络的相变分析；这一支同样是「固定真分布处的复杂度度量」，
不是分离度幂律。

---

## 四、稳健统计的污染邻域：`δ` 被 sup 掉了，但留下 modulus of continuity

Huber 的 `ε`-污染模型 `P_(ε,θ,Q) = (1−ε)P_θ + εQ` 里，污染成分 `Q` 是**任意（对抗）**的，
所以「污染成分与主成分的距离」不是模型参数——它被 `sup_Q` 吃掉了。Chen, Gao & Ren
（arXiv 1511.04144）给出的一般形状是（Theorem 3.1 与 Theorem 3.2，p.6）：

```
minimax 风险  ≍  R(0)  ∨  ω(ε, Θ),
     其中  R²(0) ≍ min_δ { log M(δ, Θ, TV)/n + δ² }        （干净率，Yang–Barron）
            ω(ε, Θ) = sup { L(θ₁,θ₂) : TV(P_θ₁, P_θ₂) ≤ ε/(1−ε) }   （Donoho–Liu 的 modulus of continuity）
```

⇒ 不可约的那一项 `ω(ε, Θ)` 正是「**在 TV 半径 `ε/(1−ε)` 的球里，两个参数最远能差多少（按损失度量）**」。
这就是「污染比例 `ε`」与「两参数的可分辨距离」之间的换算器，且它是**一阶（TV）**的
⇒ 对 TV 损失 `ω(ε,Θ) ≍ ε`（该文 p.6 明写）。modulus of continuity 的原始出处是
Donoho & Liu, *Geometrizing Rates of Convergence, II / III*, Annals of Statistics 19(2), 1991
（DOI `10.1214/aos/1176348114`、`10.1214/aos/1176348115`；**未获全文**，Project Euclid 直链
返回 HTML 而非 PDF）。

**把 `δ` 显式放回来的两个分支**：

- **mean-shift contamination**（arXiv 2602.22130，Diakonikolas, Iakovidis, Kane, Liu）：污染样本
  来自基分布的**任意平移**版本 ⇒ 一致估计在此模型下**可能**，而在 Huber 模型下**可证不可能**。
  技术手段是 Fourier 分析（"Fourier witness"）⇒ 与超分辨那支同源。
- **稀疏混合的检测边界**（arXiv 1211.2265，Cai & Wu，*Optimal Detection for Sparse Mixtures*）：
  给出污染比例 `ε` 与位移幅度共同决定的**检测边界**（而非估计率）。higher criticism 一支
  （arXiv 0812.2263）在同一坐标系里。

---

## 五、TCS 的算法-样本复杂度：离散混合里「离退化多近 → 要多少条样本」

前四节都在问「误差被放大多少倍」。理论计算机侧问的是同一件事的另一面：
**固定精度 `ε`，样本条数随 `1/ζ` 涨多快**，其中 `ζ` 是到退化边界的距离。
这一支几乎不与前四支互引，但结论最完整——**有匹配的上下界**。

### 分离度在这一支叫 `ζ`（separation / width）

| 出处 | `ζ` 的定义 |
|---|---|
| Rabani–Schulman–Swamy, ITCS '14（arXiv 1212.1527） | "**width**" `ζ = min{ζ₁, ζ₂}`，其中 `ζ₁/√n = min_{p≠q∈P} ‖p − q‖₂`（成分两两距离），`ζ₂²‖r‖_∞` ＝ 二阶矩矩阵 `A` 的**最小非零特征值** |
| Gordon–Jahn–Mazaheri–Rabani–Schulman（arXiv 2309.13993） | "`ζ` to denote the **minimum difference between sub-population distributions on an observable**"（某个观测上两个潜类分布最接近的程度） |

⇒ 两个定义都同时覆盖「两个成分靠得近」与「矩矩阵接近降秩」两种退化方式。

### 结论（arXiv 2309.13993，2023）

- **上界**：`(1/ζ)^{O(k)} · (1/π_min)^{O(1)} · (1/ε)²` 条样本与运行时，
  前提是至少有 `2k − 1` 个 `ζ`-separated 观测（该条件正是 Kim/Elmore–Wang 阈值，
  见 [multinomial 混合可识别性阈值](multinomial-mixture-identifiability-threshold.md)）。
- **下界**：固定 `ε` 时至少 `(1/(kζ))^{Ω(k)}` 条（注意恒有 `ζ ≤ 1/k`）。
  作者称结果 "essentially optimal"，只在 `ζ = 1/k^{1+o(1)}` 处留有小间隙。
- **换算的技术核心**（Theorem 14）：把 Hadamard extension 的**最小奇异值**写成 `ζ` 的显式函数

  > `σ_k(H(m)) > (1/√k) · (ζ/(2√5))^{k−1}`

  并给出反向的紧性（Lemma 27）：对任意 `ζ ≤ 1/k` 存在 `ζ`-separated 的 `m` 使
  `σ_k(H(m)) ≤ n·2^n·(kζ)^k`。构造就是 Vandermonde 行 `m_i = (0, ζ, 2ζ, …, (k−1)ζ)`。

⇒ **`ζ`（距离）→ `σ_min ≍ ζ^{k−1}`（条件数）→ 样本量 `(1/ζ)^{O(k)}`** 这条链在这一支是打通的。

### 这一支的血统

| 年份 | 出处 | 位置 |
|---|---|---|
| 2014 | Rabani–Schulman–Swamy, ITCS '14（1212.1527） | 引入 width `ζ`；aperture `2k − 1`；样本量对 `ζ` 多项式依赖 |
| 2013 | Jain–Oh 一支（1311.2972） | 样本复杂度显式含条件数 `κ = σ₁(ΠW^{1/2})/σ_r(ΠW^{1/2})`，并把 `κ`-依赖是否内在列为 open：「the problem itself is **not necessarily more difficult** when the condition number is larger」 |
| 2021 | Gordon–Schulman（2101.11688） | **纯定性**：Hadamard extension 何时满列秩（NAE 条件）⇒ 属「是不是退化」而非「离退化多近」 |
| 2020 | Gordon–Mazaheri–Rabani–Schulman（2012.14540） | 自陈是 Tahmasebi–Motahari–Maddah-Ali (ISIT 2018) **定性刻画的量化版**；`2^{O(k²)}n^{O(k)}` 运算 |
| 2023 | Gordon–Jahn–Mazaheri–Rabani–Schulman（2309.13993） | `(1/ζ)^{O(k)}` 上界 ＋ `(1/(kζ))^{Ω(k)}` 下界 |

### 统计侧的对应：到 iid 边界的距离

Abraham–Gassiat–Naulet, *Frontiers to the learning of nonparametric hidden Markov models*
（arXiv 2306.16293, 2023）把同一判据搬进两状态非参 HMM：退化边界是「数据其实 i.i.d.」，
难度同时依赖密度平滑度与**到 iid 边界的距离**，给出非渐近 minimax 上下界，
并发现两密度平滑度不同时率发生**相变**；靠近边界处可以「borrow strength」。
作者明言这类难度 "is **mostly ignored in the literature** in favour of assumptions precluding
nearly independent data"。⇒ 这是把第五支（样本计数）与第二支（minimax 率）接起来的一环。

⚠️ 与第二支（Heinrich–Kahn、Ho–Nguyen）的**口径差异**：那里的 `δ → 0` 是「真值本身接近退化」，
产出是**误差率**；这里的 `ζ → 0` 是同一件事，产出是**样本计数**，且是**最坏情形/算法**语境，
⛔ 不是局部 minimax。两者互推需要先固定 `ε` 并反解，本页尚未做这一步换算。

---

## 一张对照表

| 学科 | 分离度叫什么 | 噪声/样本 | 产出形状 | 幂由什么决定 | 常数 |
|---|---|---|---|---|---|
| 超分辨（BGY 1904.09186） | 簇直径 `h`、`SRF=(ΩΔ)^{-1}` | 确定性 `ℓ^∞` 球 `ε` | 位置 `ε·h^{−(2p−2)}`、幅度 `ε·h^{−(2p−1)}`，上下界同阶 | 簇内节点数 `p` | 只写「存在 `C`」 |
| computational resolution limit（Liu–Zhang 1912.05430） | `d*_min` | 确定性 `σ` | `D_num ≍ Ω^{-1}(σ/m)^{1/(2n−2)}`；位置门槛指数 `1/(2n−1)` | 源数 `n` | **显式**（0.9e^{-1/2}、4.7、6.24、`C(n,d)` 闭式） |
| 有限混合局部 minimax（Heinrich–Kahn, AoS 46(6A):2844–2870, 2018） | 「附近」（半径 `ε_n = n^{−1/(4d₀+2)+κ}` 的**收缩**邻域） | i.i.d. `n` | `n^{−1/(4(m−m₀)+2)}` | 多出的成分数 `d₀ = m−m₀` | 未显式（逐点侧的 `C_G` 在趋近退化点时爆掉） |
| 奇异性水平（Ho–Nguyen 1609.02655） | 无（在奇异点上） | i.i.d. `n` | `n^{−1/2(r+1)}`（`W_s`） | 奇异性水平 `r` | 未显式 |
| 奇异学习理论（Watanabe 一支） | 无（在奇异点上） | i.i.d. `n` | `E[泛化误差] ≈ λ/n` | RLCT `λ`（代数几何不变量） | `λ` 本身可精确算 |
| Huber 污染 minimax（Chen–Gao–Ren 1511.04144） | 被 `sup_Q` 吃掉 | i.i.d. `n` + 比例 `ε` | `R(0) ∨ ω(ε,Θ)` | Donoho–Liu modulus 的形状 | TV 损失下 `ω ≍ ε` |
| 离散混合样本复杂度（Gordon et al. 2309.13993） | `ζ` ＝ 某观测上潜类分布的最小差 | i.i.d. 样本条数 | 样本量 `(1/ζ)^{O(k)}`；下界 `(1/(kζ))^{Ω(k)}` | 成分数 `k`（在指数上） | **显式**（`σ_k(H(m)) > (1/√k)(ζ/(2√5))^{k−1}`） |
| 非参 HMM 到 iid 边界（Abraham–Gassiat–Naulet 2306.16293） | 到 i.i.d. 边界的距离 | i.i.d. 组 `n` | 非渐近 minimax 上下界，随平滑度差发生相变 | 两密度的相对平滑度 ＋ 边界距离 | 未核（本页只据摘要） |

---

## 检索条件（引用「未见」时必须一并引用）

本页结论建立在 **2026-08-27** 的以下检索之上：**WebSearch 零调用**（会话级配额已耗尽），
只走 arXiv API、Crossref API、OpenAlex API、Semantic Scholar API。

- arXiv `all:"near-colliding"` ⇒ 13 条（其中 6 条为本主题簇）
- arXiv `all:"computational resolution limit"` ⇒ 6 条
- arXiv `all:"real log canonical threshold"` ⇒ 39 条
- arXiv `all:"singular learning theory" AND all:"mixture"` ⇒ 2 条
- arXiv `abs:"log canonical threshold" AND abs:"learning coefficient"` ⇒ 10 条
- arXiv `all:"log canonical threshold" AND all:"separation"` ⇒ 4 条（均不涉分离度幂律）
- arXiv `all:"singularity level" AND all:"mixture"` ⇒ **0 条**（该词组不是 arXiv 全文索引里的有效检索词）
- arXiv `all:"Huber's contamination model"` ⇒ 37 条；`ti:"contamination" AND abs:"minimax" AND abs:"robust" AND cat:math.ST` ⇒ 12 条
- Crossref `statistical resolution limit Cramer-Rao bound two closely spaced signals` ⇒ 48,114 条（宽口径，前 15 条人工筛）
- OpenAlex `statistical resolution limit Cramer-Rao two closely spaced sources` ⇒ 2,761 条（宽口径，前 25 条人工筛）
- Semantic Scholar `real log canonical threshold convergence rate separation mixture` ⇒ **返回空**（`total: None`，疑限流），**不可读作「不存在」**
- OpenAlex `real log canonical threshold mixture model convergence rate` ⇒ 8,830 条但前 15 条全为不相关（全文检索噪声过大，该 API 不适合此类窄查询）

⛔ **空返回不是不存在的证据。** 「未检索到 RLCT ↔ 分离度幂律的桥」只能读作
「在上述 arXiv/Crossref/OpenAlex 窄查询、且 Semantic Scholar 限流、无 WebSearch、
无 Google Scholar / MathSciNet / zbMATH 的条件下未见」。下一轮应补：
MathSciNet / zbMATH 的 MSC 14B05 ∩ 62F12 交叉检索、Watanabe 2009 专著正文（本地无）、
Drton–Plummer (2017, JRSS-B) 全文、Aoyagi–Watanabe 关于混合模型 RLCT 的原始论文。

---

## 相关页面

- [multinomial 混合可识别性阈值：m ≥ 2G − 1 的血统、驱动量与射程](multinomial-mixture-identifiability-threshold.md)
- [混合比例的单侧可识别性](mixture-proportion-one-sided-identifiability.md)
- [标注噪声与标注流水线质量](annotation-noise-and-pipeline-quality.md)
- [符号可解性与定性矩阵理论](sign-solvability-qualitative-matrix-theory.md)
