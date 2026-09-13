---
title: "Sekar & Deming 1949：由两份名单估计生命事件总数与登记完整度"
type: source
created: 2026-08-25
updated: 2026-08-25
tags: [capture-recapture, dual-system-estimation, correlation-bias, 异质性, 无金标准, 抽样理论]
sources: [sekar-1949-on-a-method-of-estimating-birth-and-death-rates-and-the-extent-of-registration.pdf]
---

# Sekar & Deming 1949：由两份名单估计生命事件总数与登记完整度

## 基本信息

| 项 | 值 |
|---|---|
| 完整题名 | On a Method of Estimating Birth and Death Rates and the Extent of Registration |
| 作者 | C. Chandra Sekar（All-India Institute of Hygiene and Public Health, Calcutta；时借调联合国人口司）／W. Edwards Deming（Bureau of the Budget, Washington） |
| 出处 | *Journal of the American Statistical Association* 44(245), March 1949, pp. 101–115 |
| DOI | `10.1080/01621459.1949.10483294`（JSTOR `2280353`） |
| 全文来源 | Internet Archive 期刊扫描件 `sim_journal-of-the-american-statistical-association_1949-03_44_245`（第 107–121 PDF 页 ＝ 刊页 101–115） |
| 别名 | Chandrasekar–Deming 方法、Chandra-Deming 公式、dual record system、dual-system estimation |

这是 capture-recapture 在人类总体上的奠基文献之一：把登记官名单（R）与逐户走访名单（I）对照，估计某地区某期间的事件（出生／死亡）总数 N 与登记完整度 p₁。

## 核心结构

### 四格分类与基础估计量（p.102）

把两份名单上的条目穷尽分为四类：

- `C`：两份名单都有的条目 —— 原文明确写「*such entries, being found on both lists, are assumed to be correct without investigation*」（**匹配上的条目不再核查，直接当成正确**）；
- `N₁`：只在 R 上、经核查确认正确；
- `N₂`：只在 I 上、经核查确认正确；
- `X`：只在一份名单上、经核查确认**不正确**。

另有 `Y` ＝ 两份名单都漏掉的事件数，由模型估计。基础公式

```
N̂ = C + N₁ + N₂ + N₁N₂/C
```

其中 `N₁N₂/C` 是 `Y` 的估计。原文写明该公式「*assumes that the chance of an event being missed on either list is independent of the chance of being missed on the other*」。标准误在附录给出：`SE(N̂) ≈ √(N q₁q₂ / p₁p₂)`。

⚠️ 值得注意的**不对称核查设计**：只在一份名单上出现的条目全部要送核查（因此才分得出 `N₁`/`N₂`/`X`），而两份名单**都**出现的条目按假设当成正确、不核查。也就是说这套设计里「匹配成功」本身被当作正确性的证据。

### 依赖性的度量与方向（p.104–105）

原文把「依赖」定义在**条件检出概率**上：I 检出一个「被 R 漏掉」的事件的概率（`p₂₁`）可能不同于它检出一个「被 R 记到」的事件的概率（`p₂₂`）。两者相等即完全独立。

在有依赖时，`Y` 的估计偏差为

```
N p₁q₂₁q₁p₂₂ / (p₁p₂₁) − N q₁q₂₂ = N q₁ (p₂₂/p₂₁ − 1)
```

⇒ 原文逐字：「*So if p₂₁ > p₂₂, the total number of events is underestimated and if p₂₁ < p₂₂, the converse. **We surmise that p₂₁ > p₂₂ is likely to be the case.***」

⇒ 即：**方向由 `p₂₁` 与 `p₂₂` 的大小关系决定，两向都可能；「向下偏」只是作者的一个 surmise（推测），不是定理。** 数值例（`p₁=.8, p₂₁=.6, p₂₂=.4`）给出 −6.7% 的偏差，并指出「*This bias may be much more important than the standard error*」。

### 「相关 ＝ 异质性」与后分层（p.106–107）

原文第 106 页逐字：

> *It is important to note that **correlation signifies heterogeneity in the population** for it implies that events that fail to be detected do not form a random sample from the whole population of events. This heterogeneity may arise only if there are differences in the reporting rates for different segments of the population…*

⇒ **把「相关」直接等同于「总体内部异质性」这一层，1949 年原文自己就写了**，不是后来文献补的。

随后给出精确的偏差表达式。设总体分为 `k` 个同质组，第 `i` 组有 `N_i` 个事件、两方检出概率 `p₁⁽ⁱ⁾`、`p₂⁽ⁱ⁾`。分组估计再相加是无偏的；而把总体合并成一个整体估计，与真值之差为

```
                       N² S₁ S₂ r
差 = −  ────────────────────────
                    Σ N_i p₁⁽ⁱ⁾ p₂⁽ⁱ⁾
```

其中（p.106–107）

```
S₁² = Σ N_i [p₁⁽ⁱ⁾ − p̂₁]² / Σ N_i
S₂² = Σ N_i [p₂⁽ⁱ⁾ − p̂₂]² / Σ N_i
r   = S₁₂ / (S₁S₂) = Σ N_i [p₁⁽ⁱ⁾ − p̂₁][p₂⁽ⁱ⁾ − p̂₂] / (S₁S₂ Σ N_i)
```

`r` 是**两方检出概率在组间的 `N_i` 加权相关系数**。⇒ 该式的结构后果：

| 条件 | 后果 |
|---|---|
| `S₁ = 0` 或 `S₂ = 0`（任一方检出概率在组间无异质性） | 偏差 **恒为 0** |
| `r = 0`（异质性存在但两方的异质性不相关） | 偏差 **也为 0** |
| `r > 0` | 合并估计**低估** `Y`，因而低估 `N`，并**高估**登记完整度 |
| `r < 0` | 反向 |

⇒ 因此原文给的是「**偏差为零 ⟺ `S₁S₂r = 0`**」，比「偏差为零 ⟺ 异质性为零」更弱：**异质性为零是偏差为零的充分条件，不是必要条件**。

⇒ 修正办法：把总体切成同质小组分别估计再相加（后分层）。原文的实用判据是「*the population need be divided only to the stage when further division shows no increase in the total number of events*」，以及 p.111「*The highest figure obtained by breaking the population into groups in various ways, and adding the estimated number of events, is to be accepted as nearest the true figure*」——即**用逐步细分得到的最大估计值当作最接近真值者**，等价于一种单侧下界式的用法。

## Singur 实证（p.107–113）

1947 年 2 月在加尔各答附近 Singur Health Centre（4 个 Union Board、68 村、约 64,000 人、12,000 户）对 1945、1946 两年做逐户走访，16 名访员 + 4 名比对员，田野工作 11 周。

| 结果 | 值 |
|---|---|
| 1945 年死亡数（四种分组口径） | 2234 / 2238 / 2245 / **2418**（各 SE≈70） |
| 1946 年死亡数（四种分组口径） | 1696 / 1684 / 1698 / **1765**（各 SE≈40） |
| 出生数（整体 vs 四 Union Board 相加） | 1945：2908 → 2915；1946：3744 → **3775** |
| 出生率／死亡率（每千人） | 1945：46.1 / 37.7；1946：59.8 / 27.5 |
| 登记完整度 | 出生 47–77%、死亡 38–67%（SE≈3%） |
| 访员检出率 | 出生 67.2%（1945）／52.8%（1946）；死亡 50.7% / 32.3% |
| 成本 | Rs. 5,500（约每人 2 美分）；推算一个 District（100–200 万人）达 5% 总标准误约 Rs. 10,000–15,000 |

⇒ 关键实证结论：按**年龄×性别**细分得到的估计显著高于按地区或性别细分（2418 vs 2234），⇒ 说明两方检出死亡的概率随死者年龄差别很大，`r > 0`（正相关）被数据支持。按 Union Board 或性别细分几乎不变，说明这两个维度上没有明显异质性。

## 局限与作者自述的假设

1. **匹配无误差**：匹配上的条目按假设正确、不核查（p.102）。作者确实**意识到**匹配本身可能失败——p.109「*It should be emphasized that the comparison of the two lists is crucial. The establishment of the identity of two entries … sometimes requires extreme perseverance*」，p.112 把「访员未能建立 R 与 I 条目的同一性」列为 1946 年出生率异常偏高的一个候选解释——但**没有把匹配误差写进模型**。
2. **未核查条目是代表性样本**：R 名单上约 10% 以上条目因字迹／不完整无法核实，计算中假设它们是全部条目的代表性样本（p.109）。
3. **未访到户与迁出户**：假设其事件被 R 记录的程度与已访户相同（p.103, p.110）。
4. **机构内事件另算**：非本地居民的机构出生／死亡单列，不进估计模型（p.106, p.110）。
5. 原文所有显式方程**均无编号**（正文与附录都是无编号的行间公式）⇒ 引用只能给页码，给不出「式 (n)」。

## 术语后续：secondary 文献对「correlation bias」定义不一致

原文本身只把偏差称作「相关（correlation）」带来的偏差，**没有用 “correlation bias” 这个词组**；该术语是后续生命统计／普查覆盖文献的命名。两支代表性文献对它的定义**互相冲突**：

| 文献 | 对 correlation bias 的定义 | 与异质性的关系 |
|---|---|---|
| Wolter 1983（Census SRD/RR-83-07, p.7；底材 `raw/papers/wolter-1983-coverage-error-models-for-census-and-survey-data.pdf`，尚无 wiki 摘要页） | 把 Sekar & Deming 的「correlation bias」直接读作**捕获概率在个体间的异质性**导致的偏差，并称这个叫法「*somewhat of a misnomer*」，因为它**不是**两名单间的行为反应 | 相关 ＝ 异质性（与 1949 原文 p.106 一致） |
| Freedman, Stark & Wachter 2000（Berkeley TR 557, 摘要） | correlation bias **专指行为差异**：被普查数到的人更可能回应 PES；并明确「*Correlation bias is distinguished from heterogeneity, which occurs if the census has a higher capture rate in some geographic areas than others*」 | 相关 ≠ 异质性，二者分列 |

⇒ 以 1949 原文为准：它的 `r` 是**组间**检出概率的加权相关，数学上就是异质性通道；行为反应通道（Wolter 的 model `M_b`）在 1949 年**没有**建模。两支 secondary 文献的分歧是**命名分歧**，不是数学分歧。

## 相关页面

- [标注噪声与标注流水线质量](../concepts/annotation-noise-and-pipeline-quality.md)

## 尚无 wiki 页的相关底材

- `raw/papers/wolter-1983-coverage-error-models-for-census-and-survey-data.pdf`（Wolter 1983，普查与调查覆盖误差模型，19 页）
- `raw/papers/freedman-2000-a-probability-model-for-census-adjustment.pdf`（Freedman/Stark/Wachter 2000，Berkeley TR 557，13 页）
