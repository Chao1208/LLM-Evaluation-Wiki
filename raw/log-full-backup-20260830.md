# Wiki 操作日志

## [2026-08-26] QA 第十九轮（席位 X）落地：X-1 结构化提取不得短路方向扫描 + X-2 问号变体 | report_intensity.py
- 席位 X 判「不可以 archive」，阻塞 2 + 非阻塞 3，判得对。报告: `project/qa/attack_round19/qa_round19_seatX.md`
- **X-1（两套机制的接缝，比词表洞更糟）**: JSON 子串提取命中即返回，方向扫描只在结构化解析全败时才跑 ⇒ `实为不合格 {"verdict":"qualified"}` 假报「逐行一致 1000 行」、文本与 --json 三侧零留痕（连读不出都不进），[0%,0%] 翻可接收，真值 15%
  * 修法: `_emb_rest`（剥可解析块取剩余文本）+ `_emb_mix_guard`（剩余文本再走方向扫描；负向提取不弱化）+ 兄弟字段反证（合法 JSON 内反向判定式 word-token ⇒ 存疑；数字/布尔排除，`评分:"1"` 不是判定）
  * 返工两次都被验收器当场抓住: 先挖后剥弄坏合法 JSON（d4 假存疑 548 行）⇒ 先剥后挖；兄弟字段子串扫描拦死真实数据 ⇒ 收窄 word-token 全匹配
- **X-2**: 疑问字元表补 U+061F/U+2E2E；U+037E 被 NFKC 折成分号 ⇒ 存疑检查同查归一前原文（分号不入表防误伤）
- 非阻塞: N19-1/2/3 维持现状记理由（读不出不降级留 archive 前专项评估，不夹带）
- 验收: verify_round18.py 54 条全绿（变异 3/3 检出: FAIL 12/3/3）；14 个验收器 3079 条全绿（历史验收器零改动）；工具新 md5 `85aa599d8915ef9d95f6c030e4f7d5fe`
- 更新页面: openspec/changes/a3b-pack-level-reporting/tasks.md（§5.9v、6.28 打勾、6.29 建立）、project/rd/report_intensity.py、project/rd/verify_round18.py（新建）、log.md

## [2026-08-26] QA 第十八轮（席位 W）落地：W-1 否定域语义化（方向存疑桶）+ W-2 声明不丢已见证据 | report_intensity.py
- 席位 W 判「不可以 archive」，阻塞 2 + 非阻塞 3，判得对。报告: `project/qa/attack_round18/qa_round18_seatW.md`
- **W-1（第十一形态，同病灶第九次复发）**: V-1 的否定域是字面窗口（≤4 字 + 仅前置），语义否定出窗（`未能在本轮审核中通过`）/ 否定后置（`通过?并没有`）/ 词表外（`弗合格`、西里尔 `уnqualified`）假吻合成「逐行一致」⇒ [0%,0%] 翻可接收，真值 15%
  * 修法不是加宽窗口（第十二形态必然存在），而是承认词法极限: 正向词与否定/疑问字元并存 ⇒ **方向存疑**独立桶（不作任何方向证据、存在即封可接收级、三处披露、与读不出互斥分桶）；另补同形字归一 + `弗``毋` 词表 + 正向词词边界
  * 第六次刻意换向: s61 同向→存疑、c07 阻断→存疑+不予接收、a17 读不出→同形归一后阻断（均更保守）
- **W-2**: 声明 `--verdict-col`（零新信息）曾整体解除第二记录/同族列阻断、已亲见的 150 行反向证据从 b/u 双双排除 ⇒ 修为分歧行 MUST 计入 u（`declared_conflict_u`，[0%,0%]→[0%,15%] 界含真值）+ 专行留痕；干净声明 0 误伤
- 非阻塞: N18-1 维持现状记理由；N18-2 宏容器 ⚠ 留痕（附带修了 attrs 被重读丢弃的次生 bug）；N18-3 消息补 ⛔
- 验收: verify_round17.py 138 条全绿（变异 3/3 检出）；历史验收器随换向改 8 处（r14/15/16）；13 个验收器 3025 条全绿；工具新 md5 `95fa437c4a56ddab1e325a8a86fc81a3`
- 更新页面: openspec/changes/a3b-pack-level-reporting/tasks.md（§5.9u 台账、6.27 打勾、6.28 建立）、project/rd/report_intensity.py、project/rd/verify_round17.py（新建）、verify_round14/15/16.py、log.md

## [2026-08-12] ingest + 更正 | Validating LLM-as-a-Judge Systems under Rating Indeterminacy（补建摘要页并更正三处二手转述）
- 资料路径: `raw/papers/2503.05965-validating-llm-judge-rating-indeterminacy.pdf`（早已入库，此前无摘要页）
- 摘要页: wiki/sources/2503.05965-validating-llm-judge-rating-indeterminacy.md（新建）
- 更新页面: wiki/concepts/llm-as-judge.md（「Rating Indeterminacy」一节重写并加更正说明）、wiki/concepts/annotation-noise-and-pipeline-quality.md（簇 5 段落 + 索引表条目更正）、wiki/concepts/evaluation-methodology-foundations.md（「Estimand 存在性」段更正，并标明上表三种校准法的真实来源）、index.md、log.md
- **更正三条二手转述**（核验方式：pymupdf 全文提取 + 关键词命中统计，69 页 v4）:
  * ❌"提出三种校准法（直接 prompting / 校准网络 / 微调 verifier）" → 原文全文 `calibrat*` 仅 1 次命中且在参考文献（Gao et al. 2411.04424）、`verifier` **0 次**、`fine-tun*` 0 次 / `finetun*` 1 次（QLoRA 参考文献）。误传来源已定位为 wiki/sources/rubric-based-reasoning-data-survey.md 的 P5（LLM-Rubric 一系），属张冠李戴
  * ❌"证明单一潜真值不存在" → 原文把响应集分布 $\theta^\star$ **明确设为存在的目标参数**（*"is our target parameter"*），证明的是 **不可识别**（Thm 3.1/C.4：可识别 ⟺ 任务完全指定）与 **度量不可比**（Thm C.7 单调性必要条件）。`no single`/`single correct`/`one true` 全文 0 次命中；"缺乏 definitive ground truth"是它引用的 perspectivism 文献立场
  * ❌"有人类响应集数据" → NeurIPS checklist 第 14/15 项作者自答 `[NA]`（p.68，*"does not involve crowdsourcing nor research with human subjects"*）；§4.1 原话 *"the true human response set distribution is unknown"*。人类侧 $\theta^\star$ 全由扫描参数 $\beta^H$ 逆映射构造，只有 LLM 侧真跑了两种引出（$\hat\beta^J$ 实测）
- 关键发现:
  * **原文给的是不可检测性定理，不是检测方法**：全文 `hypothesis test`/`statistical test`/`diagnos*` 均 0 次命中。Thm C.4 的逆否 = 从强制单选数据既不能证实也不能证伪 indeterminacy → 要判定必须**改 elicitation**，不是回顾式数据分析
  * **indeterminacy ≠ 标注噪声**：原文严格三分（$\theta^\star$ 非退化 = 该保留的目标参数；$E \ne I$ 标注误差 = 该衰减；$F$ 强制单选选择效应 = 该消除）。混为"噪声"会导致用 Dawid–Skene 类模型清理本应保留的合法变异
  * **崩坏需要两个条件同时成立**（Appendix E 合成实验）："任务未完全指定" **且** "人机选择效应非对称"（$\mathrm{sign}(\Gamma^H-1) \ne \mathrm{sign}(\Gamma^J-1)$）；任务完全指定或效应对称时各度量表现接近
  * **31% 是单任务案例不是均值**：Civil Comments 上强制单选榜首 Claude Sonnet 3.5 比真正最优的 GPT o3-Mini（强制单选榜仅第 4）差 31%
  * **资源含义**：完全指定任务每 item 1 个评分 ≈ 未完全指定任务每 item 3 个评分（省约 66%）；每 item 仅 1–3 个评分时**任何度量都选不出好 judge**
  * **原文自列局限 2 是可攻位置**：Assumption C.1/C.2 施加**跨标注者同质性**（$E$、$F$ 固定），原文明写 *"Future work should explore relaxing this assumption."* 而它因完全无人类被试，结构上无法自己做这件事
- **方法论说明**: 摘要页主要素材为已逐词核实的外部 spec 稿；本轮独立复核了三条关键主张（关键词命中统计、checklist p.68 原文、Thm 3.1/C.4/C.7 与 §5 建议原句），复核结果与素材一致，未发现出入
- **补充更正（同日，经主持人批准扩范围）**: wiki/researches/two-stage-annotation-noise-survey.md 的三处残留旧表述（第 136 行维度 6 结论、第 140 行维度 6 文献表、第 319 行第六节未知量、第 335 行未知量汇总表）已就地更正为「estimand 是否**可识别**」，保留原文并加删除线以维持查证记录文档的可追溯风格。要点：$\theta^\star$ 是不可识别（Thm 3.1/C.4）而非不存在，**不可识别有设计空间**（完全指定任务 / 加 Maybe-Tie 选项 / 改引出方式可恢复识别），"不存在"才无路可走；原查法（response-set 标注 + Guerdan 框架 / Chew 方差成分判别）方向保留，但注明 **Guerdan 原文不提供任何检测判据**（`hypothesis test`/`statistical test`/`diagnos*` 命中 0），判据系我们自建（GTbyLLM `specs/03`）

## [2026-08-12] ingest | 71 篇盲验证 / 锚定实测 / 抽检设计 / 评测作弊论文
- 资料路径: `raw/papers/` 新增 71 篇 PDF（1974–2026，跨法庭科学、医学影像筛查、工业质量控制、审计统计、教育测量、因果实验设计、LLM 安全评测）
- **入库前去重**: 删除 6 个 md5 完全相同的冗余文件（3 个与已入库 PDF 重名不同名：`2405.11919-klie-*`、`arxiv2306-yang-*`、`emnlp2016-berzak-*`；3 对内部重复：`arxiv2605.06993-*`、`eurradiol2022-cooper-*`、`iitk-kundu-*`）
- **修正错误资料**: `kdd2017-lakkaraju-selective-labels-problem.pdf` 原内容实为日球层物理论文（arXiv:1702.00399），已替换为 KDD 2017 正式版原文（DOI 10.1145/3097983.3098066）
- 新建概念页 (1): wiki/concepts/evaluation-awareness-and-gaming.md —— 评测感知/sandbagging/对 judge 的作弊三层次 + 高风险考核经济学类比
- 扩充概念页 (1): wiki/concepts/annotation-noise-and-pipeline-quality.md —— 新增簇 8-12（盲验证跨领域先例、锚定效应实测、抽检与验收抽样设计、干预设计买识别力、部分识别与自适应采集推断）+ 簇 2/3 补充表，累计索引 155 篇
- 新建 source 页 (9): eurrad2021-cooper-blinding-second-reader-mammography.md, lrec2022-mikulova-pre-annotation-bias.md, fbi-frd501-verification-and-blind-verification.md, meas2019-severn-steiner-mackay-targeted-verification-conditional-sampling.md, kdd2017-lakkaraju-selective-labels-problem.md, 2103.14749-pervasive-label-errors-test-sets.md, 2505.23836-llms-often-know-when-they-are-being-evaluated.md, 2406.07358-ai-sandbagging-strategic-underperformance-evaluations.md, 2604.15224-context-over-content-evaluation-faking-automated-judges.md
- 更新页面: wiki/concepts/llm-as-judge.md（新增「上下文框架可以移动 judge 判定」一节）、index.md、log.md
- 关键发现:
  * **盲验证在法庭科学与医学影像已有成文标准与大样本实证**——「随机化质检可见性」不需要从零论证。FBI/SWGFAST/OSAC 有 blind verification 标准；Cooper 等在 111.9 万人乳腺筛查队列上量化了 alliterative bias
  * **锚定是单向的、条件于一阶段为阳性**：Cooper 数据中一读召回时二读跟随率非盲 74.7% vs 盲化 69.8%（差 4.9pp），但一读不召回时两组几乎相同（2.33% vs 2.32%）。含义：$P(Q|Y,A)$ 不能用单一「锚定强度」标量建模
  * **偏倚存在 ≠ 准确率下降，且在无 gold 时观测不可见**：Mikulová 等发现预标注后准确率完全没降（UAS 96.5 vs 96.5）、速度快 1.7 倍，但 κ 反而上升（0.99 vs 0.96），作者自陈这个上升正是偏倚的表现。所以在无金标准的流水线里，偏倚只表现为「一致率很高」——这恰是症状而非质量证据
  * **目标核验的信息高度集中**：Severn 等只核验两个中间分箱（平均 8.4% 的重复测量件）即获得约 90% 的精度与偏差改善收益；示例中 14 次金标准测量可替代 100 次
  * **标签错误会翻转基准排名**：10 个常用测试集平均 ≥3.3% 标签错误（ImageNet val 5.83%）；纠正后 ResNet-18 从 34/34 升至 1/34、NASNet 从 1/34 跌至 29/34
  * **judge 的 rationale 检测不到上下文攻击**：冻结 1520 条回答、只在 judge system prompt 加一句后果框架 → 三个 judge 检出率全降（峰值 −9.8pp / 相对 −29.6%），而 4560 次推理判定中 CoT 提及该框架 **0 次**。依赖「看 judge 理由」做质量保证对此无效
  * **imputation 会得出方向性错误的结论**：Lakkaraju 等的选择性标注实验中，propensity matching 等方法让「实际比法官差」的模型看起来「优于法官」
- **方法论说明**: 71 篇中 9 篇逐篇通读全文并建 source 页；其余在概念页以分簇索引表收录（标题+ID+一句话），**未通读全文**，概念页已显式标注
- **遗留问题**: 全库链接检查发现 17 处断链，全部来自 2026-05-06 视觉模型摄入批次（指向未创建的 clip.md / fid.md / clipscore.md / data-contamination.md 等页），本轮新增页面无断链。待后续 lint 处理

## [2026-08-12] ingest | 阈值处操纵与 bunching 检验相关论文 8 篇
- 主题: 监控统计量在公开阈值处被扭曲的跨领域证据与检验工具（教育考试评分、环境审计、汽车检测、实验室检测），以及 bunching / McCrary 密度检验一族方法
- 关键书目核实: Dee, Dobbie, Jacob & Rockoff 的期刊版为 **AEJ: Applied 11(3):382–423, 2019**（非仅 NBER w22165）；Blomquist, Newey, Kumar & Liang 的期刊版为 **JPE 129(8):2320–2343, 2021**，且其结论方向为**负面**——「阈值处的堆积本身不构成识别」，故 bunching 是可用的**检验**指纹而非识别杠杆
- 另核实通过: QE 11(3):839–870 (Gerard-Rokkanen-Rothe, 操纵下 sharp bounds) ✓、J. Law & Econ 33(1):233–276 (Feinstein, detection controlled estimation) ✓、QJE 128(4):1499–1545 (Duflo-Greenstone-Pande-Ryan, 第三方审计者) ✓
- 新增 PDF (8): w22165-causes-consequences-test-score-manipulation-regents.pdf, w22207-teacher-discretion-grading-high-stakes-tests.pdf, w19259-truth-telling-third-party-auditors-india.pdf, w24136-on-bunching-and-identification-of-taxable-income-elasticity.pdf, mccrary-2007-manipulation-running-variable-density-test-nber-t0334.pdf, bokhove-2023-are-some-school-inspectors-more-lenient-than-others.pdf, zoorob-2021-thc-concentration-discontinuity-20-percent-threshold.pdf, checco-2020-adversarial-attacks-on-crowdsourcing-quality-control.pdf
- 检索条件（**必须随结论一并引用**）: WebSearch 全会话配额已耗尽，Google Scholar 不可用，Semantic Scholar 持续 429。全部 165 条查询（OpenAlex 91 / Crossref 52 / arXiv 22）走 API **标题与摘要字段**匹配，**无任何全文检索通道**。故本轮「未检索到」不得被引为「该方向为学术空白」
- 遗留缺口: ① 会计/OB「主管评分宽容化」是否有门限版本（找到 Bol TAR 86:1549–1575, 2011 等核心文献，但摘要无阈值堆积内容）② arXiv `peer prediction` + `external incentives` 查询 429 未取回 ③ MSA / Gage R&R attribute agreement analysis 仍未查成
- 归属概念页: wiki/concepts/evaluation-awareness-and-gaming.md
- 更新页面: index.md, log.md

## [2026-08-10] ingest | 84 篇标注噪声 / 无 gold 可识别性 / 样本高效评测论文
- 资料路径: `raw/papers/` 新增 84 篇 PDF（1979–2026，跨众包系统、诊断医学统计、计量经济学、弱监督、标签噪声学习、PPI/active testing、LLM-as-Judge 可信度七个社区）
- 新建概念页 (1): wiki/concepts/annotation-noise-and-pipeline-quality.md —— 七大主题簇 + 全部 84 篇分簇索引表
- 新建 source 页 (10): dawid-skene-1979-observer-error-rates-em.md, hcomp2013-baba-kashima-statistical-quality-estimation-crowdsourcing.md, 1605.07723-data-programming-creating-large-training-sets-quickly.md, 1711.10160-snorkel-weak-supervision.md, 2607.15455-design-based-supervised-learning-noisy-human-labels.md, 2606.15031-partial-identification-from-llm-prompts.md, 2605.29800-nine-judges-two-effective-votes.md, 2210.06812-crowdlab-consensus-labels-quality-scores.md, 2103.05331-active-testing-sample-efficient-model-evaluation.md, 2408.15204-confidence-driven-inference-llm-annotations.md
- 更新页面: wiki/concepts/llm-as-judge.md（新增「误差相关性」「rating indeterminacy」「高一致率≠可替代人工标注」三节）、wiki/concepts/evaluation-methodology-foundations.md（新增「参考标签本身的噪声」板块）、wiki/researches/two-stage-annotation-noise-survey.md（交叉链接常驻概念页）、index.md、log.md
- 关键发现:
  * **多 judge 投票收益远低于名义值**：Nine Judges 实测 judge 误差相关后，9 个 judge 的 Kish 有效样本量≈2 票；Great Models Think Alike 显示模型越强误差越像。推论：无限 token 买到的是相关重复，不是有效通道数增长
  * **高一致率不保证下游推断有效**：Confidence-Driven Inference 在 stance 任务 κ=0.57（三设定中最高）下，纯 LLM 的 odds-ratio 估计方向反了、覆盖率 0%
  * **跨簇收敛的工程判据**：PA-DSL（簇 3）与 active testing/PPI（簇 6）独立地都要求「已知抽样概率的 gold 层」——回顾式、抽检规则未记录的流水线无法使用这整套工具。这为 Argonaut(2015) 的「复核预算里留随机抽检层」提供了理论必要性
  * **MAR/MNAR 是定义性区分**：抽检只依赖已观测的 (A,x) 是 MAR 不是 MNAR；误标会导致选错整套估计方法
  * **代理模型「不同」比「更准」值钱**（Active Testing）：随机森林代理评测 ResNet-18 胜过 ResNet 系代理；主动学习采集函数在评测场景反而更差（压制了评测需要的 aleatoric 不确定性）
- **方法论说明**: 84 篇中 10 篇逐篇通读全文并建 source 页；其余 74 篇在概念页以分簇索引表收录（标题+ID+一句话），描述基于标题与 two-stage-annotation-noise-survey 的引用语境，**未通读全文**，概念页已就此显式标注

## [2026-07-08] ingest | 5 篇 Rubric 评测/训练论文（HealthBench + RaR + OpenRubrics + Reflect-and-Revise + RubricHub）
- 资料路径: `raw/papers/2505.08775-healthbench.pdf`, `raw/papers/2507.17746-rubrics-as-rewards.pdf`, `raw/papers/2510.07743-scalable-synthetic-rubric.pdf`, `raw/papers/2510.09030-reflect-and-revise.pdf`, `raw/papers/2601.08430-rubrichub.pdf`
- 新建 source 页 (5): healthbench.md, rubrics-as-rewards.md, openrubrics.md, reflect-and-revise.md, rubrichub.md
- 新建实体页 (1): li-auto.md（理想汽车，RubricHub 主导者）
- 更新页面: healthbench.md（benchmark 专页回填一手论文摘要链接、排行榜、Consensus/元评测细节）、scale-ai.md（补 RaR）、openai.md（补 HealthBench 一手论文）、rubric-based-evaluation.md（rubric-as-reward + 负向 criteria 矛盾 + OpenRubrics/RubricHub/Reflect-and-Revise 自动生成）、llm-as-judge.md（grader 可信度元评测 + Rubric-RM）、rlhf.md（RaR/RubricHub 加入 Rubric-Driven RL）、index.md、log.md
- 关键发现:
  * HealthBench 用 60,896+ 元评测样本证明 grader-医师一致性 ≈ 医师间一致性（55-75%），确立 LLM-as-Judge 在高风险域可信度
  * RaR 把 rubric 当 RL 密集奖励，将 RLVR 从可验证域扩展到医学/科学，RaR-Implicit +31% HealthBench
  * RubricHub 用 Qwen3-14B 在 HealthBench 达 69.3，超过 GPT-5（67.2）
  * OpenRubrics 用 Contrastive Rubric Generation 训练可解释奖励模型 Rubric-RM
- **重要跨论文矛盾（已在多页标注）**: 评测场景保留负分扣分捕捉幻觉（HealthBench/PRBench 7:3~8:2），但 RL 训练场景负向 criteria 作用有限甚至有害——RaR 去掉 pitfall 影响甚微、RubricHub 加惩罚项反而降低性能（66.2→63.2）、Reflect-and-Revise 引 Furuhashi 2025 删组件反而提升。二者负向 criteria 设计应区分对待。

## [2026-06-11] research | vadioPK 数字人视频评测专项调研
- 任务来源: vadioPK 项目（短视频对相似度评测），决策"v0.1 用什么 metric"
- 抓取 raw（暂存于项目内 research/raw/，未全部存 PDF）：
  arxiv:2511.04520 (THEval), arxiv:2410.07718 (Hallo2),
  arxiv:2402.17485 (EMO), arxiv:2409.02634 (Loopy),
  arxiv:2403.17694 (AniPortrait), arxiv:2503.21755 (VBench-2.0),
  arxiv:2406.15252 (VideoScore), arxiv:2509.22799 (VideoScore2),
  arxiv:2508.07989 (Motion Blindness), arxiv:2508.00144 (WCS)
- 新建 source 页 (1): wiki/sources/theval.md
- 新建 research 报告 (1): wiki/researches/digital-human-video-eval-survey.md
- 关键发现:
  * THEval (2025) 以纯 pip 工具栈达到 ρ=0.870 vs 人工 — 比所有
    talking-head 论文的 metric 组合更可靠
  * SyncNet 与人工评分**负相关** (LSE-C ρ=−0.16, LSE-D ρ=−0.27)
  * OpenFace AU 当代 talking-head 论文无人使用，社区改用 E-FID + py-feat
  * VBench-2.0 显式排除 lip-sync from MLLM judging — Gemini judge 应限制
    在 A/Z 等静态语义维度
- 影响: 触发 openspec change `reset-eval-pipeline-to-theval-aligned`
  (位于 vadioPK 项目内)
- 调研失败模式记录: 子 agent spawn 两次失败/虚假完成，最终主 agent 自己
  WebFetch + WebSearch 完成；arxiv abstract 页拿不到正文表格，必须用
  `/html/<id>` 路径

## [2026-05-06] research | 视觉模型训练数据与评测方法全景研究
- 资料路径: `raw/papers/llava-onevision.pdf`, `raw/papers/cambrian-1.pdf`, `raw/papers/sharegpt4v.pdf`, `raw/papers/stable-diffusion-3.pdf`, `raw/papers/dalle3-system-card.pdf`, `raw/papers/florence-2.pdf`, `raw/papers/datacomp.pdf`, `raw/papers/laion-5b.pdf`, `raw/papers/pickscore.pdf`, `raw/papers/vbench.pdf`, `raw/papers/imagereward.pdf`, `raw/papers/hpsv2.pdf`, `raw/papers/t2i-compbench.pdf`, `raw/papers/genai-bench.pdf`, `raw/papers/lmms-eval.pdf`, `raw/papers/cogvideox.pdf`, `raw/papers/panda-70m.pdf`, `raw/papers/internvid.pdf`, `raw/papers/qwen-vl-2.5.pdf`
- 新建摘要页 (20): llava-onevision.md, cambrian-1.md, sharegpt4v.md, stable-diffusion-3.md, dalle3-system-card.md, florence-2.md, datacomp.md, laion-5b.md, pickscore.md, vbench.md, imagereward.md, hpsv2.md, t2i-compbench.md, genai-bench.md, lmms-eval.md, cogvideox.md, panda-70m.md, internvid.md, internvl-2.5.md, qwen-vl-2.5.md
- 新建分析报告 (2): visual-model-training-data-landscape.md, visual-model-evaluation-methods.md
- 更新: index.md（总页面数 108→129，总资料数 82→101）
- 关键发现: "少而精"胜"多而杂"贯穿所有论文；合成 caption 成为标准；学习偏好模型远优于 FID/CLIP；VLM Judge 在图像评测仍不成熟（hard case 仅 49%）
- 注: `raw/papers/internvl-2.5.pdf` 实际为 VTC-CLS 论文（PDF 命名错误）

## [2026-04-23] ingest | 8 篇 Rubric/评测分解前沿论文批量摄取
- 资料路径: `raw/papers/2603.20882-rubricrag.pdf`, `raw/papers/2603.25133-rubriceval.pdf`, `raw/papers/2603.01562-rubricbench.pdf`, `raw/papers/2509.16093-dece.pdf`, `raw/papers/2603.21362-adarubric.pdf`, `raw/papers/2603.22744-lh-bench.pdf`, `raw/papers/2603.18557-cross-lingual-judge.pdf`, `raw/papers/2601.22025-mves-framework.pdf`
- 新建摘要页:
  - wiki/sources/2603.20882-rubricrag.md — RubricRAG: 检索增强 Rubric 生成
  - wiki/sources/2603.25133-rubriceval.md — RubricEval: Rubric 级元评测基准
  - wiki/sources/2603.01562-rubricbench.md — RubricBench: LLM Rubric 与人类标准对齐
  - wiki/sources/2509.16093-dece.md — DeCE: 分解式 Precision+Recall 评测
  - wiki/sources/2603.21362-adarubric.md — AdaRubric: 任务自适应 Rubric（r=0.79, α=0.83）
  - wiki/sources/2603.22744-lh-bench.md — LH-Bench: 长周期 Agent 三层评测
  - wiki/sources/2603.18557-cross-lingual-judge.md — Cross-Lingual Judge: UCS 跨语言迁移
  - wiki/sources/2601.22025-mves-framework.md — MVES: 评测驱动迭代框架
- 更新概念页:
  - wiki/concepts/llm-as-judge.md — 新增"评测分解与自适应"章节（DeCE/AdaRubric/UCS/LH-Bench/RubricEval/MVES）
  - wiki/concepts/rubric-based-evaluation.md — 新增"自动 Rubric 生成"章节（AdaRubric/RubricRAG/专家vs LLM rubric/元评测）
- 更新: index.md（总页面数 98→106，总资料数 73→81）
- 关键发现: 自适应维度生成贡献>骨干模型能力（AdaRubric +0.14r），分解评测 r 从 0.12→0.78（DeCE），专家 rubric κ=0.60>LLM κ=0.46（LH-Bench）

## [2026-04-22] aggregate | 6 个主题聚合概念页
- 目的: 消除 36 个孤立资料页，按主题建立导航聚合
- 新建页面:
  - wiki/concepts/multimodal-evaluation.md — 多模态大模型评测（8 个资料页聚合）
  - wiki/concepts/evaluation-frameworks.md — 评测框架与工具（12 个资料页聚合）
  - wiki/concepts/chinese-evaluation-benchmarks.md — 中文评测基准（5 个资料页聚合）
  - wiki/concepts/code-evaluation.md — 代码生成评测（3 个资料页聚合）
  - wiki/concepts/domain-specific-evaluation.md — 领域专项评测（9 个资料页聚合）
  - wiki/concepts/evaluation-methodology-foundations.md — 评测方法论基础（7 个资料页聚合）
- 更新页面: index.md, log.md
- 总页面数: 98

## [2026-04-22] lint | 健康检查与修复
- 发现问题: 57 个（5 CRITICAL, 30 IMPORTANT, 22 MINOR）
- 已修复:
  - **C-1**: 修复 digital-human-eval-rubric-v1.md 中 3 个断裂链接（补全 `../concepts/` 前缀）
  - **C-2**: 修复 rubicon-news.md YAML frontmatter 中文引号解析问题（双引号→单引号）
  - **C-3**: 修正 rubric-based-evaluation.md 中 criteria 数量描述（"2~3 条"→"~4.4 条"）
  - **C-4**: 更新 index.md 页面总数（85→92）
  - **C-5**: 修正 mme.md 发表会议（"NeurIPS 2025"→"arXiv 2023"）
  - 更新 4 个实体页 updated 日期（openai, harvey-ai, rubric-forge, scale-ai）
  - 新建 3 个缺失页面: google.md（实体）、lmsys.md（实体）、rlhf.md（概念）
  - 添加跨页面链接: openai→human-eval-repo/rewardbench, meta→llava/effective-long-context, llm-as-judge→prometheus-repo/alpaca-eval/fastchat/rlhf
- 待修复: 22 个 MINOR 问题（孤立资料页缺少入链）

## [2026-04-22] create | LMSYS / Stanford 实体页
- 新建页面: wiki/entities/lmsys.md
- 内容: LMSYS（UC Berkeley）与 Stanford 的评测贡献汇总——MT-Bench、Chatbot Arena、FastChat、AlpacaEval、HELM
- 更新页面: index.md, log.md

## [2026-04-22] ingest | 5 个评测框架 GitHub 仓库 README 批量摄取
- 资料路径: `raw/github/opencompass/README.md`, `raw/github/lm-evaluation-harness/README.md`, `raw/github/helm/README.md`, `raw/github/alpaca_eval/README.md`, `raw/github/FastChat/README.md`
- 摘要页:
  - wiki/sources/opencompass-repo.md -- OpenCompass 一站式评测平台（上海 AI Lab，70+ 数据集，多推理后端）
  - wiki/sources/lm-evaluation-harness-repo.md -- lm-evaluation-harness（EleutherAI，Open LLM Leaderboard 后端，60+ benchmark）
  - wiki/sources/helm-repo.md -- HELM 全面评测框架（Stanford CRFM，多维度指标，VHELM/MedHELM 扩展）
  - wiki/sources/alpaca-eval-repo.md -- AlpacaEval 自动评估器（Stanford Tatsu Lab，LC Win Rate，与 Arena 0.98 相关）
  - wiki/sources/fastchat-repo.md -- FastChat 平台（LMSYS，Chatbot Arena 底层，MT-Bench，Vicuna）
- 新建页面: opencompass-repo.md, lm-evaluation-harness-repo.md, helm-repo.md, alpaca-eval-repo.md, fastchat-repo.md
- 更新页面: index.md, log.md

## [2026-04-22] ingest | 5 个 GitHub 仓库 README 批量摄取
- 资料路径: `raw/github/ceval/README.md`, `raw/github/CLUE/README.md`, `raw/github/ChineseGLUE/README.md`, `raw/github/SuperCLUE/README.md`, `raw/github/prometheus/README.md`
- 摘要页:
  - wiki/sources/ceval-repo.md -- C-Eval 中文考试型评测基准（52 学科，13,948 题，NeurIPS 2023）
  - wiki/sources/clue-repo.md -- CLUE 中文语言理解评测基准（9 个 NLU 任务，COLING 2020）
  - wiki/sources/chineseglue-repo.md -- ChineseGLUE 经典版（13 个任务，CLUE 前身）
  - wiki/sources/superclue-repo.md -- SuperCLUE 中文大模型综合评测（四大象限，含 Agent 和安全）
  - wiki/sources/prometheus-repo.md -- Prometheus 开源评测 LM（Rubric 驱动，Feedback Collection 数据集）
- 新建页面: ceval-repo.md, clue-repo.md, chineseglue-repo.md, superclue-repo.md, prometheus-repo.md
- 更新页面: index.md, log.md

## [2026-04-05] init | Wiki 初始化
- 名称: LLM-Evaluation-Wiki
- 领域: 大模型评测（LLM Evaluation & Benchmarking）
- 描述: 面向大模型评测工作的知识库，持续积累评测方法论、基准测试、模型对比、行业动态和评测实践经验
- 语言: 中文为主
- 资料分类: 新闻、论文、聊天记录、评测集合与记录

## [2026-04-09] ingest | Rubric-Based 推理数据调研报告
- 资料路径: `raw/report/Rubric-Based推理数据调研报告.md`
- 备注: `raw/papers/` 下有同名副本，按用户要求仅处理 `raw/report/` 版本
- 摘要页: wiki/sources/rubric-based-reasoning-data-survey.md
- 新建页面: wiki/benchmarks/prbench.md, wiki/benchmarks/healthbench.md, wiki/benchmarks/biglaw-bench.md, wiki/benchmarks/advancedif.md, wiki/benchmarks/cnfinbench.md, wiki/entities/scale-ai.md, wiki/entities/openai.md, wiki/entities/harvey-ai.md, wiki/entities/meta.md, wiki/concepts/rubric-based-evaluation.md, wiki/concepts/llm-as-judge.md
- 更新页面: index.md, log.md

## [2026-04-09] ingest | Rubric-Forge：基于 Rubric 的 LLM 自动评分系统
- 资料路径: `raw/report/Rubric-Forge：基于 Rubric 的 LLM 自动评分系统.md`
- 摘要页: wiki/sources/rubric-forge.md
- 新建页面: wiki/entities/rubric-forge.md
- 更新页面: wiki/concepts/rubric-based-evaluation.md, wiki/concepts/llm-as-judge.md, index.md, log.md

## [2026-04-09] ingest | AdvancedIF 官方仓库
- 资料路径: `raw/benchmarks/AdvancedIF/README.md`, `raw/benchmarks/AdvancedIF/README_zh.md`
- 摘要页: wiki/sources/advancedif-repo.md
- 新建页面: （无）
- 更新页面: wiki/benchmarks/advancedif.md, wiki/entities/meta.md, wiki/concepts/rubric-based-evaluation.md, wiki/concepts/llm-as-judge.md, index.md, log.md

## [2026-04-09] ingest | PRBench 官方仓库
- 资料路径: `raw/benchmarks/PRBench/README.md`, `raw/benchmarks/PRBench/README_zh.md`
- 摘要页: wiki/sources/prbench-repo.md
- 新建页面: （无）
- 更新页面: wiki/benchmarks/prbench.md, wiki/entities/scale-ai.md, index.md, log.md

## [2026-04-09] ingest | BigLaw Bench 官方仓库
- 资料路径: `raw/benchmarks/biglaw-bench/README.md` 及子目录 README
- 摘要页: wiki/sources/biglaw-bench-repo.md
- 新建页面: （无）
- 更新页面: wiki/benchmarks/biglaw-bench.md, wiki/entities/harvey-ai.md, wiki/concepts/rubric-based-evaluation.md, index.md, log.md

## [2026-04-09] ingest | OpenAI simple-evals 仓库（含 HealthBench）
- 资料路径: `raw/benchmarks/HealthBench-simple-evals/README.md`, `README_zh.md`, `multilingual_mmlu_benchmark_results.md`
- 摘要页: wiki/sources/simple-evals-repo.md
- 新建页面: （无）
- 更新页面: wiki/benchmarks/healthbench.md, wiki/entities/openai.md, wiki/entities/meta.md, wiki/concepts/llm-as-judge.md, index.md, log.md

## [2026-04-09] ingest | 392 语音助手评测集
- 资料路径: `raw/benchmarks/392toolkit/`（从 `/Users/lichao/Downloads/392toolkit` 移入）
- 备注: 百度内部语音助手评测集合，392 条 query，含策略库、黑盒/白盒/超黑盒评测数据
- 摘要页: wiki/sources/392toolkit.md
- 新建页面: wiki/benchmarks/392-voice-assistant.md
- 更新页面: wiki/concepts/rubric-based-evaluation.md, index.md, log.md

## [2026-04-09] query | 392 Rubrics 可用性提升分析
- 问题: "为了提高 392 的 rubrics 可用性，应该从哪些方面进行提升？"
- 参考页面: wiki/benchmarks/392-voice-assistant.md, wiki/sources/392toolkit.md, wiki/concepts/rubric-based-evaluation.md, wiki/sources/rubric-forge.md, wiki/sources/rubric-based-reasoning-data-survey.md
- 答案保存: wiki/analyses/392-rubric-improvement.md
- 核心结论: 五大方向（原子化拆分→模板化→统一评分→校准闭环→能力标签），建议先以 q1-q30 做 pilot

## [2026-04-16] query | 数字人视频重建质量评测方法
- 问题: "视频重建的自动化评估方法都有什么？需要一套业界可执行的评测方法来评测数字人视频重建质量"
- 场景: 数字人 caption→JSON→生成视频→与原始视频一致性评估；几百条30秒视频，内部几十人评测+VLM评测
- 参考页面: 无（新领域，基于业界综述整理）
- 答案保存: wiki/concepts/digital-human-video-evaluation.md
- 覆盖内容: 七大评测维度体系、自动化指标（全参考/数字人专用/时序/无参考四层）、人工评测（MOS/成对对比/ABX）、VLM-as-Judge 范式、业界方案参考、常用测试集、五大趋势

## [2026-04-16] query | 数字人视频重建人工评测量表设计
- 问题: "基于 caption 四层结构规范，设计可落地的人工评测量表"
- 输入资料: Clippings/规范_全局情绪0414.md（caption 规范）、Clippings/切片抽帧_描述与重建.md（测试样例）
- 参考页面: wiki/concepts/digital-human-video-evaluation.md
- 答案保存: wiki/analyses/digital-human-eval-rubric-v1.md
- 设计要点: 8+1 维度（全局属性/身份保持/情绪一致性/面部朝向/视线头颈/五官档位/微表情/唇同步+总评）、1-5 分制、校准培训方案、加权总分、VLM 衔接预留

## [2026-04-21] ingest | 批量摄取 raw/papers/ 下 40 篇论文
- 资料路径: `raw/papers/*.pdf`（41 个 PDF，1 篇不相关已跳过）
- 跳过: `tecipa-542.pdf`（经济学论文，与 LLM 评测无关）
- 新建摘要页（39 个）:
  - **LLM 评测综述与方法论**: helm.md, llm-eval-survey-chang.md, llm-eval-survey-future-internet.md, hallucination-survey.md
  - **LLM-as-Judge / Rubric**: chatgpt-human-eval-alternative.md, llmbar.md, prometheus.md, prometheus-2.md, rubric-is-all-you-need.md, rl-rubric-anchors.md
  - **指令遵循与对齐**: ifeval.md, effective-long-context.md, rewardbench.md, agieval.md, 2411-recent-eval.md (Tulu 3)
  - **多模态评测**: mme.md, mmbench.md, mm-vet.md, mathvista.md, lvlm-ehub.md, vlmevalkit.md, evalcrafter.md
  - **领域评测**: pixiu-flare.md, gpt-mt-evaluation.md, polycoder-code-eval.md, classeval.md, dramatron.md
  - **医学评测**: chatgpt-medical-accuracy.md, llm-clinical-decision.md
  - **Rubric 教育方法论**: 1-s2.0-scoring-rubrics-formative.md, rubrics-learning-goals.md, teaching-with-rubrics.md, rubric-design-education.md, scoring-rubrics-what-when-how.md, whats-wrong-right-rubrics.md
  - **评估统计方法**: interrater-reliability.md
  - **ML 评测方法论**: clinical-prediction-model-eval.md, ml-model-evaluation.md, overfitting-model-tuning.md
- 更新页面: index.md, log.md
- 备注: 本轮仅创建资料摘要页，未对已有 entity/concept/benchmark 页面做逐一更新

## [2026-04-21] clone | 批量 clone 18 个 GitHub 仓库到 raw/github/
- 新 clone:
  - Awesome-LLM-Long-Context-Modeling, alpaca_eval, beir, evaluate (huggingface), EasyLM, evalscope
  - helm (stanford-crfm), promptbench, LLMZoo, human-eval, SuperCLUE, fast-agent
  - VLMEvalKit, CLUE, ParlAI, opencompass, ToolBench, transformerlab-app
- 已有（跳过）: inspect_ai
- 路径: `raw/github/`，共 28 个仓库
- 备注: 仅 clone，未 ingest

## [2026-04-21] ingest | 高引用论文补充摄取（Step 3）
- 资料路径: `raw/papers/` 下 5 篇跨引用最多的评测相关论文
- 新建摘要页:
  - wiki/sources/mt-bench-chatbot-arena.md — MT-Bench & Chatbot Arena (2306.05685)
  - wiki/sources/gpt4-technical-report.md — GPT-4 Technical Report (2303.08774)
  - wiki/sources/instructgpt.md — InstructGPT / RLHF (2203.02155)
  - wiki/sources/chain-of-thought.md — Chain-of-Thought Prompting (2201.11903)
  - wiki/sources/mmlu.md — MMLU 多任务理解基准 (2009.03300)
- 更新页面: index.md, log.md

## [2026-04-22] ingest | 3 篇新论文精读摄取
- 资料路径: `raw/papers/2301.12597-blip2.pdf`, `raw/papers/2304.08485-llava.pdf`, `raw/papers/2307.09288-llama2.pdf`
- 新建摘要页:
  - wiki/sources/blip2.md — BLIP-2: Q-Former 视觉语言预训练 (Salesforce, ICML 2023)
  - wiki/sources/llava.md — LLaVA: 视觉指令微调 (NeurIPS 2023)
  - wiki/sources/llama2.md — Llama 2: 开源基础和对话模型 (Meta, 2023)
- 更新页面: wiki/entities/meta.md, wiki/entities/openai.md, wiki/concepts/llm-as-judge.md, wiki/concepts/rubric-based-evaluation.md, index.md, log.md

## [2026-04-22] ingest | 1 篇新闻 + 1 篇博客摄取
- 资料路径:
  - `raw/news  /蚂蚁浙大提出基于"评分细则"（Rubric）的奖励机制...md`
  - `raw/blog/论文评述 Rubric Is All You Need...md`
- 新建摘要页:
  - wiki/sources/rubicon-news.md — Rubicon 框架新闻报道（补充 rl-rubric-anchors.md）
  - wiki/sources/rubric-all-you-need-blog.md — Rubric Is All You Need 博客评述
- 更新页面: wiki/concepts/rubric-based-evaluation.md, index.md, log.md

## [2026-04-22] ingest | 批量摄取 17 个 GitHub 评测仓库
- 资料路径: `raw/github/` 下 17 个仓库的 README
- 新建摘要页（17 个）:
  - **评测框架**: opencompass-repo.md, lm-evaluation-harness-repo.md, helm-repo.md, evalscope-repo.md, inspect-ai-repo.md
  - **LLM-as-Judge 评测**: alpaca-eval-repo.md, fastchat-repo.md, prometheus-repo.md
  - **代码与检索评测**: human-eval-repo.md, beir-repo.md
  - **Prompt 评测**: promptbench-repo.md
  - **中文评测**: ceval-repo.md, clue-repo.md, chineseglue-repo.md, superclue-repo.md
  - **Rubric 工具**: rubric-lib-repo.md, dr-tulu-repo.md
- 跳过（与评测关联较弱）: EasyLM, LLMZoo, Awesome-LLM-Long-Context-Modeling, ToolBench, ParlAI, fast-agent, miles, training_extensions, transformerlab-app
- 更新页面: index.md, log.md

## [2026-04-22] update | 下游页面更新
- 基于新摄取资料更新已有页面:
  - wiki/entities/meta.md — 添加 Llama 2 信息和评测数据
  - wiki/entities/openai.md — 添加 InstructGPT、GPT-4 论文链接
  - wiki/concepts/llm-as-judge.md — 添加 MT-Bench 里程碑、LLaVA 多模态 Judge、Prometheus 开源 Judge、Rubric 库
  - wiki/concepts/rubric-based-evaluation.md — 添加 Rubicon/DR Tulu RL 应用、教育领域研究、Rubric 库

## [2026-05-06] ingest | TTS-PRISM: 感知推理语音诊断模型
- 资料路径: `raw/papers/tts-prism.pdf` + `raw/github/tts-prism/`
- 摘要页: wiki/sources/tts-prism.md
- 新建页面: wiki/entities/xiaomi.md
- 更新页面: wiki/concepts/rubric-based-evaluation.md（添加跨模态语音评测章节）, wiki/concepts/llm-as-judge.md（添加语音 Judge 模型段落）, index.md, log.md

## [2026-08-07] research | 两阶段标注噪声建模立论查证
- 调研页: wiki/researches/two-stage-annotation-noise-survey.md
- workflow: thesis-verification（六维文献查证 + 三路先验工作猎手 + 三视角对抗评审 + 首席裁定）
- 裁定: 需换方向。贡献 1（两阶段形式化）被 Baba & Kashima KDD 2013 完整覆盖；贡献 2（无 gold 可识别性）被 Tai & Zhou AoAS 2025 占据且「有向排除性约束」在二值下与 Lu 2010 饱和表观测等价、是空杠杆；贡献 3（LLM 第三通道）操作/理论/经验三层全不成立；贡献 4（实证）是唯一可升级为主贡献者，但需用 provenance 探针重构以打破自证循环
- 推荐路线: 备选 A「设计-识别格点」——随机化质检可见性 + provenance 探针 gold 子集 + 10% 已知概率随机抽检层
- 新增 PDF (5): 1605.04481-anchoring-and-agreement-in-syntactic-annotations.pdf, aij2013-turkontrol-pomdp-control-crowdsourcing-workflows.pdf, jmlr2016-spectral-methods-meet-em-optimal-crowdsourcing.pdf, pvldb2015-argonaut-macrotask-crowdsourcing-complex-data-processing.pdf, hcomp2013-baba-kashima-statistical-quality-estimation-crowdsourcing.pdf
- 更新页面: index.md, log.md

## [2026-08-10] research | 三篇付费墙论文假设集核实（Tai & Zhou / Sato & Miyazawa / Hansen et al.）
- 调研页: wiki/researches/two-stage-annotation-noise-survey.md（第六节「还没查清的关键未知量」下最小增量追加「核实结果」三条 + 第七节落盘表 + 清单化未知量表更新）
- Tai & Zhou (AoAS 2025, 10.1214/25-AOAS2081): **不允许** index test 与不完美参考标准条件相关——其 Assumption 2 即 T(CST) 与 S(amyloid PET) 的条件独立，辩护理由「T and S derive information from distinct sources」，模拟 Scenario G 专门用 corr(T,S)=0.355 违背它。高置信但非全文确证（证据为 Scholar 已索引全文片段 + Euclid 出版页元数据；全文/SUPPA 仍在订阅墙 + Imperva 拦截后）
- Sato & Miyazawa (LRE 2022, 10.1007/s10579-022-09617-0): **含 review 阶段，已确证**。经 LREC 2020 会议前身全文（2020.lrec-1.29）+ Springer Fig.1/Fig.2 图注 + 官方代码输入格式（creation.tsv / review.tsv）三方交叉确证；但 reviewer 看 artifact 且被刻意盲化（不告知 creator 意图）、review 覆盖完整无抽检
- Hansen et al. (CSCW 2013, 10.1145/2441776.2441848): **未获全文**。ACM DL/ResearchGate 均 Cloudflare+订阅墙、BYU ScholarsArchive 站内检索 HTTP 500、Unpaywall/OpenAlex/S2 三方均 closed。间接证据（摘要 + 59 篇引文上下文）一致指向 field experiment 式机制对比、无建模痕迹，按铁律不下断言
- 新增 PDF (2): aoas2025-tai-zhou-simultaneous-adjustment-verification-imperfect-gold-firstpage.pdf（首页预览 1 页）, lrec2020-sato-miyazawa-quality-estimation-partially-subjective-classification.pdf（6 页全文 CC-BY-NC）
- 对备选 A 的结论: 定理 (2) **go**，差异线 (i)「其第二阶段不观测第一阶段结果」成立；新增攻击面——Tai & Zhou 自承「Assumptions 1 and 2 cannot be empirically validated」，我们的随机化可见性正是使之可检验的手段
- 更新页面: index.md, log.md

## [2026-08-13] research | ICML 2025+2026 全量语料下载 + 交集裁定（C1/C2/C3 判死 → C4 立论 → GATE 2 推翻 C4 分界轴）
- 裁定页: wiki/researches/004-icml-corpus-verdict.md
- 语料落盘: raw/benchmarks/icml-corpus/（.gitignore 内，不进版本库）
  - icml2025_full.json: PMLR v267 全量 1952/1952（title+authors+abstract+PDF URL，0 空缺）
  - icml2026_full.json: icml.cc virtual 全量 2175/2175（title+authors+abstract+lay summary，0 空缺）
  - screened_all.json: 双轴筛选后 370 篇（2025:175 / 2026:195）
- 方法: 4127 篇全量 grep + 370 篇分片精读（10 agents）+ 三主张正面冲撞 + 首席裁定；共 14 agents / 1.6M subagent tokens
- **裁定**: C1 层级相变 kill 0.85、C2 预算非可分性 kill 0.80、C3 人机误差重叠 kill 0.92，三条全不可独立投稿
- **更正上一轮的伪造引述**: Dorner & Hardt (arXiv 2402.02249) 全文 16330 词中 conjunctive/all criteria/threshold/multi-label 各 0 次、aggregation function 仅 1 次且在 setup——**它没有「scope out 非多数投票聚合」这句话**，上一轮裁定报告凭此立论，属伪造，一律不得复述。真实增量是其证明绑定在 Cramér + Mm(z) 凹性 + 单标签维度
- **新立论 C4**: 调和 DH（单标好）与 Forest vs Tree（多标好）的方向矛盾——两篇同题反向、互不引用、语料内无人调和
- **GATE 2 已执行并推翻 C4 v1**: 读 FvT 全文实测四个 metric——Accuracy(plurality vote=argmax) / TV(L1) / Wins(指示) / KL 全部非仿射，但最优 K 分裂（Accuracy K\*=1~2，TV K\*=40~240，KL K\*=100~500）。故「非仿射 ⇒ m\*>1」为假，仿射性只是充分条件。修正分界轴为「estimand 是否需解析完整 within-item 分布」；并须补 gap compression 项（FvT 原文：m↑ 同时抬高 A 与 B，B catch up）——与 C1 的技术错误（ZeroBench 19% pass@5 → 6% pass^5）同源机制
- **新增 PDF (4)**: 2402.02249-dont-label-twice-quantity-beats-quality-budget.pdf、2508.03663-forest-vs-tree-nk-tradeoff-reproducible-eval.pdf（首次下载损坏，改 v1 链接重下）、2404.01474-replicable-human-evaluations-stable-ranking-probability.pdf、2506.07949-cost-optimal-active-ai-model-evaluation.pdf（Angelopoulos/GDM，实为 C2 最近竞品，上一轮低估）
- **四条不得引用**（语料 title 核验不存在或错配）: DMLRank、evaluatology、SERPANT 均不存在；DKPS 真名为 Query-efficient model evaluation using cached responses；FiRE 解析到 MT ranking 论文非 rubric 论文
- **GATE 0 进行中**: 六路跨会场猎杀（DH 引用图 / NeurIPS-ICLR-AISTATS-TMLR-ACL / 测量误差经典 Carroll ch.4-5 / 心理测量 D-study / 众包理论 Sheng-Provost-Ipeirotis 与 Karger-Oh-Shah / 2026 抢发风险）。最大未知仍是「只搜了 ICML」
- 更新页面: index.md, log.md

## [2026-08-13] research | GATE 0 跨会场猎杀执行完毕：判 pass-with-narrowing，承重定理被 nested estimation 文献覆盖
- 裁定页更新: wiki/researches/004-icml-corpus-verdict.md 新增第八节（GATE 0）+ 第九节改写；第零节升级为「三次自我修正」
- 猎杀规模: 6 路并行（DH 引用图 / 跨会场 ML / 测量误差经典 / 心理测量 D-study / 众包理论 / 2026 抢发风险），7 agents / 938K tokens / 279 tool calls
- **判决 pass-with-narrowing**:
  - (a) 有人调和过 DH vs Forest-vs-Tree？**无，位子空着**。三重验证：DH 引用图穷尽（S2 citationCount=10 全拉，offset=10 空）；FvT 谱系全文 grep "Dorner"=0（2508.03663v2 / 2412.02968v3 / 2605.13801v2）；arXiv all:"Forest vs Tree" 仅返回它自己
  - (b) 非仿射估计量下的 (N,m) 分配定理？**已有且逐条同构**——这是 GATE 0 之前完全没预料到的方向
  - (c) ME / G-theory / 众包的等价标度律？framing 被占，标度指数未被占
- **最致命覆盖：Gordy & Juneja, Management Science 2010（我已下载 FEDS 2008-21 全文逐条核实）**。换的只是记号（外层场景=item，内层重复=m）：Prop 1 的 α_N = α + θ_u/N + O(N^{-3/2}) 偏差完全不含外层数 L（= C4「偏差地板与 N 无关」）；eq(4) N* ∝ Γ^{1/3} / eq(5) L* ∝ Γ^{2/3}（= 表第二行）；**Figure 4 标题字面 "Optimal N grows with computational budget"（= 推论 1，配图）**；(α(1−α))^{-1/3} 即 V^{-1/3}（= 推论 2，指数一字不差）；§2.4 p_k* ∝ sqrt(θ_k/γ_k) 与 (Σsqrt(θ_kγ_k))²（= 推论 3 的 Jensen 因子）；§4 jackknife Γ^{1/4}/Γ^{3/4}（= 第四维度已被示范）
- **第二致命：Rainforth et al., On Nesting Monte Carlo Estimators (ICML 2018)（已下载全文核实）**。§4.1 Linear f 原文称 "a well-known result"（= 表第一行）；**Appendix B 标题字面 "The Inevitable Bias of Nested Estimation"**，论证方式与 C4 完全相同；Theorem 1 按光滑度分档，Lipschitz-only ⇒ N ∝ M、率 O(1/sqrt(T)) ⇒ m* ∝ B^{1/2}，**C4 表里根本没有这一档，而第三行在「边界有密度」时正好掉进去——最危险的坍缩路径**
- 其他 A 类覆盖: Kouye-Mazo 2210.08807 摘要自称该分配问题 "well-known"；Sanders Psychometrika 1991/1992 闭式预算约束 facet 分配；Lin-Mausam-Weld HCOMP 2014「increasing the budget tends to benefit unilabeling」**方向相反且已发表**（杀推论 1 的修辞）；KOS NeurIPS 2011 的 Θ((1/q)log(1/ε))（杀第三行数学新颖性）；Khetan-Lipton-Anandkumar ICLR 2018「worker quality above a threshold」（杀单因归因标题）
- **收窄后 C4 只主张两条定理**: (1) Bernoulli 内层 + 单边聚合器的 margin 索引律 m* ∝ B^{1/(2+a)}，a=0→B^{1/2}(Rainforth 档,已占)、a=1→B^{1/3}(GJ 档,已占)、a→∞→log B(空地)；新意在「**单边性破坏对称抵消**」——nested-MC 的 estimand 是单个指示函数、两侧对称，结构上没有这个机制。(2) 2×2 plug-in 构造轴（vote-then-aggregate vs average-then-aggregate），三条线全 0 命中，且能解释 arXiv 2608.00205 的 Averaging Bias
- **必须删掉八个卖点**（详见 §8.5）：三规制标度律定位、推论 1 的「与直觉相反」、推论 2/3 作为独立结果、「N 再大也买不掉」的无条件表述、单因归因标题、「阈值概率」归第三行、「聚合器类别决定 breadth-vs-depth」作为新观察
- **闸门重排**: GATE 1 从「算四格」升级为生死判定（单边性是否真破坏一阶抵消 + margin 假设可辩护性）；新增 GATE 1.5（关 D 类未核实项，**Busemeyer Psych. Bulletin 1983「乘法组合规则 + 测量误差」最高优先**，标题即 C4 核心机制的 1983 版，正文一字未读）；GATE 2 降档改目的（造对 FvT 已发表数字的可 falsify 预测）；新增 GATE 3（用 RuVerBench 2606.29920 的 2458 条 per-criterion 判定测边界质量，把 regime 从假设变可测属性）
- **好消息**: GATE 1/2/3 全部零内部采集（FvT Table 2 与 RuVerBench 都是公开数据，GATE 1 是纸上推演）——收窄后的 C4 在闸门阶段完全不依赖停摆中的标注线
- 新增 PDF (5): feds2008-21-gordy-juneja-nested-simulation-portfolio-risk.pdf、1709.06181-rainforth-on-nesting-monte-carlo-estimators.pdf、2210.08807-kouye-mazo-regularizing-nested-monte-carlo-sobol.pdf、2509.11379-cheng-duchi-robustness-properties-label-cleaning.pdf、2608.00205-averaging-bias-human-faithfulness-not-locally-faithful.pdf（四篇 arXiv 身份均已 citation_title 核实）
- 时间窗: FvT 团队 2026-05 出第三篇、FvT 已进 AAAI-26、arXiv 无人回应它。位子空着但不会一直空，建议 GATE 1 + GATE 2 两周内闭合
- 更新页面: index.md, log.md

## [2026-08-13] research | 005 论文大纲 v1 写出 → 五路对抗评审判 not-viable → v2 改投「all-pass 泛函的部分识别」
- 大纲页: wiki/researches/005-icml2027-paper-outline.md（现为 v2）
- 验算脚本落盘: project/rd/{gate1,gate1d,gate1e,gate1f,verify_f1,verify_f1b,verify_f4}.py
- **写大纲前先跑 GATE 1，否掉了 004 §8.7 的定理 1 机制**：
  - m^(−1/2) 速率不需要合取也不需要单边性——K=1 时已全部发生。ε_m 斜率实测：对称密度 ≡0（精确抵消）、跳变 3v1 → −0.500、单边 δ>0 → −0.500（与跳变同速率）、光滑倾斜 → −1.061。**真正的分界是边界密度在判定边界处连续（→m^(−1)）还是跳变（→m^(−1/2)）**，与单边性无关
  - 合取只改常数不改速率：精确偏差 / (−K·q^(K−1)·ε_m) 比值 K=8 跳变从 0.576 → 0.980，光滑 → 1.000。同时否掉 C1 的「K 次幂放大」与 C4 v2 的「单边性改速率」
  - 定理 2（2×2 构造轴）数值极强：AVG 对 gold 的偏差 m=1 到 m=16384 恒为 −7.698e−02（一位有效数字不动），VOTE 同期衰减到 1/47。θ_annot=0.0233 vs θ_gold=0.1003，低估 4.3 倍
- **五路对抗评审（4 reviewer + 1 猎手 + 首席裁定，6 agents / 1.23M tokens / 314 tool calls）判 not-viable，4 位 reviewer 全给 3 分**。三条死因我已逐条一手复算确认：
  - **F1 招牌现象是 ρ=0 的产物**（机制轴需更正）：跨 **m 次重复**相关时现象不变（ρ=0→0.9 AVG 全部 ≈−0.075）；但跨 **criterion** 相关时消失——ρ=0.6 时 AVG 在 m=1 处 **+0.0264 翻正号**、且小 m 时 AVG 比 VOTE 更准。RADAR (2608.01810) 实测真实 rubric criterion 间 r>0.84，即真实场景就在 ρ 高一侧。v1 §5 R6 写「AVG 恒定性不依赖独立性」是错的
  - **F2 m=1 时 θ̂_avg ≡ θ̂_vote 恒等**（p̂∈{0,1} ⇒ ∏p̂ = all-pass 指示）。复算：ρ=0 与 0.6 下 E[AVG]=E[VOTE]=0.023235/0.023020 逐位相同。而全部内部资产都是 m=1，中心区分在这些数据上「不存在」而非「难测」
  - **F3「医疗 550 case 双标注 gold」不存在**：逐文件核实 project/rd/data/Medbench/gt_corrected/ = 547 条 = 50 distinct case_id × 11 批，**(case_id,batch) 最大计数 1，零重复标注**；dispatch 543 good/3 bad 无区分度实际 K=3；392 集 3920 行 = 392 item × 10 **系统**（非重复），label_5 列还混入垃圾字符串。措辞源自 001 §5.1「550 case，11批×50」，被我在 004→005 传递中误读为双标注
- **v1 两条主张最终判定**：A（estimand 二义性）死于五条独立先发——Disagreement Deconvolution (CHI 2021，toxicity ROC AUC .95→.73)、arXiv 2608.00205（同季度，有 Thm 1 + Cor 1–3 + 可执行诊断）、PerceptionRubrics 2606.28322（已对比 gated vs linear-average）、Plank EMNLP 2022、quantification 线 CC-vs-PCC；B（聚合顺序决定可消除性）死于 m=1 恒等 + 切换成本为零 + ρ=0 产物
- **v1 自评也更正两处**：§0.2「K=20 常数比 K=8 小」只在 q=0.75 成立（c(K)=K·q^(K−1) 在 K*≈−1/ln q 取最大，q=0.90→9、q=0.95→19、q=0.98→50）；§0.4 判 margin 指数族「死」过头了，单边 f∼|δ|^a 实测斜率 a=0/0.5/1/2 → −0.497/−0.745/−0.993/−1.487 精确符合 −(1+a)/2
- **v2 落点：all-pass 泛函的部分识别**。我用 LP 求 sharp bounds 一手验算（verify_f4.py）：θ_gold=0.7484、θ_annot=0.6253、真 gap=−0.1232 时，**m=1 识别集 [0.2516, 1.0000] 宽 0.7484；m≤12 连 gap 符号都不可定；m=16 才定为负**；宽度局部斜率 −0.49…−0.87（≈m^(−0.7)，候选 m^(−2/3)），**不随 N 收缩**。这是 "irreducible" 的正确数学形式
- **为什么 v2 不是第五次同一个错误**：前四稿都是「主张一个已被占的正面结果」，v2 主张的是否定/识别结果。已确认检索全空：abs:"moment problem"+"mixing distribution"+"identified set"=0、abs:"true score distribution"+"bounds"=0、all:"all-pass"+abs:rubric=0
- **benchmark 聚合审计（新实证内核）已一手核到三条**：HealthBench-simple-evals/healthbench_eval.py L139–153 = achieved/total_possible 点数 clip 均值（**第三类 estimand，2×2 覆盖不到**）；AdvancedIF/processor.py L475–476 同时报 overall_pass_rate 与 micro_pass_rate；IFEval 四个数并排
- **MVP 三个 blocking**: M1 证明识别集宽度速率 α（目前只有实测）、M2 关掉 arXiv 2606.15031 划界（其潜变量二值 vs 我们连续 p 加阈值，是唯一活路）、M3 建 LLM judge m≥32 台（200×5×32=32,000 调用，唯一不依赖人工采集且能出 m≥16 数据的路线）
- **U2 Busemeyer & Jones 1983 从生死项降级**：三库摘要全空（出版商 elided），按 ~30 条引用正文重建为「乘积项信度≈各分量信度之积、测量误差衰减而非放大」，不覆盖 v2 任何一条，改为必引 + 划界；顺带修署名（漏了 Jones）。**新增 U3 Ballou & Pazer 1990 Decision Sciences**（Crossref 摘要字面含 conjunctive rule + keeping criteria to a minimum，1990 年就有 c(K) 静态骨架，必须进弃权表）
- 更新页面: index.md, log.md

## [2026-08-14] research | 第五轮评审判 STOP：ICML 2027 理论线终止，转 D&B + 测 ρ/f(1/2)
- 裁定页: wiki/researches/006-final-verdict-stop.md
- 验算脚本: project/rd/{verify_stop1,verify_stop2,cm}.py（我一手复算）+ 首席与 5 路 reviewer 的 r1_*/r2_*/verify_a1_* 共 37 个脚本
- 规模: 6 agents / 904K tokens / 180 tool calls
- **判决 STOP，不写第六稿**。「θ_gold 部分识别 + 宽度随 m 速率」两端都有主：arbitrary-dependence 侧是 Chen-Rambachan-Tamer (2606.15031)，conditional-independence 侧是 Chebyshev-Markov 矩问题 + Christoffel 函数渐近，中间无 theorem-shaped 内容
- **我一手复算的三条死因**：
  1. 招牌区间 [0.25,1.00] **只是 Markov 不等式**：LP m=1 [0.2502,1.0000] 与闭式 [max(0,2μ−1),min(1,2μ)] 逐位相同（μ=E[p]=0.6251）。不需 LP、不需混合分布、不需 Teicher；且它只是 2·min(s,1−s)，与 rubric 任何性质无关，高通过率榜单上本来就窄（μ=0.90→0.20）
  2. 速率是**精确 Θ(1/m)**：n·λ_n(1/2)（Christoffel 函数）在 n=4→1024 上斜率 −0.644→**−0.998**，极限 π/2=1.5708，即 width ≈ π·f(1/2)/m。而 n≤32 的局部斜率 −0.64…−0.94 **精确复现 005 v2「实测 −0.49…−0.87 故 α≈0.7」那条带** —— m^(−0.7) 是预渐近伪影，不存在 m^(−2/3) regime。M1 不是待证定理是查表
  3. **违背条件独立不是变保守而是无声失效**：Beta-Binomial 注入 ρ 后，分析者的 binomial-LP「sharp set」不含真值——ρ=0.10 时 m=32 MISS[0.640,0.732]、ρ=0.20 时 m=16 起 MISS、ρ=0.30 时 m=8 起 MISS，**LP 全程可行不报警**。「报区间比报点估计诚实」反转为「报了一个更自信的错数」，m 越大错得越确信
- **附加两条**：(a) K≥3 时只观测 per-criterion 边际计数则 all-pass 受 Fréchet-Hoeffding 约束，m=1 宽度实为 **[0,1]**（与 CRT 弱序结论字面相同），m=∞ 时 K=3 仍宽 0.501——「宽度随 m 收缩」是 K=1 陈述；(b) **verify_f4.py 的 K 参数从未在函数体使用**，c=(grid>0.5) 算的是 P(p>1/2) 而非 E[∏1(p_k>1/2)]，即 v2 全篇唯一定量证据不支持其唯一主张
- **CRT 划界最终结论 observationally-equivalent（对发表而言 covered）**：同一 observable（Table 1 Design 1 的 Count S=ΣR_m）、扣掉条件独立后 sharp set 与其 Thm 3 在 w=S/M, a=b=1/2 上数值重合、唯一划界轴 conditional independence 被 CRT 明文列在 Table 2 "Optional sensitivity" 行。CRT §4.5 原文正面反驳：「These restrictions are informative because they impose cross-state separation, **not because they use replication by itself**」。识别力全部来自 CRT 明确放弃的假设 ⇒ 平凡操作
- **经典矩问题结论**：全 m 恒等（Bernstein 基与前 m 阶矩精确线性双射，rank 13/13、cond 4.68e5；m≥16 分叉是单项式基 LP 条件数失稳）。对象名字 = Christoffel 函数 λ_{m/2}(1/2) = Chebyshev-Markov / maximal-mass 极值问题（Krein-Nudelman；Karlin-Shapley 1953；Karlin-Studden 1966）。归属链无一晚于约 1991
- **终局建议**: (a) ICML 2027 主会与 Position track 均放弃，日历改为内部里程碑，真正投稿口 NeurIPS 2027 D&B（9 个月）；(b) 彻底放弃理论定位——五次失败模式一致「用 ML 词表在成熟经典领域找空地」，v2 那五条「检索全空」的检索式无一含 Christoffel/Markov-Krein/maximal mass，004 三次把 ICML grep=0 当空地证据而那个 0 对 1991 前文献一无所知；(c) **语料+PDF+wiki 不是资源型产出**（公开元数据可半天重爬、PDF 有版权、摘要单标注无 agreement 统计）——是 infrastructure 不是 deliverable
- **可发表产出（零人工采集，按期望值）**: 1) **把 ρ 与 f(1/2) 从假设变成测量**——这是 CRT/Dawid-Skene/v2/Averaging Bias 全族的唯一输入量而所有人都只是假设它，四种 replication design × 200 item × 5 criterion × 32-64 replicate ≈ 128k-256k 调用，Ray 边际成本近零；2) dependence-robust 区间 + 「要多少 replicate」查表（用 rank-flip 频率与 bootstrap-over-replicates，不用识别集）；3) benchmark 聚合审计（已核 HealthBench L136-154 加权点数 + **L269 n_repeats 默认 1**、AdvancedIF 同报 overall/micro、IFEval 四数并排）；4) 两内部数据集给相反诊断的负结果（392 复现 Averaging Bias、医疗 547 条相反）；5) 三条闭式审计规则写进 Preliminaries
- **两周里程碑**: 只做产出 1 的 (a) 分支（固定 prompt + 独立 seed + 禁缓存 + 单模型），唯一交付物是 p̂ 分布图 + ρ̂ 一个数。ρ̂>0.05 ⇒ 理论线正式关闭全转 D&B；ρ̂<0.05 且 p̂ 弥散 ⇒ 该测量本身作 D&B 主贡献（证明 CRT 默认假设在 LLM judge 通道过于保守）；p̂ 分离 ⇒ 诚实写「问题在 LLM 通道不严重，只在人类通道而人类通道 m=1 使它不可测」。这也是四个月来第一个能收口的实验
- **六条流程改进已写进 CLAUDE.md「研究纪律」段**: 数值验算先于文字（含收敛检查 + 误设检查）/ 先问经典名字再 grep 会议（**会议 grep=0 不得作为空地证据**）/ 承重假设过三问筛（命中「失效+不可检」即硬停）/ 竞品划界在 observable 层用计算完成 / 资产声明必须带验证行 / kill test 数据与立论并行采集
- 更新页面: index.md, log.md, CLAUDE.md

## [2026-08-16] research | 007 抽检比例分配 playbook：接入 S2 检索，回答「已知源历史质量→定 f_i」，结论是工程问题非论文问题
- playbook 页: wiki/researches/007-audit-allocation-playbook.md
- 新增检索工具: project/rd/tools/s2.py（Semantic Scholar Graph API，search/cites/refs/paper 四个子命令，带 429 指数退避；key 存 ~/.s2_api_key chmod 600，**不进仓库**）
  - 动因：006 §5(2) 那条纪律的工具化。arXiv+Crossref 覆盖不到 1991 年前，而本问题答案全在那之前。实证：`"reduced inspection switching rules MIL-STD-105"` S2 返回 25 条、最早 1978，arXiv 一条没有
- 验算脚本（我已亲自跑通 exit=0）: project/rd/audit_alloc.py（S1–S10 公式+算例+自检，330 行输出）、project/rd/audit_alloc_backtest.py（B0–B7 真实数据回测，150 行输出）
- 规模: 6 agents / 1.31M tokens / 485 tool calls
- **核心结论：抽检比例不是从历史质量算出来的，是从目标算出来的。** 同一份数据六个目标给出六个不同 f_i 且方向相反——C 源（p̂=0.18 最差）在「估准整批错误率」下拿最高 3.30%，在「多抓错误」「至少抓一条」下拿最低 1.33%/1.50%。选错目标的代价远大于分配算法的优化收益
- **四个必看陷阱**: (a) 只有「估准」目标给出稳定百分比，其余给的是条数或下界，f=n/N 会随批量变；(b) `n_min = ARL1·D/D_batch` 与 N_i 无关——「同样多批内检出同样退化」等价于每源抽**同样多条数**而非同样比例，与 proportional 相反；(c) Neyman 非单调，p=0.10 与 p=0.90 权重相同（0.3000），p^95>0.5 的源必须直接下线返工不进分配；(d) 自锁风险——历史越长收缩越弱 f 越低，实测 500 条/源后裸 Neyman 只给 A 源 1.364%（27.3 条），不够「4 批内检出 0.05→0.10」的 54.6 条
- **收缩 >> 分配算法**（本页最重要的一条）：源 A 历史 0/20 收缩到 0.026 而非 0；且 A 的 sd(0.0297) 比 B(0.0276) **还大**。回测实测裸 x/n 在预算 40% 无下界时方差比 proportional **更差（1.0364）**，低错误率场景（p≈1%）代价 **996.8x**。分配算法只值 1.1x
- **真实数据回测（唯一需要验证的一条）**: 用一半 case 的历史定 f_i、另一半评分，200 次随机对半——收缩 Neyman 0.8998（赢 10.02%），**逐次胜率 200/200**；闭式 go/no-go 判据预测 1.101x vs 实测 1.111x（吻合 1%）。B0 附带结论：跨维度 sqrt(pq) 谱宽 3.06x 值得倾斜，但同维度内跨 8 个模型批次只有 1.13–1.35x 不值得——**抽检预算按维度倾斜，不按模型批次倾斜**
- **三个 LLM 场景修正**: (1) 质检有误 → 所有 p 换 q、n 除 J²。**v0 实测 judge 的 Se 仅 0.230、J=0.165 → n 膨胀 19.8x（questioning 维度 Se=0.096、83x）**，这是最硬的 no-go，正确动作是先修 Se 不是优化 f_i；Tenenbein 两层设计充要条件 κ·sqrt(c1/c2)<1−sqrt(1−κ²)，实测 κ² 除 dispatch(0.198) 外都需人工贵 71–330 倍才划算 → **不该加**。(2) 簇内相关 → n 乘 D=1+(m−1)ρ。**392 集实测 ρ=0.1274、m̄=15.7 → D=2.87**；医疗 ρ=0.0574–0.141。CUSUM 阈值不重标定时簇相关下 **ARL0 从 500 掉到 196**（误报率翻 2.5 倍），直接用 D 当 ARL1 乘子是保守但安全的。(3) 质量漂移 → 遗忘因子 λ=0.90–0.95 + 版本清零 + f_min 外挂（LLM 源的 p 是跳变不是渐变，switching rules 的自然发现机制靠不住）
- **判死论文机会**: 每个零件都有 1934–1991 精确归属——CSP-1 的 f 与 clearance number（Dodge 1943）/ Dodge-Romig 表行索引就是 process average（1944）/ SkSP-2（Perry 1973）/ MIL-STD-105E switching rules（reduced 约 0.4x）/ 带成本 Neyman（1934, Cochran §5.5）/ Ericson 先验抵扣（1965）/ Page CUSUM（1954）/ Lorden（1971）/ Whittle restless bandits（1988）/ inspection games（Becker 1968, Avenhaus 2002）/ Rogan-Gladen（1978）/ Tenenbein（1972）/ Hui-Walter（1980）/ Dorfman（1943）。**最贴合的先例是 QMP/USP——贝尔实验室 1981 年上线并替换 MIL-STD-105D 的生产系统**，以及 **Johnson-Kotz-Wu 1991 专著 ch.12 标题即 "Stratified populations: grading"**。审稿人只要问「这和 QMP/USP 有什么不同」就结束了。**正确用途是上线，不是投稿**
- **两周动作与 006 §4(d) 产出 1 合并**（可以且应该，它们要测的是同一个 ρ）：保持 006 里程碑不变（200 item × 5 criterion × 32 replicate，固定 prompt + 独立 seed + 禁缓存 + 单模型），**只加一条零成本记录要求** (item_id, criterion_id, cluster_id, replicate_id, seed, prompt_hash, model_version)，交付物从「一张图+两个数」变「一张图+四个数」（+J 分布 +n_min）。净收益：006 原判据「ρ̂>0.05 → 关闭理论线」是纯否证性的，加这一层后同一个 ρ̂ 有了正向用途（ρ̂=0.127 ⇒ 审计样本量乘 2.87，可写进 SOP）
- **落地前提**: Se/Sp、ρ_i、历史 (x_i,n_i) 三个量拿到之前主公式退化为 proportional——**没有仲裁数据时不要做抽减，均匀抽检就是当前最优**
- 更新页面: index.md, log.md

## [2026-08-17] research | 008 QMP/USP 落到 raw/assets 四份真实交付数据 + 两轮独立评审修订
- 页面: wiki/researches/008-qmp-on-delivery-data.md（v2，551 行）
- 数据: raw/assets/ 四份 xlsx（数字人 22767 行/20 标注员/质检 70.2%、微表情 6861/71/72.2%、caption二 920/15/92.4%、caption一 789/21/100%）
  **本项目第一次拿到带真实抽检设计的数据**——医疗 547 与 392 集都是 m=1、f=1，没有抽检率这个变量
- 规模: 主 workflow 6 agents / 1.33M tokens / 385 tool calls / 112 个 project/rd/qmp_*.py；另加 2 个独立评审 agent
- **结论：无论文级火花；有一个概念性重构 + 一批业务价值发现**
- **F1（最高价值）这四条产线做的是 rectifying inspection（抽检即返工，Dodge 1943）不是 sampling inspection**：抽检行「最新作答人」== 审核员 1.0000 (n=15993)、未抽检行 == 标注员 1.0000 (n=6774)，15993+6774=22767 闭合，另三份文件同判据也全为 1.0。**审核结论就是交付物** ⇒ 007/QMP 共有的「估准整批错误率」是错的目标，整套 Neyman/收缩机器在优化业务不需要的量。出厂错误率 = (1−f)·e_标注 + f·e_审核。**一处例外**：idx 19914 审核改了评分但 verdict 空，交付物仍是标注结果
- 其余实证: F4 抽检设计是「全检/恰好一半」两态且 50% 态是**精确配额 SRSWOR**（7 人 |n−N/2| 全 ≤1，抛硬币下联合概率 1.659979e-09，精确二项 CDF 独立复算命中）⇒ F5 必须用 FPC（SE 0.00250→0.00136，小 1.83x；与精确 SRSWOR 公式 S²=N/(N−1)pq 到小数第六位相同）；F6 **四份文件一致显示审核员方差 ≥ 标注员方差**（caption_t1 全检零选择偏差对照组：标注员 signal SD=0.0000/χ²=19.16 df=20 disp=0.958，审核员 0.0696/χ²=56.96 df=16 p=1.687e-6）；F2 分配单位应是**标注评分层不是人**（层 p 谱宽 4.83x、sqrt(pq) 谱宽 1.91x，逐人 Neyman 仅省 0.19%，前瞻 yield lift 层 1.271x vs 人 1.054x）；F3 现行抽检量相对「估准率」过剩 3.7–14.8x；F10 已有 **m=2 的 25643 对**（dh κ=0.7216、me 评分 0.7600、标签 0.7814），Searle 标度下同精度总判定预算只要 0.30x ⇒ **不要造 m=16，改做 5% 盲第二审核**
- **修正 007 两处**: (i) 真实设计效应 D=1.2–1.4（从实际抽检流 ARL0 衰减直接测）而非 7.72；(ii) **评分层是 stratum 不是 cluster**——按层分层抽检让方差下降 6.3% 而非上升；另建议 Step 0 加 Step −1（先剥审核员与抽检设计）且判据应换成「目标是 rectifying 还是 estimation」
- **两轮独立评审（本轮最重要的流程）**：
  - 数字审计 agent（**不看任何已有脚本、从 raw xlsx 重新实现**，脚本 project/rd/rev008_numbers.py，exit 0）核 40+ 条
  - **A1 最严重：§3「残差精确归零」是同义反复**。因 w=clip((f−0.5)/0.5,0,1) 且全样本 min f=0.5000（clip 不生效）⇒ p_mech 与 f 精确共线（1−r=0.0e+00）⇒ 最小二乘残差与回归元正交 ⇒ r(f,resid)≡0 对任意 y 恒成立。我用 5 组纯随机 y 验证得 −2.8e-17…−1.0e-15、p 全 1.0000，与原报的「−0.0000, p=1.000」不可区分。更糟：r(p_obs,p_mech)=0.793377 与 r(p_obs,f) **是同一个数**，「解释 62.9% 方差」就是待解释相关系数的平方。**§3 已整节撤回重写**，测量尺度混淆降级为「与数据一致但未被本页证实」，唯一非平凡证据改为 F7 的 MH OR 阶梯
  - A2 严重: F7/F8 的 0.1387/0.0750/χ² 8.2e-35 **穷举 6 类 cell 定义 × 12 组阈值均复不出**（最接近误差 0.0037）⇒ 已换成定义写明可复现的版本（cell=(标注员×批次)、FULL f≥0.99 / HALF f<0.60 → 0.1405/0.0770、1.82x、6.35pp=25.4×SE、χ² 2.84e-18）
  - A3 严重: F9 的 χ² p=0.182 复不出，且**仅按人分 cell 时明确拒绝（p<1e-6）**；人×批次 0.061、人×批次×日 0.354、人×日 0.942 ⇒ 删掉「近似 MCAR」强措辞
  - A4 严重: A6「边界层流出/流入 15.9x」**方向就是错的**（流入 503 > 流出 406，比值 0.81）⇒ 已删除
  - A5 中: F2「7 人」应为 **8 人**（第 8 人 f=0.5677，页面自己的 n=3121 只有 8 人才凑得出）；「产量占比」实为**抽检行占比**（真产量占比 0.7152/0.2314/0.0534）
  - 另 8 处小错已改（κ 0.7883→0.7814、F1「无例外」有 1 行例外、history 只有 dh 是实证、Σz²=0.785 复不出、cell 余数 16→19、6.44pp→6.35pp、1.86x→1.82x）
  - **逐位命中的部分**: F1 主判据、F4 联合概率、F2 全部 n/p/三个 sqrt 谱宽、F8 朴素合并、dh/me 评分 κ、两个 Bowker、caption_t1 四个数、F5 FPC 三数与公式用法、§5 六个前提数、B4 十二个交集、caption_t2 配额指纹
  - **§7.4 新增「尚未独立复算」清单**（F3 ARL0/D、F6 signal CV 与置换 p、F7 MH OR 与 R²、F2 前瞻 lift、F10 ICC/Searle、F11 HW 全部、F12）——引用前须先复算
- **不得引用**: Hui-Walter 全链（npop=4/5 时条件独立被拒 p=0.0049/0.037、审核 Sp 撞 1.0000 边界解、换分层换一组数）⇒「审核员误判占 22.7%」「judge 天花板 0.9194」均为方向性启发
- 更新页面: index.md, log.md

## [2026-08-17] research | 008 第二轮修订：逻辑/归属评审判「需修订，含两处硬错误」，已全部落实
- 页面: wiki/researches/008-qmp-on-delivery-data.md（v2 → 763 行，新增 §7.5 逻辑评审记录 + §7.6 确认稳的部分）
- 评审规模: 2 个独立 agent（数字审计 140K tokens / 20 calls；逻辑归属评审 139K tokens / 39 calls）
- **硬错误 1（M1）F1 的出厂错误率表整张建立在本页 F11 自己否掉的 Hui-Walter 上**，且 §8 负面清单第 3 条明文禁止引用「任何 Se/Sp 或真实错误率数字」——表里每个数字都是这类。§5 原写「F1 不打折反而更强」把「框架不需要 gold 假设」与「数字不依赖 HW」混为一谈。更深一层：outgoing=(1−f)e_标注+f·e_审核 这个线性式**本身内嵌 F11 拒绝的条件独立**（假定 e_审核 与「标注员是否错了」独立，而同一条目难度必然诱发正相关 ⇒ 真实出厂率 ≥ 公式值）。按 006 §5(3) 三问筛：假设的 / 无声失效 / 本轮数据不可检 ⇒ **应硬停**。**处置：整表撤下加⛔框，写明三条理由 + 四条隐含假设；「砍掉 47.5%」= 1−e_审核/((e_标注+e_审核)/2) 完全是 e_审核/e_标注=0.356 一个比值的函数，而该解里审核 Sp=1.0000 是边界解（字面假设「审核员从不改坏一条对的」）**
- **硬错误 2（M2）「007 的 D=7.72」是错误归属**。我 grep 全仓核实：7.72 只出现在本轮自己的脚本（qmp_53_fmin.py / qmp_54 / qmp_55 / qmp_76，标注「按评分层聚类, m=50, rho=0.137」）与 v1 正文，**007 里根本没有 7.72**（007 的 D=2.87，来自 392 集 ρ=0.1274/m̄=15.7）。这是本轮自造的错被写成对上游的修正。已改写 A4
- **M3 F1 判据从 `最新作答人` 换成交付内容本身**（评审指出前者可能只是平台「最后操作者」字段）。我一手验算 `最新结果` JSON（解析成功率 1.0000）：抽检行 交付评分==审核1评分 **1.0000** / ==标注评分 0.8801；未抽检行 ==标注评分 1.0000；**1917 条分歧行交付值 == 审核员 1.0000、== 标注员 0.0000**。结论不变但证据换硬。附实况：`当前节点` 全为「审核2」但 `审核2_user` 全空（存在未运行的第二审核节点）
- **M2' 「目标函数错了」是过度声称**：两个目标不在存在性上冲突（rectifying 下抽检同时完成返工与采样，估计是免费副产品），只在边际分配上分歧，而本数据分歧只值 1.27x。**且 007 §1 本来就把 rectifying 列为目标 (2)/(2')**，其核心警告正是「选错目标的代价远大于分配算法的优化收益」⇒ **本页发现的是「命中 007 的目标 (2) 而非 (1)」，是确认不是反驳**。删掉「整套 Neyman/收缩机器都在优化业务不需要的量」
- **M5 两个 D 必须分开**：CUSUM 需要的是抽检流的**序列相依因子**（实测 1.19–1.42，方法正确）；估计整批率需要的是审计样本的**簇效应**（审核员当簇：11 人各审约 1450 行、审核员级率 0.0859–0.1976 即 2.30x ⇒ deff≈18）。**「过剩 14.8 倍」只在忽略审核员方差分量时成立，与本页 F6/F7/F8 的主结论冲突** ⇒ F3 标题与表已加限定「当前审核员构成条件下」
- 其余已落实: M6（F2 的 4 个切分累积嵌套不独立 + 微表情 `tag`=0.765 反向 + 预算曲线未经前瞻验证，三条限定入表）、M7（A2 与 A6 绑定——对定义性分歧做 100% 审核不修好任何东西，且 0.2901 只压在 162 行/产量 5.2%）、M8（A3 先口径后 SE，否则是精度剧场）、M10（F6 的 signal SD=0.0000 是 max(0,·) 截断产物，disp=0.96<1 必然取 0，可用证据改为不对称 deviance 增量与置换 p）、M11（F10 的「预算比 0.30x」在比较不可通约的两个 ICC——Bowker 已证两 rater 不可交换，B1 的论据改为「能解开条件独立与主效应/交互」）
- **归属缺口（评审检索确认，v1 全未引）**: G1 rectifying/AOQ 首出 **Dodge & Romig 1929** BSTJ 8(4):613–631（Dodge 1943 是 CSP-1，引错）；G2 审核员会误改时的 AOQ 应引 **Case-Bennett-Schmidt 1975** JQT 7(1):28–33（v1 引的 1973 是 CSP-1 under inspection error）；G3 A2 的先例是 **Deming kp 规则 / all-or-none**（Out of the Crisis pp.349–396）；G4 层边界 **Dalenius-Hodges 1959** + 因分层变量在未抽检行可观测故术语应为 **post-stratification（Holt-Smith 1979）**；**G5 最大缺口——「审核员方差>标注员方差」整条 rater severity / rater main effect vs rater×ratee interaction 线未引**（Hoyt 2000 Psych Methods 5(1):64–86；Kish 1962 JASA 57(297):92–115 直接抓到 M5 的矛盾；many-facet Rasch 的 Linacre 1989 书 Crossref 无记录、书目未核）；G6 rater drift（**Leckie & Baird 2011** JEM 48(4):399–418 把漂移建模为「已批改份数」的函数，正对本页 f/强度问题；Myford & Wolfe 2009 是 A5 的现成方法学）；G7 F8 的 IPW 正典 Begg & Greenes 1983
- **六条纪律违反小结（评审判定）**: 纪律 1/3/4/5 均违反（误设检查未在头条前执行、F1 的条件独立命中「失效+不可检」应硬停却发布、两处本可 20–30 行算清却只做 prose 对比、验证行格式不合规）；纪律 2 部分违反（方向对但最重要一行错 + rater-effects 整条线缺失）；纪律 6 形式满足实质同 3（B1 是 F1/F6/F7/F11 的共同 kill test 却排在 F1 表之后）
- **评审确认稳的**: F1 结构性结论（改判据后是全文最硬的一条）、F4 两态+精确配额、F5 方向性论点、F9（使外推链成立）、F10 的 m=2 与 Bowker 非对称性、F11 本身、F3 测 D 的方法、§4 裁定、§8 负面清单。另指出 Step −1 修正的力量所在：**裸谱宽 1.545 → 剥离后 1.174，恰好跨过 007 的 1.3x 门槛**落到「不做逐人差异化」一侧——已明写
- 负面清单新增 2 条（第 11/12 条）：「过剩 14.8 倍」不可与「审核员方差主导」同时引用；F1 出厂率点估计不可引用
- 更新页面: index.md, log.md

## [2026-08-18] engineering | 脚本分流 + A3 报数口径工具 + B1 实验设计（C→A→B 三项全部落地）
### (1) 112 个 qmp_*.py 分流（任务 C 的一部分）
- **29 个承重脚本留在 project/rd/，84 个探索残留移入 project/rd/archive/qmp_round8/**
- 分流方法（可复核，写进 README §3）：种子 = 008 正文引用的 19 个 + 点名支撑具体发现的 10 个；闭包 = 种子 ∪ 传递 import 依赖（只额外拉进 qmp_apply，因 qmp_bogie 需要）；承重 = 闭包 − qmp_53_fmin
- **qmp_53_fmin.py 单独移入归档的三个理由**：(i) 它就是 D=7.72 这个错误的来源（标注「按评分层聚类, m=50, rho=0.137」）；(ii) 已被 qmp_76_fmin_corrected.py 取代；(iii) 它本身 crash（audit_alloc.py:214 的 bern_cusum_arl 在 p1=p0*12>1 时 math domain error）。008 仅在 §7.5 M2 引用它作为**错误的出处**
- **验证**：29 个承重脚本 smoke-test **全部 exit 0**（先跑 qmp_60_verify_twostate.py + qmp_86_build_me_mode.py 生成 /tmp/dh_mode.pkl 62MB 与 /tmp/me_mode.pkl 15MB）；依赖检查「承重 import 归档」**0 violations**；qmp_core.py 两侧都需要，在 archive 内留符号链接
- **README 全面校订**（project/rd/qmp_README_round8.md，91 行）：新增承重脚本索引表（按 008 的 F1–F12 编号，标注每个脚本产出的关键数字 + **是否经独立复算**）、「已知不可引用的输出」表（HW 全链 / F1 出厂率点估计 / 任何 D=7.72 / qmp_71 的 §3 残差检验）、分流方法、相关文件表
### (2) C：补完 008 的 M9/M12（任务 C 的另一部分）
- **M9**：§3 顶部警示框补「数字出处的更正」段。v1 写的 −0.0000 来自我用 w=(f−0.5)/0.5 直接构造的版本；而承重脚本 qmp_71 用的是**实测 FULL 占比**（非仿射），实际打印 r(f,p_mech)=0.9989、r(f, p−proj)=0.0076 (p=0.975)、**partial r=+0.1588 (p=0.504)**。两者结论同向但 v1 把三个量当成一个，且报的数不是脚本输出
- **M12**：新增 **§7.7 验证行表**（006 §5(5) 要求的格式：路径 + 命令 + 打印数字 + 日期），15 行覆盖全部承重声明；§7.5 的 M1–M12 状态全部标为已落实
- 顺带修正 §7.5 表头（原写「M9/M12 见下」）、归属缺口段（注明 12 个 DOI 已逐个 Crossref 核实 12/12 命中）
### (3) A：报数口径工具 + 提案
- **project/rd/report_intensity.py**（新）：输入交付 xlsx，输出按审核强度分档的三行 + FPC 区间。默认 cell=(标注员×批次)、FULL f≥0.99 / HALF f<0.60，自动跳过 n<30 的档
- 开发中修掉三个 bug：字符串里的字面 `%%`、f=1.0 档的 FPC SE=0 未标「普查」、caption_t2 的 HALF 档 p=0 导致 ZeroDivisionError（现改为 `n/a` 并加 MIN_N=30 守卫）
- **四份交付数据全部 exit 0**。数字人：FULL 0.1405 (n=3147) / naive 0.1125 (n=15993) / HALF 0.0770 (n=4105)，**摆幅 1.82x = 6.35pp = 25.4×二项SE**，与 008 F7/F8 逐位一致
- **微表情独立复现且更极端**：FULL 0.2146 (n=848) / naive 0.1389 / HALF 0.0775 (n=697)，**摆幅 2.77x = 13.71pp = 27.9×SE**。据此更正 008 §8 第 6 条——「微表情不可复现」只适用于 v1 那两个未写明定义的数值，**统一 cell 定义下它确实复现了口径摆幅**
- **project/design/a3-reporting-convention.md**（新）：三条变更（带审核强度标注 / 逐人排名不报 / SE 用 FPC）+ 执行顺序（**先口径后 SE**，否则是精度剧场）+ 「这个变更不声称什么」三条（不声称哪档是真实率、不声称审核员质量差、不要求改抽检率）
### (4) B：盲第二审核实验设计
- **project/rd/b1_power.py**（新）：三个目标的样本量需求实算
- **规模更正**：008 §6 原写的「随机 5% ≈ 1140 条」**不够**。1140 条时每审核员 104 条，检出最严 vs 最松审核员（0.0859 vs 0.1976，谱宽 2.30x）的**功效仅 0.50**——等于抛硬币决定能不能测出审核员差异，而这恰是 008 的主结论。**改为 n=2000**（占已审核 12.5%、总量 8.8%）：每审核员 182 条功效 **0.87**；HW 三通道 2×2×2 最稀 cell 期望 28.7 条；20 标注员 × 2 盲审员交叉每格 50 条。008 §6 B1 已加规模更正框
- **project/design/b1-blind-second-audit.md**（新）：设计（盲 / 从已审核的 15993 条随机抽 / **必须交叉：每标注员被 ≥2 个盲二审员看到**，否则审核员差异与条目难度不可分离）+ 四条判据 J1–J4（J2 若通过则 F1 的出厂率表可解禁）+ 经典归属（Hoyt 2000 / Kish 1962 / Leckie-Baird 2011 / Myford-Wolfe 2009，4 个 DOI 已 Crossref 核实）+ 与其他动作的关系（不依赖 A3、是 A5 的前置、不解决 B2、替代「造 m=16」但论据要换）
- 更新页面: wiki/researches/008-qmp-on-delivery-data.md（→827 行）, project/rd/qmp_README_round8.md, log.md

## [2026-08-18] engineering | 写 HANDOFF.md + 引入 openspec 作为项目管理骨架
### 起因
context 过长需重启，且 008 收尾后剩余动作全部卡在业务侧决策上，需要一个不依赖长 context 的交接面。

### (1) HANDOFF.md（新，tracked）
重启入口文档，8 节：磁盘挂载恢复步骤 / spec 系统语义映射 / 能推进 vs 不能推进 / 环境陷阱 / 安全约束 / git 状态 / 产物索引 / 建议 skill。
**§1 置顶写挂载恢复**：本次 session 中途外置盘 `/Volumes/baseH` 掉了一次（表现为 `cd: no such file or directory`），
用 `diskutil list` 找到 disk4s1 后 `diskutil mount disk4s1` 恢复，仓库完整性已核（827/93/99/99/306/197 行全部在）。

### (2) openspec 初始化（v1.4.1，schema=spec-driven）
`openspec init --tools claude --force` ⇒ 生成 `openspec/config.yaml` + `.claude/commands/opsx/`（5 个命令）+ `.claude/skills/`（5 个 skill）。
**已核实注入是纯新增**：`diff` 备份与现行 CLAUDE.md 为空，四个 `wiki-*.md` command 未被触碰。
`config.yaml` 写了项目上下文（说明本项目的 capability = 研究与报数规范、change = 待决策提案）与 4 条 per-artifact rules
（proposal 必须写「不声称什么」、spec 的数字必须带出处且未独立复算的不得入 spec、design 的 Risks 必须判断「变保守还是无声失效」、tasks 的新数据采集必须先有功效计算）。

### (3) 四个 spec（`openspec/specs/`，= 当前已验证的事实与纪律）
- **evidence-integrity**（5 requirement）：验证行四元组要求、独立复算的定义（不看原实现、从 raw xlsx 重写，先例 rev008_numbers.py）、**7 行禁引表**（HW 全链 / F1 出厂率点估计 / 任何 D=7.72 / 22.7% 与 0.9194 / 「过剩 14.8 倍」与「审核员方差主导」不可同时引 / qmp_71 的 §3 残差 / 「m=16 预算比 0.30x」）、三问筛、经典归属先于会议检索
- **delivery-audit-design**（5）：四文件规模表、rectifying 判据（交付内容级：1917 条分歧行交付值 100% 等于审核员）、两态+精确配额（1.659979e-09）、FPC 小 1.83x、四文件永不可通约（交集全 0）
- **quality-metric-reporting**（5）：三档摆幅 1.82x=25.4×SE、微表情独立复现 2.77x=27.9×SE、逐人排名不可报（r=+0.793 与 62.9% 是同一个数）、口径先于 SE、报数工具契约
- **audit-allocation**（6）：目标决定 f、四步程序（含 Step −1）、f_min 与 N_i 无关、**两个 D 必须分开**（序列相依 1.19–1.42 vs 簇效应 ≈18）、分配单位是层不是人（裸谱宽 1.545 → 剥离后 1.174 跨过 1.3 门槛）、边界层先改判据

### (4) 三个 change（`openspec/changes/`，= 待业务侧决策）
- **a3-reporting-convention**：proposal + delta spec（三行格式 / JSON 契约 / 逐人字段约束）+ design（4 个决策 + Risks 表）+ tasks（1.x 已完成 7 项、2.1 唯一阻塞点、3.x 落地、4.x 验证）
  **顺带核实并更正了 tasks**：原写「当前 JSON 未含 swing_in_se」是错的——实测 `swing = {ratio: 1.8245, gap_pp: 6.3472, gap_in_se: 25.3982}` 已存在，字段名是嵌套的 `swing.gap_in_se`。delta spec 已按实测字段名写死
- **b1-blind-second-audit**：proposal + delta spec（盲 / 随机不按可疑度 / 交叉 / n=2000 三目标功效表 / 四条判据 J1–J4 且 J2 是禁引表的解禁开关）+ design（含「按三问筛本设计不命中硬停，**但界面回显那一条只能事前核**——一旦开跑污染在数据里不留痕迹」）+ tasks（3.1 事前核界面为最高优先）
- **qmp-followups-backlog**：登记 A1/A2/A4/A5/A6/B2/B3/B4 八条及依赖顺序，delta spec 写成三条硬约束：**A2 MUST NOT 早于 A6**、**A4 MUST NOT 早于 B3**、**A5 MUST NOT 早于 B1 的 J1/J3**（否则月报把循环量固化成 KPI）

### (5) 安全修复（public 仓库）
- **`raw/assets/*.xlsx` 之前是 untracked 但未被忽略的** —— 一次 `git add .` 就会把含真实标注员/审核员姓名的四份交付数据推到公开仓库。已加进 `.gitignore` 第 18 行并用 `git check-ignore -v` 验证生效
- **从 tracked 文件清掉 3 处真实人名**（008 两处、log.md 一处）改写为「第 8 人」。已用 `git log --all -S` 确认该人名从未进入任何 commit
- 复核 openspec/ 与 HANDOFF.md 无人名、无 s2k- key 泄漏

### 验证
- `openspec validate --all --strict` ⇒ **7/7 全绿**（4 spec + 3 change）。过程中修了 6 处 validator 报错：requirement 正文必须含 SHALL/MUST（5 处，把约束句提到表格前）、change 必须有至少一个 delta（backlog 补了 followup-sequencing）
- `openspec list` ⇒ 三个 change 均 in-progress（已完成/总任务 6/15、4/20、3/11）
- `python3 project/rd/report_intensity.py <数字人.xlsx>` 重跑 exit 0，三档 0.1405/0.1125/0.0770 与 008 F7/F8 仍逐位一致（掉盘重挂后复核）
- `git lfs install` 已重新生效（提交 raw/papers/*.pdf 前的前提，否则变 131 字节 pointer）
- 未提交产物已备份到 `~/wiki-hub-backup-20260818/`（12 个文件）

### git 状态
**仍未提交任何内容**（从未被要求）。tracked 侧待提交：M CLAUDE.md / index.md / log.md / .gitignore，?? HANDOFF.md、openspec/、.claude/commands/opsx/、.claude/skills/、wiki/researches/004–008、raw/papers/ 9 篇 PDF、raw/news␠␠/ 1 个 md。
- 更新页面: index.md（头部加 HANDOFF 指引，页数 165→170、PDF 239→251）, log.md
