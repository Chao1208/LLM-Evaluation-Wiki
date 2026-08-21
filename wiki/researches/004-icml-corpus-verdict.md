---
title: "ICML 2025+2026 全量语料交集裁定（C1/C2/C3 判死 → C4 立论）"
type: analysis
created: 2026-08-13
updated: 2026-08-13
tags: [ICML-2027, 选题决策, 语料检索, breadth-vs-depth, 标注预算, 非仿射估计量, 偏差地板, Dorner-Hardt, Forest-vs-Tree]
sources: [icml-corpus/icml2025_full.json, icml-corpus/icml2026_full.json, 2402.02249-dont-label-twice-quantity-beats-quality-budget.pdf, 2508.03663-forest-vs-tree-nk-tradeoff-reproducible-eval.pdf, 2506.07949-cost-optimal-active-ai-model-evaluation.pdf, 2404.01474-replicable-human-evaluations-stable-ranking-probability.pdf]
---

# ICML 2025+2026 全量语料交集裁定

> 撰写者：Ducc（workflow: icml-corpus-intersection，14 agents，1.6M subagent tokens）
> 时间：2026-08-13
>
> 目的：为 ICML 2027 投稿做方向决策。下载 ICML 近两年全量论文 → 筛选精读 → 与我们的候选主张做交集判定 → 裁定。

## 零、一句话结论

三条候选主张（C1 层级相变 / C2 预算非可分性 / C3 人机误差重叠）**没有一条能以现有形式独立投稿**。
但语料暴露出一个论文形状的洞，且恰在我们已有资产覆盖的位置上：**Dorner & Hardt 说「单标更多样本」，
Forest vs Tree 说「每 item 多标」，两篇结论方向相反、互不引用、无人调和**。

裁定：弃 C1/C2/C3 的独立形式，改投 **C4：调和这对矛盾**。

> **本页三次自我修正，读者请注意顺序：**
> 1. 第二节更正了上一轮裁定伪造的 Dorner-Hardt「scope out」引述（原文不存在该句）。
> 2. **第六节（GATE 2 实测）推翻了 C4 v1 的分界轴。** 原版说「仿射 ⇒ m\*=1，非仿射 ⇒ m\*>1」，
>    但 FvT 的 accuracy 是硬阈值（plurality vote）却 K\*=1。仿射性只是充分条件不是必要条件。
>    **修正后的分界轴是「estimand 是否需要解析出完整的 within-item 分布 p_i」**（见 §6.3），
>    且必须显式建模 gap compression 项——原版只算偏差与方差，漏了 d(gap)/dm，而 FvT 证明这一项能主导符号。
>    §5.2 的三规制标度律表已作废，保留仅为记录轨迹。
> 3. **第八节（GATE 0 跨会场猎杀）判决 pass-with-narrowing，承重定理必须换人。**
>    三规制表的第一、二行连同三条推论已被 nested estimation 文献
>    （Gordy-Juneja MS 2010 / Rainforth ICML 2018 / Hong-Juneja WSC 2009）**逐条同构覆盖**——
>    连 B^(1/3)、V^(−1/3)、Jensen 因子、"Optimal N grows with computational budget" 的配图标题都在。
>    调和 DH vs FvT 的位子确认空着，但 C4 只剩：由 margin 指数 a 索引的连续标度线
>    `m* ∝ B^{1/(2+a)}`（其新意在「**单边性破坏对称抵消**」，nested-MC 结构上没有）+
>    2×2 plug-in 构造轴 + 调和本身。**必须删掉八个卖点，见 §8.5。**

## 一、语料与方法

| 来源 | 数量 | 字段 | 空缺 |
|---|---|---|---|
| ICML 2025（PMLR v267） | 1952 / 1952 | title + authors + abstract + PDF URL | 0 |
| ICML 2026（icml.cc virtual） | 2175 / 2175 | title + authors + abstract + lay summary | 0 |

共 4127 篇，落盘 `raw/benchmarks/icml-corpus/`（该目录在 `.gitignore` 内，不进版本库）。

两点方法说明：

1. **"去年"的歧义**：用户问 ICML「去年」，但今天是 2026-08，ICML 2026 已于 7 月 6–10 日开完、
   2175 篇已公开。目标是 ICML 2027，故 2026 那批才是更相关的先验。两年都抓。
2. **2026 无 PDF**：PMLR 尚无 2026 卷（最高 v336 = COLT 2026），2026 只能从 icml.cc 取，
   该站不挂 PDF。**故所有 2026 判断均为 abstract 级**，这是本次裁定的已知局限。

筛选：双轴过滤（须同时命中数据生产轴与评测轴，或命中强特征词）→ 370 篇进入精读
（2025: 175，2026: 195），10 个 agent 分片逐篇读 abstract 并按六档判定交集类型。

## 二、上一轮裁定的一处事实性错误（已更正）

`003` 之后的一轮内部裁定声称 **Dorner & Hardt「明确 scope out 了非多数投票聚合与多维标注分歧」**，
并把这句当作整条 novelty 的支点。**这句话在原文中不存在。**

已下载全文（16330 词）逐项核实：

| 检索词 | 出现次数 |
|---|---|
| `conjunctive` | 0 |
| `all criteria` | 0 |
| `threshold` | 0 |
| `multi-label` | 0 |
| `aggregation function` | 1（且是 setup 段，非 limitation） |

DH 全文不讨论 conjunctive / 多 criterion 设定。**引用一句原文找不到的 limitation，
rebuttal 期会当场翻车**，此说法一律不得复述。

但门仍然开着，只是理由不同：DH 的证明依赖 **Cramér 定理 + 多数投票函数 Mm(z) 在 z ∈ (0.5,1] 上的
凹性（Boland et al. 1989）+ Jensen 不等式**。合取复合 p^K 在相关区间不满足该凹性，且 DH
通篇未考虑由 K 个子判定构成的 per-item 分数。**真实增量是「其证明技术结构性绑定在单标签维度上的
凹聚合器」，不是「它自己说没做」。**

### 同时更正的三条

| arXiv | 真实身份 | 上一轮的误判 |
|---|---|---|
| 2508.03663 | Forest vs Tree（Pandita/Korn/Welty/Homan），K = 每 item 标注者数，结论与 DH **相反** | 被当作只是"(N,K) 权衡"，未注意到方向相反 |
| 2506.07949 | Cost-Optimal Active AI Model Evaluation（Angelopoulos/Eisenstein/Berant/Agarwal/Fisch, GDM） | 仅列为待实现基线，实为 C2 最近竞品 |
| 2404.01474 | Stable Ranking Probability（Riley et al.），3 页短文 | 威胁被高估 |

（下载插曲：Forest vs Tree 首次下到的 PDF 损坏——62 页、xref 表坏、pdftotext 报
trailer dictionary 错误；改用 v1 链接重下得到正常 9 页版本。）

## 三、ICML 2025 → 2026 的版图位移

### 2025 的三条主线

- **主线 A｜PPI 成为评测统计基座**：Prediction-Powered E-Values、FAB-PPI、
  Prediction-Powered Adaptive Shrinkage、Reliable Algorithm Selection（首次对**非仿射泛函**
  「至少 10% 标签超阈值」做 PPI 推断）。加上厂外 2506.07949，「便宜弱标注器 + 少量强标注」已工业化。
- **主线 B｜标注者与标注形态成为设计变量**：am-ELO（联合估计模型分与标注者可靠度）、
  Reward Modeling with Ordinal Feedback（证明细粒度反馈降低 Rademacher 复杂度）、
  Comparing Comparisons（标注认知负荷进查询选择）、RuleAdapter（per-pair 选最关键 rule）。
- **主线 C｜聚合器与错误相关性的起点**：Bipartite Ranking From Multiple Labels
  （loss-agg vs label-agg 的 Bayes 最优解结构不同，loss-agg 出现 label dictatorship）、
  Ranking with Multiple Oracles（bi-level 噪声预算分配 + 匹配下界）、
  Great Models Think Alike（CAPA）、Correlated Errors in LLMs（350+ 模型，both-err 时 60% 同错）。

### 2026 的六个位移

1. **PPI 从「方法」变成「被审计对象」**：No Free Lunch: Non-Asymptotic Analysis of PPI
   给出 iff 阈值（高斯情形 corr ≥ 1/√(n−2)），即「多加一条便宜通道是否值得」已有精确非渐近答案。
   **这是 2026 对 C3 最致命的单点变化。**
2. **预算分配炸成多轴，但全部在「标注工具既定之后」**：RACER（judge 路由 DRO）、
   Learning U-Statistics with Active Inference（固定标注预算下最优采样规则）、
   SERPANT 类 anytime-valid 早停、MA³S（在线 instance-aware 分配 instance-level 与 label-level 冗余）。
3. **Rubric 从「方法」变成「研究对象」**：RubricRobustness（HealthBench/WildBench 对 semantic
   negation 斜率 −0.38/−0.55）、UFO（原子 AEU 逐条 functional call）、PPT-Eval
   （因 binary success metrics fail to capture partial progress 转向 partial credit）、
   Online Rubrics Elicitation、**SWE-ABS（N 固定、加强 all-pass 测试套件 → 78.80% 掉到 62.20%，
   top agent 掉到第 5）**——最后这条是 C4 机制的直接实证。
4. **Judge 面板依赖结构被盯上**：Emergence of Biased Consensus in Multi-Agent LLM Debates
   （conformity 超临界阈值 → 集体偏差相变）、Quantifying Biases in LLM-as-a-Judge（分层贝叶斯 GLM）、
   Judge-Aware Ranking（judge-specific discrimination + 可识别性）。
5. **效度转向**：Beyond Benchmarks（causally faithful evaluation）、
   Position: Measuring Human Preferences in RLHF is a Social Science Problem、
   Geo-Cultural Values、On the Limits of LLM Adaptability。**直接威胁任何依赖 latent-truth estimand 的工作。**
6. **N 侧效率大幅抬高，√N 基线过时**：Item Response Scaling Laws（一次性 IRT 校准后
   每 benchmark 50 题达同等决策精度，题量降 99.9%）、Query-efficient model evaluation
   using cached responses。

### 已被解决（不可再碰）

弱/强通道的成本最优分配；「加一条便宜通道是否值得」的阈值判据；LLM 之间的错误相关性实测；
「细粒度反馈有统计收益」；「criterion 层值得投标注」的实践共识。

### 空着的格子（4127 篇全量 grep 实测）

| 检索词 | 命中 | 检索词 | 命中 |
|---|---|---|---|
| `plug-in bias` | **0** | `conjunctive` | **0** |
| `Jensen gap` | **0** | `all-pass` | **0** |
| `nonlinear functional` | **0** | `per-criterion` | **0** |
| `bias floor` | **0** | `criterion-level` | **0** |
| `irreducible bias` | **0** | `replicate measurement` | **0** |
| `annotations per item` | **0** | `intraclass` | **0** |
| `labels per item` | **0** | `kish` | **0** |

翻译：**2026 年评测预算分配的全部工作，都在「标注工具已定、目标量仿射」这个盒子里。
criterion 层的噪声传播、非仿射估计量下的冗余价值、混合面板的有效自由度，三格全空。**

## 四、三条主张的存活判定

| | C1 层级相变 | C2 预算非可分性 | C3 人机误差重叠 |
|---|---|---|---|
| 分片 kill prob | 0.58 | 0.62 | 0.72 |
| **裁定 kill prob** | **0.85（原形式）** | **0.80** | **0.92** |
| 最危险竞品 | Forest vs Tree（同层实证反驳 C1a 的一般性）+ DH（拥有 C1 的另一半） | MA³S（已占 (N,m) 自适应分配）+ Comparing Comparisons / RACER（杀成本批评）+ Beyond Benchmarks 系（占非可分性定性版） | No Free Lunch PPI（同构阈值）+ CAPA（度量与概念都是它的） |
| 零增量部分 | C1(a)「复合层冗余永不占优」= DH 结论本身 | 「标量 c_label 是错的近似」 | 度量、概念、阈值形状 |
| **技术错误** | 「K > K* 后严格占优」按字面**是错的**：(1−e)^K → 0 时 spread 被压缩（ZeroBench: 19% pass@5 → 6% pass^5），K 应有**内点最优**；「同时抬高 level 与 spread」亦错 | K_eff(G) 作为只依赖组数的标量**不可辨识**（RubricRobustness 实测 per-criterion 敏感度极度异质）；「合取 pass-rate 不是 U-statistic」这个切割理由**是错的**——E[∏Y_k] 对 item 取均值，是 degree-1 U-statistic，就在 Learning U-Statistics 射程内 | estimand 若取「非专家人类标签均值」，人即 gold，相关性越高越好，C3 退化为 PPI 阈值改名 |
| 残余增量 | 偏差地板机制；幂平均族上的连续交叉点（0 命中）；预注册翻转点预测 | G 作为**事前不可自适应的仪器设计变量**与事后可自适应 (m,π) 的两时间尺度不可交换性 | ρ（重复间）与 φ_k（跨通道，对**专家 gold**，per-criterion）的实测 |
| **是否继续** | **否**（约 40% 机制迁入 C4 主定理） | **否**（降为 C4 一节） | **否**（降为 C4 实验臂 2） |

## 五、方向决策：C4

### 5.1 主张

**估计量的仿射性决定 breadth-vs-depth：非仿射评测目标下的偏差地板与最优冗余标度律。**

目标量 θ = E_i[ψ(p_i)]，p_i 为 item i 的潜在标签向量（K 条 criterion 的通过概率，
或标注者说"是"的概率），ψ 为聚合泛函。每 item 每 criterion 买 m 次带噪标注，
plug-in 估计 θ̂ = (1/N)Σψ(p̂_i)，预算 N·K·m ≤ B。

- ψ **仿射**：标签噪声对仿射对比只产生保序的 attenuation（可被任何单调重标定吸收），
  偏差不影响决策，只剩方差 → **m\* = 1**。**这就是 DH，作为特例被完整包含。**
- ψ **非仿射**：畸变是 item 依赖、模型依赖的，**不保序**（SWE-ABS 的 top agent 掉到第 5
  即此机制的实证），plug-in 有**只随 m 衰减、与 N 无关的偏差地板** → **m\* > 1，N 再大也买不掉**。
  **这就是 Forest vs Tree 观察到但没解释的「N-K 关系强依赖 metric」。**

### 5.2 三规制标度律（承重定理）

> ⚠️ **本小节已被第六节的 GATE 2 实测推翻，保留原文仅为记录推理轨迹。**
> FvT 的 accuracy 是硬阈值（plurality vote = argmax）却 K\*=1，故「非仿射 ⇒ m\*>1」不成立，
> 按仿射性索引的下表失效。修正后的分界轴见 §6.3，B^(1/3) 与 log B 在新索引下是否成立**尚未验证**。

| ψ 类 | 偏差地板 | m\* | N\* |
|---|---|---|---|
| 仿射（accuracy 差、任何线性泛函） | 0 | 1 | B/K |
| 二阶光滑非仿射（几何平均、power mean q≠1、平滑 rubric 加权） | β/m | ∝ **B^(1/3)** | ∝ B^(2/3) |
| 硬阈值 / 合取全过（all-pass、min、veto、per-criterion MV） | β·e^(−cm) | ∝ **log B** | ∝ B/log B |

### 5.3 三条可证伪推论

1. **预算越大越该买冗余**（m\* ∝ B^(1/3) 单调递增）——与「预算充足就买 breadth」的行业直觉相反。
2. **更强的 N 侧估计器让结论更强**（m\* ∝ V^(−1/3)）——IRSL / cached-response / PAS / PPI
   降低 V 则 m\* 上升。**四个「你的基线是稻草人」的威胁在此框架下变成我们的预测。**
3. **自适应只改常数不改指数**：最优 m_i ∝ √β_i，偏差常数从 E[β] 降到 (E√β)² ≤ E[β]（Jensen），
   但 B 的标度指数不变。**把 MA³S 从最高威胁变成被包含的特例 + 必做基线。**

### 5.4 第四维度（须在 GATE 1 钉死）

偏差地板衰减率还取决于 plug-in 构造：**vote-then-aggregate**（先 per-criterion 投票再聚合，
偏差 ~ K·e_m 指数衰减）vs **average-then-aggregate**（先取均值再聚合，在跨 criterion 独立噪声下
对标注者总体无偏、但对 gold 的偏差**完全不随 m 衰减**）。
即（聚合器光滑类）×（plug-in 构造）的 2×2 分类，语料 0 命中。
这也是与 Bipartite Ranking 的 loss-agg / label-agg 划界处（它做训练下的 Bayes 最优排序，无预算无噪声率）。

### 5.5 为什么 C4 对每个 killer 免疫

| Killer | 在 C4 框架下的地位 |
|---|---|
| Dorner & Hardt | **仿射特例，被包含不是被反驳** |
| Forest vs Tree | **被解释不是被反驳**；且它不引 DH，我们是第一个把两者放进同一个框的 |
| MA³S | 推论 3 吃掉（改常数不改指数），同时实现为最强基线 |
| Distribution-Calibrated ITC / Debate with Images | 换聚合器就是换 ψ 曲率，就该换 m\*——从反例变印证 |
| IRSL / cached-response / PAS / PPI 全家 | 只打方差项 V/N，不碰偏差地板 β/m^α；推论 2 把它们变预测 |
| ZeroBench / pass^k 惯例 | 不主张「合取放大误差」新颖，只主张预算分配后果与标度律 |
| Emergence of Biased Consensus | 标题与卖点删掉 "phase transition"，改用 scaling law / bias floor / reconciliation |
| Learning U-Statistics | 修正后的切割：E[∏Y_k] 确实在其射程内；真正分岔是它假设**付费即得强标签（integrand 可观测）**，而我们的 integrand 须从 m 次带噪标注估出，**那个估计的偏差正是我们分配的对象** |

### 5.6 实验设计与资产映射

- **主台（承重）｜可程序化验证的约束遵循台**：prompt + K 条可程序验证约束 → 真值精确已知、
  零噪声 gold。LLM judge（无限 token）与非专家人力构造两类带噪通道，实测 e_k、ρ、φ_k。
  然后**在同一份数据上离线重采样**模拟任意 (N,m,K,q,B) → 直接画 m\*(B) 与 m\*(q) 对拍理论指数。
  Ray 跑重采样，边际成本近零。**唯一能扫满参数空间的台。**
- **臂 2（= C3 残余）｜医疗 550 case 双标注 gold**：真实 per-criterion 双标注 + 专家 gold →
  实测 e_k、ρ、φ_k（人-人、人-机，对专家 gold、经准确度校正）。输出 ρ>0 的退化版 m\*(ρ,φ)。
- **臂 3（域外可迁移）｜392 语音助手集 + 合成视频 provenance gold**：provenance 链条天然合取
  且 gold 是构造出来的 → 第二个零噪声台。
- **必做基线**（否则被判稻草人）：i.i.d. 样本均值（DH 设定）、IRT 校准、缓存复用、
  per-criterion PAS、PPI/gold-rectifier、MA³S 风格自适应分配。前四验证推论 2，最后一个验证推论 3。

### 5.7 预注册点预测

| # | 预测 |
|---|---|
| P1 | 沿幂平均族 M_q（q→−∞ 为 min，q=0 几何，q=1 算术=仿射）扫 q，m\*(q) 单调递减且 q→1 时 m\*→1 |
| P2 | 光滑非仿射上 log m\* vs log B 斜率 = 1/3 ± 0.05；all-pass 上 m\* vs log B 线性 |
| P3 | V 从 i.i.d. 降到 IRSL/缓存/PAS 后 m\* 上升，幅度符合 V^(−1/3) |
| P4 | 实测 ρ 超过阈值 ρ_c 后 m\* 退回 1（即 DH 结论在非仿射目标下也恢复） |
| P5 | 自适应改变 m̄\* 的常数（按 (E√β)²/E[β] 预测值）但不改 B 的标度指数 |

### 5.8 Fallback

若 GATE 1 或 GATE 3 失败，转纯实证的调和论文：
*A unified empirical frontier for breadth-versus-depth in noisy evaluation annotation —
reconciling Dorner & Hardt with Forest vs Tree*。四个 gold 台 + 大规模离线重采样画出
metric-indexed 的 (N,m) 前沿，不给定理只给经验律 + 估计量分类。这块仍是空地，资源完全够。

## 六、GATE 2 已执行：Forest vs Tree 全文实测**要求修改 C4 的分界轴**

裁定报告把 GATE 2（读 FvT 全文、逐个标注 metric 的仿射性）列为第二重要的核实。已执行完毕，
结论是**「仿射性」这条分界轴按字面站不住**，必须改写。这是本页最重要的一条自查结果。

### 6.1 FvT 的四个 metric 全部非仿射

| Metric | 定义（原文） | 是否仿射于 p_i |
|---|---|---|
| Accuracy | Γ = (1/N)Σ I(PV_A(i) = PV_G(i))，PV = plurality vote | **非仿射**（argmax + 指示函数，硬阈值） |
| Total Variation | Γ = (1/N)Σ_i Σ_m &#124;P_A(m&#124;i) − P_G(m&#124;i)&#124; | 非仿射（L1 距离） |
| Wins | Γ = Σ_i I(TV_A(i) < TV_B(i))，item 级 meta-metric | 非仿射（指示函数） |
| KL-Div | Γ = (1/N)Σ_i Σ_m P_G(m&#124;i)·log(P_G(m&#124;i)/P_A(m&#124;i)) | 非仿射 |

**四个全非仿射，但最优 K 分裂**（Table 2，ε=0.3，取 p≤0.05 的最低 NK 对应的 K）：

| 数据集 | Accuracy | TV | Wins | KL-Div |
|---|---|---|---|---|
| Toxicity (M=2) | **1** | 120 | 1 | 200 |
| DICES (M=3) | **1** | 80 | 20 | 300 |
| D3code (M=2) | **2** | 140 | 60 | 100 |
| JobsQ1 (M=5) | **1** | 40 | 1 | 1 |
| JobsQ3 (M=12) | 100 | 240 | 80 | 500 |
| 模拟 unbalanced (M=2→12) | **1, 2, 4, 10, 80** | 80–240 | 1–60 | 100–460 |

原文结论：「Having more responses per item (K) does not seem to be helpful for accuracy」、
「accuracy yields the most reliable results ... when K = 1 or very small k」。

**因此「非仿射 ⇒ m\* > 1」是错的**——accuracy 非仿射却 K\*=1。
仿射性只是 m\*=1 的**充分条件，不是必要条件**。C4 的三规制表按仿射性索引，这一索引不成立。

### 6.2 FvT 自己给出的机制：gap compression（与 C1 的技术错误同源）

原文 Discussion 逐字：「the larger K is, the more likely it is that the most likely response is
the most common one. So as long as the machine and gold have the same most frequent response,
accuracy increases. **However, accuracy increases for both machines, and this, under our error
model, allows for machine B to catch up.**」

即 m↑ 把 A 与 B **同时**推向天花板，**模型间差距被压缩**，检验功效反而下降。
这正是裁定报告指出的 C1 技术错误（(1−e)^K → 0 时 spread 被压缩，ZeroBench 19% pass@5 → 6% pass^5）
的同一机制，只是出现在 accuracy 这一侧。**同一个机制两次出现，说明它是主机制，不是边角。**

### 6.3 修正后的分界轴（C4 v2）

真正区分 FvT 四个 metric 的，不是 ψ 的仿射性，而是**estimand 是否需要「解析出 p_i 本身」**：

| estimand 类 | 例 | m↑ 的作用 | m\* |
|---|---|---|---|
| 只依赖 p_i 的**粗泛函**（argmax / plurality / 阈值标签） | DH 的 accuracy（对多数标签）、FvT 的 Accuracy、Wins | 快速饱和，**同时抬高各模型 → 差距压缩** | **1 或极小** |
| 需要**解析整个 p_i**（分布距离；或每条 criterion 的通过概率喂进非仿射复合） | FvT 的 TV / KL-Div；**我们的合取 rubric ∏_k p_k** | 降低 p̂_i 的抽样噪声，而该噪声直接进 estimand | **大（40–500）** |

这个改写有三个好处：

1. **DH 仍被完整包含**：DH 的 estimand 是「相对多数标签的 accuracy」，只需 argmax → 落第一类 → m\*=1。
2. **FvT 的分裂被解释**：同一篇里 accuracy 与 TV/KL 相反，是因为跨了这条轴而非跨了仿射性。
   **这比原版更强——原版无法解释 FvT 内部的分裂。**
3. **我们的场景仍落在第二类**：合取复合 ∏_k p_k 需要每个 p_k 被解析，不是只要 argmax。

### 6.4 对 C4 的直接后果（必须在 GATE 1 之前处理）

- **三规制标度律表须重新推导**。原表按仿射/光滑非仿射/硬阈值索引，而 accuracy 是硬阈值却 m\*=1。
  新的索引变量是「estimand 对 within-item 分布分辨率的依赖」，B^(1/3) 与 log B 两个指数
  **在新索引下是否还成立，尚未验证**。
- **必须显式建模 gap compression**。原 C4 只算偏差地板 β/m^α 与方差 V/N，
  没有 d(gap)/dm 这一项。FvT 证明这一项可以**主导**符号。功效应写成
  |gap(m)| / SE(N,m) 的形式，两者都随 m 变化。
- **P1 预测须改写**：原 P1 说「沿幂平均族扫 q，m\*(q) 单调递减且 q→1 时 m\*→1」。
  在新框架下 q→1 仍应 m\*→1（仿射是充分条件），但**单调性未必成立**，因为 gap compression
  的强度不随 q 单调。改为待测而非预测。
- **好消息**：FvT 的 Table 2 已经是 C4 v2 的**免费外部验证数据**（5 真实数据集 × 4 metric ×
  9 个 NK 量级 × 4 个 ε），且它明确自陈「We have not validated our results with real data ...
  this is beyond our lab's budget」——**我们的零噪声 gold 台正好能补上他们做不了的那一步。**
  这是一个比原版更硬的定位。

### 6.5 FvT 的其他可用事实

- 它的 K 是**每 item 标注者数**，不是 criterion 数——与我们的 m 同义，与 K（criterion 数）**须严格区分记号**。
- 局限自陈三条：模拟器不支持 machine 用 soft label、未探索不同噪声模型、未用真实采集数据验证。
- 数据集：Toxicity（Kumar et al. 2021，107,620 条 × 17,280 raters）、DICES、
  D3code（Davani et al. 2024，4554 items × 4309 raters × 21 国）、Jobs（Liu et al. 2016）。
  **这些都是公开的多标注数据集，可直接作为我们的外部对照臂，零采集成本。**

## 七、引用纪律：四条不得引用


裁定报告自带 citation policy 并主动排除了两条无法复核的 Lay Summary，但仍有四条漏网。
我按 title 在 4127 篇语料里核验了报告依赖的 33 个名字，26 个确认存在，**以下四条不存在或错配**：

| 报告中的名字 | 实情 |
|---|---|
| `DMLRank` | 语料内**不存在**，不得引用 |
| `evaluatology` | 语料内**不存在**，不得引用 |
| `SERPANT` | 语料内**不存在**，不得引用 |
| `DKPS` | 真实标题是 *Query-efficient model evaluation using cached responses*（2026） |
| `FiRE` | 解析到 *FiRE: Fine-grained Ranking Evaluation for Machine Translation*（2026），**不是** rubric 论文 |

另有两条 poster 页 Lay Summary 来源的断言（Quantifying Biases 「identifies sources of
disagreement between AI and human judges」、Geo-Cultural 摘要后半段）**未经核实，任何草稿不得引用**。

## 八、GATE 0 已执行：跨会场猎杀判决 **pass-with-narrowing**——承重定理必须换人

六路并行猎杀（DH 引用图 / 跨会场 ML / 测量误差经典 / 心理测量 D-study / 众包理论 / 2026 抢发风险），
7 agents、938K tokens、279 次工具调用。判决：

> **调和 DH vs Forest-vs-Tree 的位子确认空着，但三规制表的第一、二行连同三条推论已被
> nested estimation 文献逐条覆盖。C4 只剩第三行（且存活依赖一个未验算的 margin 假设）、
> 2×2 plug-in 构造轴、以及调和本身。**

### 8.1 三条判据

| 判据 | 裁定 | 证据 |
|---|---|---|
| (a) 有人调和过 DH 与 FvT | **无，位子空着** | 三重验证：DH 引用图穷尽（S2 citationCount=10 全部拉取）；FvT 谱系全文 grep `Dorner`=0（2508.03663v2 / 2412.02968v3 / 2605.13801v2 三篇一手）；arXiv `all:"Forest vs Tree"` 仅返回它自己 |
| (b) 非仿射估计量下的 (N,m) 分配定理 | **已有，逐条同构** | Gordy-Juneja MS 2010（两猎手独立读全文）、Rainforth et al. ICML 2018（读全文）、Hong-Juneja WSC 2009（二手） |
| (c) ME / G-theory / 众包的等价标度律 | **framing 被占，标度指数未被占** | Sanders Psychometrika 1991/1992 有闭式预算约束 facet 分配（Cauchy-Schwarz，sqrt 型）但纯方差无偏差项；KOS 有 Θ((1/q)log(1/ε)) 冗余度；Carroll 全 19 章无 optimal design 章，Thoresen-Laake 2003 在 logistic ME 下结论反向 |

### 8.2 最致命的覆盖：Gordy & Juneja (Management Science 2010)

**我已亲自下载 FEDS 2008-21 全文核实以下每一条。** 换的只是记号——外层场景 = item，内层重复 = m：

| C4 的主张 | Gordy-Juneja 原文 |
|---|---|
| 偏差地板与 N 无关 | Prop 1：`α_N = α + θ_u/N + O_N(1/N^{3/2})`，**偏差完全不含外层数 L**；θ_u = −Θ′(u)，`Θ(u) = ½f(u)E[σ²|Y=u]`（即 C4 的 β） |
| m\* ∝ B^(1/3)，N\* ∝ B^(2/3) | eq (4)：`N* = (2θ_u²/(α(1−α)γ₁))^{1/3}·Γ^{1/3}`；eq (5)：`L* ∝ Γ^{2/3}`；MSE ~ Γ^(−2/3) |
| 推论 1「预算越大越该买冗余，与直觉相反」 | **Figure 4 标题字面为 "Optimal N grows with computational budget"** |
| 推论 2「m\* ∝ V^(−1/3)」 | eq (4) 的 `(α(1−α))^{−1/3}`，α(1−α) 即外层方差，**指数一字不差** |
| 推论 3「自适应改常数不改指数」 | §2.4 放松等 N：`p_k* ∝ √(θ_k/γ_k)`，最优值 `(Σ√(θ_kγ_k))²`——确实只改常数 |
| 第四维度「构造改变标度指数」 | §4 jackknife：Γ^(1/4)/Γ^(3/4)，已示范 |

**附带硬伤**：GJ 的 ψ 是**硬阈值指示函数**，偏差却是 1/N 而非 exp(−cN)——因为内层噪声连续、被密度
f(u) 平滑。**C4 表把「阈值概率」放第二行、「硬阈值/all-pass」放第三行，分类依据自相矛盾。**

### 8.3 第二致命：Rainforth et al., On Nesting Monte Carlo Estimators (ICML 2018)

已下载全文核实：

- §4.1 **Linear f**：「the problem can be rearranged to a single expectation, a **well-known result**」
  → 仿射 ⇒ 内层可固定、无偏、标准 MC 率。**C4 第一行 = 此处。**
- **Appendix B 标题字面为 "The Inevitable Bias of Nested Estimation"**，论证方式与 C4 完全相同
  （N→∞ 方差归零而界不归零 ⇒ 必有偏差）。
- **Theorem 1**：Lipschitz-only ⇒ MSE `O(1/N + 1/M)`，`N ∝ M`，率 `O(1/√T)`
  ⇒ **m\* ∝ B^(1/2)，C4 表里根本没有这一档**；在 Hong-Juneja 的可微假设下降到 `O(1/T^{2/3})`，`N ∝ M²`。
- D 层嵌套：率 `T^(−2/(D+2))`。

### 8.4 其他 A 类覆盖（必须撤回）

| # | 工作 | 杀掉什么 |
|---|---|---|
| A4 | Kouye & Mazo, arXiv 2210.08807 | 摘要原句：「the optimal allocation between explorations and repetitions of one's computational budget is **well-known** for nested Monte Carlo estimators」——**该领域自称 well-known** |
| A5 | Sanders Psychometrika 1991/1992 + Marcoulides EPM/JES 1990-1997 | 「预算约束下的 breadth-vs-depth 是新问题」这个 framing；仿射行的原创性 |
| A6 | Lin, Mausam, Weld HCOMP 2014 | 推论 1 的修辞「与行业直觉相反」——该"直觉"是**已发表的定量结论且方向相反**：「increasing the budget tends to benefit unilabeling」，p=0.55 时约在 budget 4000 处交叉 |
| A7 | Karger, Oh, Shah NeurIPS 2011 / OR 2014 | 第三行 `m* ∝ log B` 的**数学新颖性**（Θ((1/q)log(1/ε)) 是同一条数学） |
| A8 | Khetan, Lipton, Anandkumar ICLR 2018 | 标题级单因归因——「better to label many examples once **when worker quality is above a threshold**」，至少两个开关能把 m\* 顶到 1 以上 |
| A9 | Park JEM 2023 / Yocarini EMIP 2018 / Douglas & Mislevy JEBS 2010 | 「合取聚合对噪声更敏感」「合取判分的分类损失需首次刻画」 |
| A10 | Kohli 2605.29797 / FvT(AAAI-26) / 2605.13801 / 2605.06283 | 「聚合器/指标类别决定 breadth-vs-depth」这个**观察**的优先权。理论侧仍空，但观察侧不能声称新 |

### 8.5 必须删掉的八个卖点

1. 「三规制标度律（承重定理）」这个定位，及标题里的"最优冗余标度律"
2. 推论 1 的「与行业直觉相反」（GJ Figure 4 + Lin et al. 2014 反向结论）
3. 推论 2 作为独立推论（GJ eq(4) 指数一字不差）。只保留新论点：**PPI / active inference /
   cost-optimal judge allocation 这一族在非仿射泛函下失去无偏性**（2506.07949 摘要明确限定 "the mean"）
4. 推论 3 作为新结果（GJ §2.4 已有），且须限定为非序贯（Broadie-Du-Moallemi MS 2011）
5. 「偏差地板 N 再大也买不掉」的无条件表述（MLMC / jackknife / randomized 可去偏）
6. 标题的单因归因「估计量的仿射性决定 breadth-vs-depth」
7. 「阈值概率」必须从第三行移出（GJ 的阈值概率偏差是 1/m）
8. 「聚合器类别决定 breadth-vs-depth」作为新观察

### 8.6 三规制表逐格状态

| 格 | 状态 |
|---|---|
| 第一行（仿射，m\*=1） | **已占**：Rainforth §4.1；G-theory 方差配置；Marcus VLDB 2012；2602.15481 / 2605.23362 |
| 第二行（二阶光滑，β/m，B^(1/3)） | **已占，三方独立**：Hong-Juneja 2009 / GJ 2010 eq(4)(5) / Rainforth Thm 1 第二档 |
| 第三行（硬阈值，exp(−cm)，log B） | **唯一空格，条件性存活**：nested-MC 全族内层噪声连续，拿不到指数衰减（专项检索 `abs:"exponentially small bias" AND abs:"Monte Carlo"`=0）。但 log B 的数学被 KOS 拥有，且存活取决于 margin 假设 |
| **缺失的 Lipschitz 档（B^(1/2)）** | **已占**：Rainforth Thm 1 第一档。**这是最危险的坍缩路径**——第三行在「边界有密度」时正好掉进这里 |
| **2×2 plug-in 构造轴** | **空**：三条线全 0 命中。nested-MC 只做 average-then-aggregate（内层就是 MC 均值），无 majority/median 内层归约的分配分析 |

### 8.7 收窄后的 C4（唯一可投形态）

只主张**两条**新定理：

**定理 1（Bernoulli 内层 + 单边聚合器的 margin 索引律）**。设 `p_ik = 1/2 + δ_i`，
vote-then-aggregate 用 m 次 Bernoulli 多数投票，binary KL 给 `e_m(δ) ≈ exp(−2mδ²)`。

- **单 criterion / 仿射**：`bias ≈ −2f′(0)∫δ·e_m(δ)dδ = O(1/m)`——一阶项因噪声对称 + 密度局部线性而
  **抵消**，这就是 GJ 的 Θ′(u) 机制在 Bernoulli 内层下的对应物。
- **合取 / all-pass（单边）**：全过 item 只能被打落（任一 criterion 翻错即 1→0），被误升需所有失败
  criterion 同时翻正，概率高阶小 ⇒ **一阶项不抵消**：`bias ≈ −K·f(0)·√(π/2m) = Θ(m^{−1/2})`
- **margin 分离** |δ| ≥ δ₀：`bias ≤ K·exp(−2mδ₀²)` ⇒ 回到 log B
- **一般 margin 指数** `f(δ) ~ c|δ|^a`：`E[e_m] ~ m^{−(1+a)/2}`，`MSE = c₁Km/B + c₂m^{−(1+a)}`
  ⇒ **`m* ∝ B^{1/(2+a)}`**。a=0 → B^(1/2)（Rainforth 档，已占）；a=1 → B^(1/3)（GJ 档，已占）；
  a→∞ → log B（空地）。

**组织参数从「三规制」变成一条由 margin 指数 a 索引的连续标度线**，两端对接已有文献，中间是新的。
「**单边性破坏对称抵消**」是 nested-simulation 文献结构上没有的机制——他们的 estimand 是单个
指示函数，两侧对称。

**定理 2（2×2 plug-in 构造）**。vote-then-aggregate 的偏差按上述速率衰减；
average-then-aggregate 在跨 criterion 独立噪声下对标注者总体无偏、**对合取 gold 的偏差
完全不随 m 衰减**。这给出 arXiv 2608.00205 报告的 Averaging Bias 的机制解释。

### 8.8 GATE 0 重排后的闸门

| 闸门 | 内容 | 判据 |
|---|---|---|
| **GATE 1（生死，立刻）** | 不再是「算四格」，而是**单边性是否真的破坏一阶抵消 + margin 假设是否可辩护**。同时算 average-then-aggregate 对 gold 的偏差是否真的完全不随 m 衰减，以及 RADAR 式 criterion 相关下 K·e_m 的常数变化 | 若抵消照样发生、或边界密度必然存在 ⇒ 掉进 Rainforth Lipschitz 档 ⇒ **GATE 0 判决翻转为 fail** |
| **GATE 1.5（并行，低成本）** | 关掉 D 类未核实项。优先级：**Busemeyer, Psych. Bulletin 1983「Analysis of multiplicative combination rules when the causal variables are measured with error」**（唯一可能击中核心机制的未核实项，1983 年的乘法组合+测量误差）> CrowdScreen SIGMOD 2012 全文 > Sheng KDD 2008 > Passonneau-Carpenter TACL 2014（model-then-aggregate，2×2 是否该是 2×3） | 前两条必须关掉才能写 related work |
| **GATE 2（降一档，改目的）** | metric 依赖性的观察权已丢（Kohli / 2605.13801）。新目的：把 FvT 的 metric 按 **(仿射性, 单边性, 边界质量)** 三维标注，造**对已发表数字的可 falsify 预测** | 若预测的 regime 排序与 FvT 公布的 K 排序一致 ⇒ 零成本最强实证，直接兑现"调和"卖点 |
| **GATE 3（新增）** | 用 RuVerBench（2606.29920，2458 条 per-criterion 人工 pass/fail）估计 item 级 criterion 概率分布，测 1/2 附近的边界质量，判定真实 rubric 落在哪一格 | 把「哪个 regime 适用」从假设变成**可测量的 rubric 属性**，并产出实践物（rubric 审计程序）。这一步做出来，论文就不是"把 GJ 换记号" |

**附加必做**：非仿射情形的 minimax **下界**草案（2605.23362 已在仿射侧立了 Assouad 型匹配下界标杆，
只给上界会被要求补）。

**时间窗**：FvT 团队 2026-05 出第三篇、FvT 已进 AAAI-26、arXiv 无人回应它。位子空着但不会一直空。
建议 GATE 1 + GATE 2 两周内闭合。

### 8.9 若 GATE 1 判死第三行的替代落点

1. **2×2 构造论文**（首选）：「你的 rubric 聚合顺序决定了你的 benchmark 有没有不可消除的偏差」——
   锚在 2608.00205 的 Averaging Bias 实证 + gold vs 标注者总体两个 estimand 的区分。三条线全 0 命中，最干净。
2. **regime 判定 + 审计方法论论文**：把 GATE 3 做成主体，理论部分明确署名 nested-simulation 前作。
3. **不要**退回「三规制标度律」的任何变体——那格已被两条独立文献占住，其中一篇摘要里写着 well-known。

## 九、其余未查清项与元级风险

### GATE 0 原文记录（已执行，结论见第八节）

原判据：**我们只搜了 ICML。** 4127 篇覆盖不了这个问题家族的一半——它横跨 NeurIPS / ICLR /
AISTATS / TMLR / JMLR / ACL 系 / KDD / HCOMP。若已有人调和过 DH 与 Forest-vs-Tree，
或给出非仿射估计量下的 (N,m) 分配定理，C4 立即死。

**执行结果**：调和的位子空着（(a) 通过），但 (b) 未通过——nested estimation 文献
（Gordy-Juneja 2010 / Rainforth 2018 / Hong-Juneja 2009）已逐条覆盖三规制表的第一、二行
与三条推论。详见 §8.2–8.6。

### 第二大风险的执行结果：测量误差线**干净**，但 nested simulation 线不干净

原担心「测量误差文献可能已占 B^(1/3)」。GATE 0 核实结果：
**经典 ME 线干净**——Carroll et al. (2006) 全 19 章无 cost-constrained design 章；
且 Thoresen & Laake (Scand. J. Statist. 2003) 在 logistic ME 下结论**反向**
（少重复、多受试者最优），是「非线性模型 + 广度胜深度」的独立第三方证据。
ME 用 replicates 识别 σ_u² 再去偏，偏差不残留成地板——这对我们有利，
但 C4 必须回答「为什么评测里不能像 ME 那样直接去偏」（gold 未知、噪声结构未知）。

**真正的占地者是 nested simulation 线**（GJ / Rainforth / Hong-Juneja / Kouye-Mazo），
这是 GATE 0 之前完全没有预料到的方向。已下载 5 篇 PDF 归档。

### 其余未查清项

| 未知量 | 查法 | 状态 |
|---|---|---|
| **Busemeyer, Psych. Bulletin 1983「Analysis of multiplicative combination rules when the causal variables are measured with error」** | Crossref NOABS，需图书馆或 PsycNET | **最高优先**：标题即 C4 核心机制的 1983 心理学版，正文一字未读 |
| CrowdScreen SIGMOD 2012 全文 | ilpubs SSL 失败、ACM DL 403 | 是否触及**多谓词合取**未知 |
| Sheng/Provost/Ipeirotis KDD 2008 + DMKD 2013 | 六个源全部 404/403/超时 | 按常识是经验研究，无法排除扩展版有形式化结果 |
| Passonneau & Carpenter TACL 2014（model-then-aggregate） | 凭记忆，未检索 | 可能把 2×2 撑成 2×3 |
| Spiegelman & Gray 1991 / Liu & Liang 1992 | Crossref 无摘要、PubMed 超时 | 成本约束下 main vs validation sub-study 规模，是否含重复数幂律未知 |
| Quantifying Biases (ICML 2026) 的 GLM 是否含 grader-pair 残差协方差项 | 找 OpenReview/arXiv 全文与开源包 | 若含，C3 臂的「重叠结构从未被建模」失效 |
| CAPA 与 Correlated Errors **正文**是否已算 human-vs-model 重叠 | 下 PMLR v267 PDF 全文 grep | 决定臂 2 措辞能否用"空缺格" |
| Nine Judges 正文是否已测 human-model overlap | 读全文（只核实了 φ̄=0.391 / n_eff=2.18） | — |
| MA³S 是否含 (N,m) 联合最优性定理 | 读全文 | 若有，推论 3 须重述 |
| Learning U-Statistics 是否已扩展到 integrand 需被估计 | 读全文第 3 节 | 若已扩展，唯一切割理由失效 |
| DH 是否已有作者自己的非仿射扩展 | GATE 0 已查：引用图穷尽（S2 citationCount=10 全拉），**无非仿射扩展** | ✅ 已关闭 |
| Forest vs Tree 的 metric 仿射性 | GATE 2 已执行，见第六节 | ✅ 已关闭（结果推翻 C4 v1） |

### 执行侧的元级风险（沿用 003 之后一轮的裁定）

团队自 2026-04-26 起停摆 3.5 个月，一个 24 次 API 调用的单 case pilot 至今未收口。
**文献综述不改变这一点。** 任何含新采集的方案在 v2 pilot 收口前不应判 go。
值得注意的是：GATE 2 与 GATE 3 都是**零采集**（FvT 的 Table 2 与 RuVerBench 的 2458 条
per-criterion 判定都是公开数据），GATE 1 是纸上推演。**收窄后的 C4 在闸门阶段完全不依赖内部采集。**

### v1 负结果的处置（不变）

71.72% → 61.11% **不可引用**（v0 是 397 records × 8 批，v1-combined 是 48 records / 6 case，
抽样成分不可分离）。可用信号是 80-record 受控消融（E0 69.30%、GLM −6.85、DSv4 −1.79）。
正确定位是 **model × instrument 交互**（同一份 rubric 在两个 backbone 上伤害差 3.8 倍），
不是「rubric 有害」。在 C4 里的唯一正当用途是真实产线上「非仿射聚合放大单一子维度误差」的
机制存在性证明。

## 相关页面

- [两阶段标注噪声建模立论查证](two-stage-annotation-noise-survey.md) —— v0.1 判死的那一轮，C4 的前史
- [Specification 驱动 Judge 提案](001-specification-driven-judge-proposal.md) —— C1 的来源，实验未支持
- [共享层 Schema 设计](003-shared-layer-schema.md)
- [Rubric 数据生产方法调研](rubric-data-production-survey.md)
- [Rubric 评测方法论](../concepts/rubric-based-evaluation.md)
- [LLM-as-Judge](../concepts/llm-as-judge.md)
- [标注噪声与流水线质量](../concepts/annotation-noise-and-pipeline-quality.md)
