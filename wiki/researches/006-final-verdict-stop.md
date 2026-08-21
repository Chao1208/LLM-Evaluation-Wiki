---
title: "006 ICML 2027 方向终局裁定：STOP（第五轮）+ 止损后的可发表路线"
type: analysis
created: 2026-08-14
updated: 2026-08-14
tags: [ICML-2027, 终局裁定, STOP, Chebyshev-Markov, Christoffel函数, 条件独立, 流程改进, D&B]
sources: [004-icml-corpus-verdict.md, 005-icml2027-paper-outline.md, 2606.15031-partial-identification-from-llm-prompts.pdf]
---

# 006 终局裁定：STOP

> 第五轮对抗评审（5 路攻击 + 首席裁定，6 agents / 904K tokens / 180 tool calls）
> 裁定：**STOP。不要写第六稿。**
> 本页所有承重数字我已一手独立复算（脚本 `project/rd/verify_stop1.py`、`verify_stop2.py`、`cm.py`）

## 0. 判决

**「θ_gold 部分识别 + 识别集宽度随 m 的速率」这条线两端都有主：**
arbitrary-dependence 一侧是 Chen–Rambachan–Tamer (arXiv 2606.15031)，
conditional-independence 一侧是 Chebyshev–Markov 矩问题与 Christoffel 函数渐近，
**中间不剩任何 theorem-shaped 的东西。**

五稿的死亡序列：

| 稿 | 主张 | 死因 |
|---|---|---|
| C1 | 合取把 per-criterion 误差以 K 次幂放大 | (1−e)^K→0 时 spread 被压缩，应有内点最优 |
| C4 v1 | 估计量仿射性决定 breadth-vs-depth，三规制标度律 | FvT 的 accuracy 是 plurality vote（非仿射）却 K\*=1 |
| C4 v2 | 单边性破坏对称抵消 ⇒ Θ(m^(−1/2)) | 速率由边界密度正则性决定，K=1 已全部发生；三规制表被 Gordy-Juneja / Rainforth 逐条覆盖 |
| 005 v1 | 聚合顺序决定偏差可消除性 | m=1 时两估计量恒等；跨 criterion 相关时现象消失；医疗双标注资产不存在 |
| **005 v2** | **all-pass 泛函部分识别 + 宽度随 m 收缩** | **本页** |

## 1. 我一手复算的三条死因

### 1.1 招牌区间 [0.25, 1.00] 只是 Markov 不等式

v2 §1.3 的 motivating 数字用 LP 算出 m=1 识别集 `[0.2516, 1.0000]`。我验证它等于闭式：

```
LP m=1     [0.2502, 1.0000]
Markov     [0.2502, 1.0000]      # [max(0,2μ−1), min(1,2μ)]，μ=E[p]=0.6251
```

**不需要 LP、不需要混合分布、不需要 Teicher。** 它只是 `2·min(s, 1−s)`，
其中 s 是已公开的 soft 分。且它与 rubric 的任何性质无关——高通过率榜单上本来就窄（μ=0.90 → 0.20）。

### 1.2 速率是精确 Θ(1/m)，`m^(−0.7)` 是预渐近伪影

首席用 Legendre 正交基 + Christoffel 函数（`n·λ_n(1/2)`，float64 良条件到 n=1024）复算：

| n | uniform | 局部斜率 |
|---|---|---|
| 4 | 1.1378 | −0.644 |
| 16 | 1.4356 | −0.880 |
| 32 | 1.5003 | −0.936 |
| 1024 | **1.5685** | **−0.998** |

极限 → π/2 = 1.5708，即 **width ≈ π·f(1/2)/m**。
而 n≤32 的局部斜率 −0.64…−0.94 **精确复现了 v2 表里「实测 −0.49…−0.87 所以 α≈0.7」那条带**。
不存在 m^(−2/3) regime。**M1 不是待证定理，是查表**——而且查出来的答案（Θ(1/m)）
比 v2 猜的（m^(−2/3)）更准也更不同。

网格收敛检查还证明我原来 `verify_f4.py`（G=241）的 m≥32 行不可信：
LP 宽度 = λ_{m/2}(1/2) 到四位有效数字（m≤24），m=32 起 LP 本身失稳。

### 1.3 决定性一条：违背条件独立不是变保守，是**无声失效**

这一条独立于 CRT、独立于矩问题，单独足以判死。我用 Beta-Binomial 注入 item 内重复相关 ρ，
检查分析者用 binomial 模型算出的「sharp set」是否还覆盖真值 θ_gold=0.7498：

| ρ | m=4 | m=8 | m=16 | m=32 |
|---|---|---|---|---|
| 0.00 | COVER | COVER | COVER | COVER |
| 0.05 | COVER | COVER | COVER | COVER |
| **0.10** | COVER | COVER | COVER | **MISS [0.640, 0.732]** |
| **0.20** | COVER | COVER | **MISS [0.598, 0.727]** | **MISS [0.626, 0.703]** |
| **0.30** | COVER | **MISS [0.549, 0.745]** | **MISS** | **MISS** |

（首席报 ρ=0.05 即在 m=32 失效，我复算是 ρ=0.10；量级一致，结论相同。）

**LP 全程可行、不报警。** 违背假设的后果不是区间变宽，而是给出一个**更窄、更自信、且不含真值**
的区间，且 m 越大错得越确信。「报区间比报点估计诚实」这个卖点在此反转为「报了一个更自信的错数」。

### 1.4 附加：K>1 时招牌宽度根本不随 m 收缩

只观测 per-criterion 边际计数时，all-pass 受 Fréchet–Hoeffding 约束。我复算：

| m | per-criterion 集 | K=1 | K=3 | K=5 | K=8 |
|---|---|---|---|---|---|
| 1 | [0.2502, 1.0000] | 0.750 | **1.000** | **1.000** | **1.000** |
| 16 | [0.6455, 0.8024] | 0.157 | 0.802 | 0.802 | 0.802 |
| 32 | [0.6908, 0.7797] | 0.089 | 0.707 | 0.780 | 0.780 |
| **∞** | [0.7498, 0.7498] | **0** | **0.500** | **0.750** | **0.750** |

真实 rubric 是 K≥3。**v2 声称的「m=1 时区间宽到符号不可定」在真实设定下实际是 `[0, 1]`
——与 CRT 弱序下的结论字面相同。** 而 m=∞（每条 criterion 点识别）时 K=3 仍宽 0.501。
「宽度随 m 收缩、不随 N 收缩」是一个 K=1 的陈述。

**并且我确认了一处自己的错误**：`verify_f4.py` 的函数签名有 `K=1` 参数但函数体从未使用它，
`c = (grid > 0.5)` 算的是 `P(p>1/2)` 而非 `E[∏_k 1(p_k>1/2)]`。
**v2 §1.1/§1.3 的全部数字是 K=1 的量，不是它声称的 θ_gold。**
全篇唯一的定量证据不支持全篇唯一的主张。

## 2. CRT 划界的最终结论：observationally-equivalent（对发表而言 covered）

1. **同一个 observable**：CRT Table 1 Design 1「One LLM, repeated prompts → Count S=ΣR_m」
   与 v2 的观测量字面同构。
2. **同一个 identified set**：扣掉条件独立后，v2 的 sharp set 与 CRT Theorem 3 在
   `w=S/M, a=b=1/2` 上数值重合。而 `a=b=1/2` 不是外部校准，是从「连续 p + 1/2 阈值」
   机械导出的免费常数——这是 v2 唯一漂亮的发现，量级正好是 CRT 的一个 Remark，
   且方向是**增强** CRT。
3. **唯一划界轴是 conditional independence，而 CRT 把它明文列在 Table 2 的
   "Optional sensitivity" 行**，并在 §2 给了放弃它的理由（LLM 共享训练语料/蒸馏/对齐 ⇒ 误差任意依赖）。

**识别力全部来自 CRT 明确放弃的假设 ⇒ 平凡操作，不是可发表贡献。** 三个理由：

- CRT 已预告这个操作（作者自列为可选、并解释了为何默认关闭）。§4.5 还有一句正面反驳 v2
  一句话主张的原文：「These restrictions are informative because they impose cross-state
  separation, **not because they use replication by itself**」。
- 打开后的数学是经典的（见 §3）。
- 打开后的假设在要审计的场景里是假的，而且**假得无声**（§1.3）。

v2 §5/U1 那条「唯一活路」方向是反的：CRT 是弱假设版，v2 是强假设版。
「潜变量连续」不买识别力——连续性对 sharp set 的全部贡献就是那个免费的 a=b=1/2。
而唯一能理直气壮拿回条件独立的设计（固定 prompt、独立 seed、禁缓存的单模型重采样）
会把 estimand 换成「该 judge 在无限算力下的众数输出」，掉回 004 §8.2–8.3 已判被
Gordy-Juneja / Rainforth 覆盖的 nested estimation。**两条路各自撞墙。**

## 3. 经典矩问题：是，且比自查更彻底

- **等价范围**：不是「m≤12 内一致」。Bernstein 基的 degree-m 多项式张成全部 ≤m 次多项式，
  故 binomial 计数律与 F 的前 m 阶矩构成**精确线性双射**（矩阵 rank 13/13、cond 4.68e5）。
  我观察到的 m≥16 分叉纯粹是单项式基 LP 的条件数失稳。
- **对象的名字**：识别集宽度 = 混合测度在 1/2 处的 **Christoffel 函数** λ_{m/2}(1/2)，
  等价于经典 Chebyshev–Markov / maximal-mass 极值问题（Krein–Nudelman；Karlin–Shapley 1953；
  Karlin–Studden 1966）。
- **速率与常数**：Θ(1/m)，`width ≈ π·f(1/2)/m`（Máté–Nevai–Totik 型渐近；跳变密度处常数改变，
  实测 ≈0.907×）。
- **其他归属**：Binomial 混合识别前 m 阶矩 = Teicher 1961；K>1 的 m-无关宽度 =
  Fréchet–Hoeffding 1935/1940；「E[1(p>c)] under a binomial error model」是教育测量的
  strong true-score theory（Lord 1965/1969、Keats–Lord 1962、Wilcox 1978）核心。

链条上没有任何东西晚于约 1991。**懂正交多项式的 reviewer 一段话就能关掉。**

## 4. 终局建议

### (a) ICML 2027：这条线放弃，日历不放弃

- **主会**：无条件放弃。
- **Position track**：也放弃——005 §0.4 自己列了五条已发表先发，一篇 Position 的论点
  被发表过五次是 reject 理由，不是「盟友」。
- **日历**：ICML 2027 一月下旬改成**内部里程碑**，不是投稿口。真正投稿口是
  **NeurIPS 2027 D&B**（截止通常 5 月），从今天算 9 个月，够。

### (b) 理论定位：彻底放弃

五次五中，失败模式完全一致：**用 ML 词表在成熟经典领域找空地**。
证据是硬的——v2 §1.2 那五条「检索全空」的检索式里没有一条含
`Christoffel` / `Markov–Krein` / `maximal mass`；而 004 把 ICML 4127 篇 grep=0
三次当作空地证据，那个 0 对 1991 年前的文献一无所知。

### (c) 「语料 + PDF + wiki 本身是资源型产出」——答案是**不**

- 4127 篇是 title+abstract 公开元数据，PMLR + icml.cc 半天可重爬。
  370 篇的六档交集判定是单标注者、无 codebook、无 agreement 统计、无 held-out 验证。
- 251 篇 PDF 有版权不能再分发；128 篇 wiki source 摘要是中文、单标注、无 schema 校验。
- **它们是 infrastructure，不是 deliverable。** 四个月里支撑了五次高质量的自杀，
  这是巨大的内部价值和零外部发表价值。包装成产出会在第一轮被看穿。

### (d) 真正可发表的、零人工采集的产出（按期望值排序）

**产出 1（主承重，唯一真空地）：把 ρ 和 f(1/2) 从假设变成测量。**
这是 CRT / Dawid–Skene / v2 / Averaging Bias 全族的唯一输入量，而**所有人都只是假设它**
（CRT 假设任意依赖，v2 假设 0，Dawid–Skene 假设条件独立）。CRT Table 1 说「重复设计决定
可识别内容」，但没有任何人量过任一设计的实际依赖强度。

- 四种 replication design 各自的 intra-item / intra-criterion 相关 ρ：
  (a) 固定 prompt + 独立 seed 重采样；(b) prompt 语义等价改写；(c) criterion 顺序/位置置换；
  (d) 跨模型。预测 (a)≈0、(b)(c) 中等、(d) 大。
- 同时报 per-criterion 通过率 p̂ 在 1/2 附近的边界质量 f̂(1/2)：这是 Christoffel 常数
  π·f(1/2)/m、Gordy-Juneja 的 θ_u、004 §8.7 的 margin 指数 a **三者的共同常数，且从未被测量**。
- 规模：200 item × 5 criterion × 32–64 replicate × 4 设计 ≈ 128k–256k 调用。
  Ray 上边际成本近零，零人工采集，完全绕开团队停摆风险。

**产出 2（方法物）：dependence-robust 区间 + 「要多少 replicate」经验表。**
§1.3 的表已是核心：naive binomial-LP 在 ρ≈0.05–0.10 就失效；对 ρ≤ρ_max 取并集则覆盖恢复，
代价是宽度有由 ρ_max 决定的地板、不再随 m 收缩。这是与 v2 头条**相反但更硬**的负结果。
报法用观测到的 rank-flip 频率与 bootstrap-over-replicates 排序稳定性，不用识别集。

**产出 3（低成本）：benchmark 聚合审计。** 已核三条：HealthBench `healthbench_eval.py`
L136–154 是 achieved/total_possible 加权点数、**L269 `n_repeats` 默认 1**（即不报 all-pass、
不做重复）；AdvancedIF 同时报 overall/micro；IFEval 四数并排。
诚实报告第三类 estimand，并诚实报告这条审计**反驳**了 v2 的 motivation。
本地只有 5 个候选且 3 个无打分代码，凑到 10–15 需新克隆——低成本而非零成本。

**产出 4（诚实的负结果，已算完）：两个内部数据集给相反诊断。**
392 集复现 Averaging Bias（corr(human, crit-mean)=0.333 > corr(human, all-pass)=0.244；
all-pass 排序 vs 人工全局标签 τ=0.156, p=0.60）；医疗 547 条相反
（ρ(Y,min)=0.887 > ρ(Y,mean)=0.882）。执行三条纪律：按 50 个 case 聚类 bootstrap、
排除 dispatch、明说 K=3、**不得用 min(solution,style) 与 session 做对比（构造恒等，循环）**。

**产出 5（写进 Preliminaries）：三条闭式审计规则。**
(i) m=1 的 Markov 区间 `[max(0,2s−1), min(1,2s)]`；
(ii) K 条 criterion 的 Fréchet 区间 `[max(0,Σq_k−K+1), min_k q_k]`；
(iii) 一般 m 的 `width ≈ π·f(1/2)/m`。全部显式署名经典来源，写成 Proposition。
**适用条件必须写进假设**：(i)(ii) 只对 gold ≡ 标注者多数的 benchmark 成立，
而产出 3 的审计会发现多数 benchmark 不是。

### (e) 两周里程碑（唯一的下一步）

只做产出 1 的 (a) 分支：200 item × 5 criterion × 32 replicate，固定 prompt + 独立 seed，
禁缓存，单模型。**唯一交付物是一张图和两个数：p̂ 的分布形状、ρ̂ 的值。** 判据：

| 结果 | 行动 |
|---|---|
| ρ̂ > 0.05 | 理论线正式关闭，全部资源转 D&B，不再有第六稿 |
| ρ̂ < 0.05 **且** p̂ 弥散 | 也不写 v6，把这个测量本身作为 D&B 主贡献——它同时证明 CRT 的默认假设在 LLM judge 通道上过于保守，这是对**别人**论文有用的负结果 |
| p̂ 分离（低温 judge 型，m=2 宽度即掉到 0.14 以下） | 诚实写「这个问题在 LLM judge 通道上不严重，严重性只在人类通道，而人类通道的 m=1 现状使它不可测」 |

这个 pilot 同时是四个月来第一个**能收口**的实验（24 次调用的 v2 pilot 至今未收口）。

## 5. 五轮为什么连续押错：六条流程改进

根因只有一条：**用 ML 词表在成熟经典领域找空地，且在验算之前写大纲。**

**(1) 数值验算先于文字，且含三项自检。** 五轮里每次承重数字都是大纲写完后才算的，
每次算出来就把大纲杀了。新规则：任何大纲动笔前，承重量必须
(i) 在 ≥3 个设定上算过，(ii) 做过数值方法自身的收敛检查（换网格/换基），
(iii) 做过承重假设的误设检查。§1.3 那个 40 行的 ρ 测试，第一天就能杀死 v2。

**(2) 先问「这个数学对象在 1900–1990 叫什么」，再 grep 会议。**
可执行版本：把定理陈述里所有 ML 名词删掉。若剩下的句子仍是良定义的数学问题
（「给定 binomial 混合的前 m 阶矩，求阶跃函数期望的 sharp bounds」），**默认它已被解决**，
然后去证实而不是证伪。固定检索词表：moment problem、Chebyshev–Markov、Markov–Krein、
Christoffel function、Tchebycheff system、canonical representation、maximal mass、
strong true-score theory、mastery classification、generalizability theory / D-study、
NPMLE / deconvolution、Fréchet–Hoeffding、nested simulation。
渠道用 Crossref + 专著书目（Krein–Nudelman、Karlin–Studden、Shohat–Tamarkin），
**不用 arXiv 摘要**（覆盖不到 1991 年前）。
**已写进 CLAUDE.md 的研究纪律段：会议语料 grep 返回 0 不得作为空地证据。**

**(3) 每条承重假设过三问筛。** (i) 在我们的设定里它是被测量的还是被假设的？
(ii) 违背它是让结论变宽（保守）还是失效（无效）？(iii) 违背能否从我们会采集的数据里检出？
v2 的条件独立三问全负：假设、失效、不可检（LP 保持可行）。
**任何假设命中「失效 + 不可检」即硬停。** 这一筛一页纸可执行，不需要计算。

**(4) 竞品划界必须在 observable 层用计算完成，不在 prose 层用对比完成。**
CRT 被找到了，但划界做在 estimand 上（二值 X\* vs 连续 p），那是错的轴。
正确的问题是：「给定同一个 observable，他们的 identified set 和我的是不是同一个集合？」
这是 30 行 LP，一次性给出确定答案。

**(5) 资产声明必须带验证行。** 「550 case 双标注」从 001 传到 004 传到 005，
杀掉了 v1 的全部实验计划。新规则：每条资产声明后挂一行
「文件路径 + 执行的命令 + 打印出的数字 + 日期」。

**(6) 评审机器需要输入，给它数据。** 四个月、五稿、零投稿、一个未收口的 24 次调用 pilot。
五路对抗评审是团队最有价值的资产（连续五次做出正确的杀死判断），
但它**只消费假设，不生产数据**。新规则：任何立论若其 kill test 需要数据，
数据采集必须与立论并行启动。ρ 的测量应该在四月就开跑；
它现在既是三条 BLOCKING 的判据，又是唯一独立可发表的产出。

## 6. 未核实项（不得在任何草稿中引用）

- Krein–Nudelman、Karlin–Shapley 1953、Karlin–Studden 1966 的**正文陈述**未读
  （DOI/章节标题经 Crossref 核实，内部命题未核）。「λ_{m/2}(1/2) 是 maximal-mass 问题的解」
  是数值发现 + 独立 LP 验证，不是文献引述。
- `width → π·f(1/2)/m` 的常数归因于 Máté–Nevai–Totik 线但**未对照其陈述**；
  跳变密度处常数不同（实测 ≈0.907×），Nevai–Totik 2014 (DOI 10.1007/s00365-014-9255-1)
  元数据已核、正文未读。
- Teicher 1961 原文未读（只验算了双射矩阵）。
- Lord 1965/1969、Wilcox 1978 等 strong true-score 线是否给出 width-vs-m 的**速率**：未核
  （Project Euclid 被 Incapsula 拦）。判断是他们估计而非界定，但这是判断不是核实。
- CRT 的引述来自 pdftotext 全文（11678 词）逐字核对。
- DICES 每 item 标注者数未核。

## 相关页面

- [004 ICML 语料交集裁定](004-icml-corpus-verdict.md)
- [005 论文大纲（v1 死 / v2 死）](005-icml2027-paper-outline.md)
- [两阶段标注噪声建模立论查证](two-stage-annotation-noise-survey.md) —— 第一轮的死亡记录
- [Rubric 评测方法论](../concepts/rubric-based-evaluation.md)
- [LLM-as-Judge](../concepts/llm-as-judge.md)
