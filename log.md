# Wiki 操作日志（压缩版）

> 2026-08-30 由 549 行压缩至百行以内；**全文备份: `raw/log-full-backup-20260830.md`**（md5 69feb9b3…）。
> 压缩原则：每条目保留 日期 | 类型 | 结论与关键产出路径；数字细节、评审过程、禁引清单等查全文备份或对应页面。
> ⚠ 禁引约束（HW 全链、D=7.72、出厂率点估计等 7+2 条）正式版本在 `openspec/specs/evidence-integrity/spec.md`，不依赖本日志。
> ⚠ 2026-09-13 合并 github/main 时远端仍是**未压缩**的 442 行 log 世系；本文件保留压缩格式，远端独有的两条（08-21 / 08-20）已压缩收录于下，长文原样可从 `git show <merge>^2:log.md` 取回。

## [2026-10-31] ingest-raw | portfolio S-A（标签质量审计）6 篇、S-C（多元视角）13 篇 PDF 入 raw/papers（manifest 已重建）
- 仅入库原文，未建摘要页；报告见 portfolio `Project/notebooks/2026-10-31_后续方向调研A-标签质量审计_v1.0.html`、`..._后续方向调研C-多元视角_v1.0.html`。遗留：PhyloLM（2404.04671）PDF 第 53 页后缺失；2510.22954 疑似重复归档，待 lint。撰写者：主 session agent（portfolio）· 2026-10-31 18:55

## [2026-10-31] ingest-raw | portfolio S-B 调研（判官同质化）新增 7 篇 PDF 入 raw/papers（manifest 已重建）
- 2211.13972 算法单一化与结果同质化、2307.05862 生态系统层面同质结果、2404.04671 PhyloLM、2407.09435 MUSCLE、2011.09161 PCT（负翻转）、2610.18786 LLM 集成增益分解、2609.29769 Rubric 判官「错在同一处」。仅入库原文，未建摘要页；报告见 portfolio `Project/notebooks/2026-10-31_后续方向调研B-判官同质化_v1.0.html`。撰写者：survey agent（S-B）· 2026-10-31 18:45

## [2026-09-14] recovery | 从 git-LFS 历史恢复 974 篇 PDF（本机语料补齐至 1347/1355）
- 新增 `scripts/restore_from_lfs.py`：按 manifest 从 commit `1904fce` 的 LFS 指针恢复 PDF（`git cat-file blob | git lfs smudge`），**每篇落盘前校验 sha256**（manifest 的 sha256 即 LFS oid），幂等可重跑。补上了仓库此前缺的这条恢复路径——`fetch_papers.py` 只会从 arXiv 重下，而这些论文的字节就在 LFS 里。
- 执行：6 路并行各约 437 MB，**971 篇全部成功、0 失败**；另按 oid 在历史中匹配旧名恢复 3 篇改名件（`dalle3-caption`→2309.06222、`internvl-2.5`→2412.05819、`2405.15925-autoeval-done-right`→2405.15925-mucm-net，正是 CLAUDE.md 错配表里那几个）。
- **独立验证抓到一个自造 bug（已修）**：盘上曾有 201 个 132 字节的 LFS 指针存根，来源是先前为绕开 smudge 超时而用 `GIT_LFS_SKIP_SMUDGE=1 git restore`，事后漏做 `git lfs checkout`；漏检原因是用了 `find -size -1k`——**`find` 的 `-size` 向上取整到整块，`-1k` 只匹配空文件**，132 字节永远匹配不上。已改为按文件头判断（`%PDF` vs `version https://git-lfs`），并用 `git lfs pull` 补齐。
- 终态核对（逐篇 sha256）：manifest 1355 条 / 盘上真实 PDF **1347 篇 / 异常 0 / 指针存根 0 / 无 .restore-tmp 残留**，`raw/papers` 3.6 GB。仍缺 8 篇（1906.03711、2406.07791、2503.19828、2505.23183、2509.20287、2603.03319、2608.03437、2608.10045），均从未进过 git；本机 arXiv 三个域名全部 `curl exit 35`（SSL 被拦），待网络可用时跑 `fetch_papers.py`。

## [2026-09-13] merge | 同步 github/main（raw/papers manifest 化 + 语料扩容 + 9 个新页）
- 两侧自 `e1c58d1` 分叉：本地 10 个 commit（researches 004–010、judge 聚合 source 群、log 压缩）vs 远端 4 个。已 merge，非 fast-forward。
- 远端的结构性改造（**以远端为准**）：`raw/papers/` 从「PDF 全量入 LFS」改为「`manifest.jsonl` 为真值源 + PDF 本地缓存」三层制——可重取的（access: arxiv|acl）gitignore、按需 `scripts/fetch_papers.py` 取回；不可重取的（unknown）留 LFS。新增 `scripts/{build_manifest,fetch_papers,enrich_arxiv_titles}.py`。详见 CLAUDE.md「论文 PDF 的分层管理」。
- 远端新增 9 页：concepts 2（mixture-proportion 单边可识别性、sign-solvability 定性矩阵论）+ sources 7（Sekar-Deming 1949、Horowitz-Manski 1992、2410.18272、2201.13132、2307.02191、1806.02051、2509.22242）；另 MT-Bench 页 Elo 归属勘误、4 份错配 PDF 更名、10 组重复 PDF 各删一份。
- 冲突 3 处均按「两侧都保留」解决：`.gitignore`（本地 `raw/assets/*.xlsx` 禁推规则 + 远端 papers 缓存策略）、`index.md`（新增行按日期归并 + 表头重算）、`log.md`（保留压缩格式 + 收录远端独有两条）。`CLAUDE.md` 自动合并干净。
- **过程事故（已恢复，无数据丢失）**：前两次 merge 在 LFS smudge 阶段被超时中断，留下半完成工作区（分别删了 128 / 98 个 PDF），均以 `git restore --source=HEAD` 复原并核对 `git diff HEAD` 为空；第三次改用 `GIT_LFS_SKIP_SMUDGE=1` 通过。**教训：本仓库任何涉及大量 LFS 文件的 git 操作都应先关 smudge，事后再 `git lfs checkout`。**
- **PDF 落盘现状（经核查，含一处自我更正）**：manifest 1355 条，本机磁盘仅 373 篇。核查结论：这 4 个远端 commit **不是在本工作副本产生的**——`git reflog show github/main` 显示本地对它们只有 2026-09-13 的 `fetch`，而本副本自己的推送记录都是 4–5 月的 `update by push`；两个挂载卷与 home 下也只有这一个 clone（按缺失文件名与 `manifest.jsonl` 全盘搜索均零命中）。
  缺失的 982 篇**并未丢失**：971 篇的 LFS 对象仍在 GitHub（已实测单篇 `git lfs fetch github 1904fce --include …`，本地对象 317→318、字节数与 manifest 一致）、3 篇是改过名的（按 sha256=LFS oid 在历史中匹配到旧名）、仅 8 篇从未进过 git（只能按 manifest 的 arXiv url 重下）。
  **更正**：先前把恢复路径说成「跑 fetch_papers.py 从 arXiv 下 2.65 GB」，实际首选是 GitHub LFS（远端 commit 自述其 ~3 GB LFS 对象未回收）；且先前断言「那批语料在远端机器上」属未经核实的推断，已按上述可核查事实改写。
- 本轮登记：新增 `scripts/register_new_papers.py`（**只追加**，因 `build_manifest.py` 按磁盘重建会覆盖 manifest、在缓存不全时静默删记录），把本地 58 篇登记入 manifest（1297→1355，逐字校验原 1297 条零丢失零改动）；并按策略把 37 个可重取却仍被跟踪的 PDF `git rm --cached`（文件留盘、manifest 有 url+sha256、历史里也在）。

## [2026-08-21] ingest | 排序部分识别两篇全文核（远端条目，压缩收录）
- source 页 2：`wiki/sources/2410.18272-partially-identified-rankings-from-pairwise-interactions.md`、`wiki/sources/2201.13132-identifiability-of-mixtures-of-ranking-models.md`。
- Crippa & Fedchenko：部分识别来源是**图不完整**（观测量在被观测边上精确无偏），非参数 SST 下需图直径 ≤2 才点识别，锐识别集用 moment-inequality 刻画 + 似然比检验。Zhang et al.：两组分 BTL/MNL/PL 混合的一般可识别性走代数几何（Gröbner 基 + Zariski 闭集），混合权重是待点识别连续参数。

## [2026-08-20] ingest | 标注者变异导致排行榜重排：跨领域实测两篇（远端条目，压缩收录）
- source 页 2：`wiki/sources/1806.02051-why-rankings-of-biomedical-challenges-interpreted-with-care.md`、`wiki/sources/2509.22242-clinical-uncertainty-impacts-ml-evaluations.md`；归属 `wiki/concepts/annotation-noise-and-pipeline-quality.md`。
- **「换参考标注者会换冠军」2018 年已有大样本实测**（Nature Communications）：13 组两两观察者比较中 15%/46%/62% 换序；bootstrap 下「冠军仍是冠军」的任务在 DSC/HD/HD95 只占 21%/11%/9%。**把标注置信度写进指标同样重排**（ML4H 2025）：CheXpert-Pneumothorax 上 s-AUROC 与普通 AUROC 排序 R² 仅 0.465（同任务 AP 0.983）。根因是报告缺失：66% 挑战赛任务未描述参考标注如何产生。
- 已标注的反面事实：`arXiv:2605.04624`（AuditRepairBench）**v2 已由作者撤稿**，其 "evaluator-channel ranking instability" 与真人标注通道无关，不得引用。
- 检索条件（须随结论引用）：该轮 **WebSearch 零调用**（配额耗尽）、**OpenReview 全通道不可达**，故「未检索到」不得作空白证据。遗留：Gordon et al. 2021 *The Disagreement Deconvolution* 未获全文。

## [2026-09-01] ingest | Kohli 2026 另两篇（标注饱和 + 推理链结构审计）
- 起因：追查 [Nine Judges, Two Effective Votes](wiki/sources/2605.29800-nine-judges-two-effective-votes.md) 作者的近期工作，找到同人 2026 年另两篇，均建 source 页 + PDF 入 `raw/papers/`。
- `wiki/sources/2605.29797-metric-dependent-annotation-saturation.md`（Apple，与 29800 同日提交、编号差 3、**互不引用**）：**标注饱和点取决于指标**——ChaosNLI 子抽样，KL 在 N≈10 拿到 87–95% 改进，熵相关性要 N≈20–50；N=3 时两者差 30pp（p<.0001），N=50 才无差异。N=5–10 是跨种子方差最大的区间（%熵相关 std 9pp/6pp）。前置结论：label smoothing 五个 α 全不敌软标签（Δr +0.154～+0.197），因平滑是题目无关的；Dirichlet 伪计数补 KL 99% 但补熵相关只 87%；Dawid–Skene 在 DICES 上每一格都更差。
- `wiki/sources/2607.19678-reference-free-reasoning-audit-hypergraph.md`（QMUL，单位与前两篇的 Apple 不同，关系无据）：**把同一批 LLM 从"整体裁判"降级为"局部 4 类 NLI 标注器"、判定交给确定性 AND–OR 搜索**，开放式临床推理上 balanced-F1 +0.19～+0.47；judge 的失效模式是**过度接受**（UroReason 上开源 judge TNR 0.041–0.228，前沿 API judge 也只 0.152–0.434）。两域失效结构不同：数学 Orphan≈Unsupported（断链），医疗 Orphan 是 Unsupported 的 4.3–7.0×（无锚点断言）。
- 两页均标注了原文未自述的问题：29797 有 4 处数字不一致（N=3 的 %KL 81 vs 79、Table 11 单种子值、称 14 表实到 13、两表 hard 基线不同）、全文无 bootstrap CI；19678 **未报标注者间一致性**（grep kappa/agreement 零命中）、无任何 CI/显著性/种子信息、承诺的 F1₀ 与 τ 消融表缺失、Table 1(b) 的 Ours-worst 行不对应 1(a) 任何单行、标签体系主文 4 类 vs 附录 3 类。
- 两篇与 29800 的连接原文都没做，是可直接用的空位：**扩 judge 规模不解决问题（29800）+ 单 judge 系统性过度接受（19678）⇒ 必须改判定过程本身**；而分歧信号本身**也不能靠 5 个标注者稳定测出来（29797）**。
- index.md 计数 179→181 页、135→137 source、274→276 PDF。


- log.md 由 549 行压缩至百行内，全文备份 `raw/log-full-backup-20260830.md`（md5 起止核对一致）。
- 新建 `wiki/researches/010-multi-judge-fusion-survey.md`：judge 融合四族全景（规则 / 潜变量 / 交互生成 / PPI 纠偏）+ 承重负面结果（9 judge 有效票 ≈2.2、oracle 加权只关 ≤11% Condorcet gap、DS 高相关下反噬、同家族相关仅 +0.047）+ 工程决策树。证据分三档标注（库内通读 / 全文在手未通读 / 仅检索摘录）。
- 新增 raw 材料 `raw/papers/fulltext-txt/`（PoLL、Meta-Judges、Meta-Judging 综述全文文本）；**遗留**：RoPoLL/ChatEval/2510.12697/2510.01499 全文未获取（arXiv 直连 SSL 被拦 exit 35），六篇均未建 source 页。
- index.md 补账：8/29 轮的 7 个 judge 聚合 source 页 + 009 此前未入索引，本次一并补入；计数更新 170→179 页、128→135 source、253→274 PDF。

## [2026-08-26] QA 第 19 轮（席位 X）落地 | report_intensity.py
- X-1 结构化提取不得短路方向扫描（先剥后挖 + 兄弟字段 word-token 反证）+ X-2 问号字元补表。verify_round18.py 54 条全绿、14 验收器 3079 条全绿，工具 md5 冻结 `85aa…`。报告 `project/qa/attack_round19/`；台账 tasks.md §5.9v、6.28 勾、6.29 建。
- （第 20 轮席位 Y 审计与后续见 `SESSION_HANDOFF_20260827.md`：判不可 archive，Y-1..Y-4 修复已写入工具但验收/回归/记账未完成。）

## [2026-08-26] QA 第 18 轮（席位 W）落地 | report_intensity.py
- W-1 否定域从字面窗口改为「方向存疑」独立桶（承认词法极限，正向词+否定/疑问并存 ⇒ 封可接收级）+ W-2 声明不得丢已见证据（分歧行计入 u）。13 验收器 3025 条全绿。报告 `project/qa/attack_round18/`。

## [2026-08-18] engineering | HANDOFF.md + openspec 骨架
- 引入 openspec（4 spec: evidence-integrity / delivery-audit-design / quality-metric-reporting / audit-allocation；3 change: a3-reporting-convention / b1-blind-second-audit / qmp-followups-backlog），validate 7/7 全绿。
- 安全修复：`raw/assets/*.xlsx`（含真实人名）加入 .gitignore；tracked 文件清掉 3 处人名。HANDOFF.md 写挂载恢复/交接面。git 仍未提交任何内容。

## [2026-08-18] engineering | 脚本分流 + 报数口径工具 + B1 实验设计
- 112 个 qmp_*.py 分流：29 承重留 `project/rd/`（smoke 全 exit 0），84 归档。新建 `project/rd/report_intensity.py`（三档报数 + FPC）：数字人摆幅 1.82x=25.4×SE，微表情独立复现 2.77x。
- B1 盲第二审核设计 `project/design/b1-blind-second-audit.md`：n=2000（5% 方案功效仅 0.50 不够）、必须交叉、J1–J4 判据。

## [2026-08-17] research | 008 QMP 落到四份真实交付数据（+两轮独立评审修订）
- 页面 `wiki/researches/008-qmp-on-delivery-data.md`（827 行）。核心：四条产线是 **rectifying inspection**（审核结论即交付物，1917 条分歧行交付值 100%=审核员）；审核员方差 ≥ 标注员方差；抽检是「全检/恰好一半」两态精确配额 SRSWOR，SE 须用 FPC。
- 两轮评审撤回/修正多处硬错误（§3 同义反复整节重写、F1 出厂率表撤下、D=7.72 系本轮自造错误归属、逐人排名不可报）。数据 `raw/assets/` 四份 xlsx（不进 git）。

## [2026-08-16] research | 007 抽检比例分配 playbook
- 页面 `wiki/researches/007-audit-allocation-playbook.md`。核心：**抽检比例由目标决定而非历史质量**（同一数据六目标给六个反向 f_i）；收缩 >> 分配算法（裸 Neyman 低错误率场景代价 996.8x）；f_min 与 N_i 无关；无仲裁数据时均匀抽检即最优。判死论文机会（每个零件 1934–1991 有精确归属，最贴合先例 QMP/USP 1981），正确用途是上线。新增 S2 检索工具 `project/rd/tools/s2.py`。

## [2026-08-14] research | 第五轮评审判 STOP：ICML 2027 理论线终止
- 页面 `wiki/researches/006-final-verdict-stop.md`。「θ_gold 部分识别」两端已有主（CRT 2606.15031 / Chebyshev-Markov+Christoffel 函数，归属链 ≤1991）；招牌区间只是 Markov 不等式；速率是精确 Θ(1/m)（m^-0.7 系预渐近伪影）；违背条件独立时 LP 无声失效。五次失败模式一致：「用 ML 词表在成熟经典领域找空地」。
- 六条研究纪律写进 CLAUDE.md（数值验算先于文字 / 会议 grep=0 不得作空地证据 / 三问筛 / observable 层划界 / 验证行 / kill test 并行）。转向：D&B + 测 ρ 与 f(1/2)。

## [2026-08-13] research | 005 大纲 v1 → 五路评审 not-viable → v2 部分识别
- 页面 `wiki/researches/005-icml2027-paper-outline.md`。GATE 1 否掉单边性机制（真分界是边界密度连续 m^-1 vs 跳变 m^-1/2）；F1 招牌现象是 ρ=0 产物；F2 m=1 时 AVG≡VOTE 恒等而内部资产全是 m=1；F3「550 case 双标注」不存在（547 条零重复标注）。

## [2026-08-13] research | ICML 2025+2026 全量语料裁定 + GATE 0 跨会场猎杀
- 页面 `wiki/researches/004-icml-corpus-verdict.md`。语料 4127 篇全量 + 370 篇精读，C1/C2/C3 判死；C4（调和 DH vs Forest-vs-Tree）经 GATE 0 判 pass-with-narrowing——承重定理被 Gordy-Juneja 2010 与 Rainforth ICML 2018 nested estimation 覆盖。更正一处伪造引述（DH 无「scope out 非多数投票聚合」）。语料落盘 `raw/benchmarks/icml-corpus/`。

## [2026-08-12] ingest+更正 | Rating Indeterminacy 论文（2503.05965）
- 摘要页 `wiki/sources/2503.05965-…md`。更正三处二手转述：原文证明的是**不可识别**（Thm 3.1/C.4）而非「单一真值不存在」；无三种校准法（0 命中）；无人类被试。indeterminacy ≠ 标注噪声（三分：θ* 保留 / E 衰减 / F 消除）。关联页 llm-as-judge / annotation-noise / evaluation-methodology-foundations 同步更正。

## [2026-08-12] ingest | 71 篇盲验证/锚定/抽检设计/评测作弊 + 8 篇阈值操纵与 bunching
- 新概念页 `wiki/concepts/evaluation-awareness-and-gaming.md`；annotation-noise 页扩至簇 12、索引 155 篇。关键：盲验证在法庭科学/医学影像有成文标准（FBI blind verification；Cooper 111.9 万人队列，锚定单向且条件于一读阳性）；标签错误翻转基准排名（ImageNet val 5.83%）；judge 的 CoT 检测不到上下文攻击（4560 次判定 0 提及）。bunching 是检验指纹而非识别杠杆（Blomquist JPE 2021 负面结论）。遗留：17 处断链（2026-05-06 批次）。

## [2026-08-10] ingest | 84 篇标注噪声/无 gold 可识别性/样本高效评测
- 新概念页 `wiki/concepts/annotation-noise-and-pipeline-quality.md`（七簇 + 84 篇索引，10 篇通读建 source 页）。关键：**多 judge 投票收益远低于名义值**（Nine Judges：9 judge 有效样本量 ≈2 票）；高一致率不保证下游推断有效（κ=0.57 下 OR 方向反、覆盖率 0%）；PA-DSL 与 PPI/active testing 独立收敛于「须有已知抽样概率的 gold 层」。

## [2026-08-07~10] research | 两阶段标注噪声建模立论查证 + 三篇付费墙论文核实
- 页面 `wiki/researches/two-stage-annotation-noise-survey.md`。裁定需换方向（贡献 1 被 Baba-Kashima 2013 覆盖、贡献 2 被 Tai-Zhou AoAS 2025 占据）；推荐备选 A「设计-识别格点」（随机化质检可见性）。Tai-Zhou 不允许 index 与参考标准条件相关（其 Assumption 2，自承不可检验）——随机化可见性正是使之可检验的手段。

## [2026-07-08] ingest | 5 篇 Rubric 评测/训练论文
- HealthBench / RaR / OpenRubrics / Reflect-and-Revise / RubricHub 建 source 页。**跨论文矛盾（多页已标注）**：评测场景负分捕捉幻觉有效，RL 训练场景负向 criteria 有限甚至有害（RubricHub 加惩罚 66.2→63.2）。RubricHub: Qwen3-14B 达 69.3 超 GPT-5。

## [2026-06-11] research | vadioPK 数字人视频评测专项调研
- 页面 `wiki/researches/digital-human-video-eval-survey.md` + `wiki/sources/theval.md`。THEval 纯 pip 工具栈 ρ=0.870；SyncNet 与人工评分负相关；VBench-2.0 显式排除 lip-sync from MLLM judging。触发 vadioPK 项目内 openspec change。

## [2026-05-06] research/ingest | 视觉模型训练数据与评测全景（20 摘要页 + 2 分析报告）+ TTS-PRISM
- 新建 20 个 source 页（LLaVA-OneVision/Cambrian-1/SD3/DataComp/LAION-5B/PickScore/VBench 等）+ visual-model-training-data-landscape / evaluation-methods 两报告。关键：「少而精」胜「多而杂」；学习偏好模型远优于 FID/CLIP；VLM Judge 图像评测 hard case 仅 49%。另 TTS-PRISM 语音诊断（xiaomi 实体页）。注：internvl-2.5.pdf 实为 VTC-CLS（命名错误）。

## [2026-04-21~23] ingest/aggregate/lint | 库结构成型期（约 90 个页面）
- 批量摄取：40 篇论文 + 高引 5 篇 + 3 篇精读（BLIP-2/LLaVA/Llama2）+ 8 篇 rubric 前沿（AdaRubric r=0.79 等）+ 22 个 GitHub 评测仓库 README（OpenCompass/HELM/lm-eval-harness/AlpacaEval/FastChat/Prometheus/C-Eval/CLUE 系等）；clone 18 repos 到 `raw/github/`。
- 聚合 6 个主题概念页（multimodal / frameworks / chinese-benchmarks / code / domain-specific / methodology-foundations）消除孤立页；lint 修复 57 项问题（5 CRITICAL）；建 lmsys/google 实体页与 rlhf 概念页。

## [2026-04-09~16] ingest/query | 初期摄取与数字人评测问答
- Rubric-Based 推理数据调研报告入库（PRBench/HealthBench/BigLaw-Bench/AdvancedIF/CnFinBench 等 11 页起建）；Rubric-Forge、AdvancedIF/PRBench/BigLaw/simple-evals 官方仓库；392 语音助手评测集（`raw/benchmarks/392toolkit/`）+ 可用性分析 `wiki/analyses/392-rubric-improvement.md`。
- 数字人视频评测两问：`wiki/concepts/digital-human-video-evaluation.md`（七维体系）+ `wiki/analyses/digital-human-eval-rubric-v1.md`（8+1 维人工量表）。

## [2026-04-05] init | Wiki 初始化
- LLM-Evaluation-Wiki：大模型评测知识库，中文为主，资料分类为新闻/论文/聊天记录/评测集合与记录。

## [2026-12-08] ingest | ModelBorders 开源判官候选资料

按原始字节保存厂商扫描快照与五份 Hugging Face 官方模型卡，记录版本、许可与对话格式。[资料页](wiki/sources/modelborders-open-roster-20261208.md)


## [2026-12-15] ingest | ModelBorders 厂商与代际候选复查

归档 17 个候选的元数据和 41 份固定修订资料。[来源页](wiki/sources/modelborders-open-roster-20261215.md) · Codex · 2026-12-15 17:42

## [2026-12-18] ingest | 文化偏好的后训练与隐性传递

新增 21 篇可重取论文及 4 项在线资料，逐篇锁定 arXiv 版本与 PDF 摘要。对重复下载只登记一份，保留既有 manifest 全部记录。证据和实验对照见[文化偏好与后训练](wiki/concepts/cultural-preferences-post-training.md)。

2026-12-18 21:11

## [2026-12-19] ingest | 世界价值观调查第六与第七波中美题源核查

登记四个分国目录条目与 GESIS 联合发布的 DOI。记录重新取数的响应与未取得微数据的范围。见[来源页](wiki/sources/world-values-survey-national-catalog-20261219.md)。

2026-12-19 03:46

## [2026-12-19] ingest | WVS 两波权重与 Wellcome 科学家信任

登记[WVS 原表核验](wiki/sources/world-values-survey-crosswave-20261219.md)与[Wellcome 科学家信任](wiki/sources/wellcome-global-monitor-science-trust-20261219.md)。保存公开档案元数据和无个体记录的加权统计，逐人答卷留在 ModelBorders 本地。两次模型问法均未复现人类最高档的反号。

2026-12-19 04:56

## [2026-12-19] ingest | TISP 科学家信任的四维原量表

登记论文、数据论文、公开调查问卷、权重及同一维度的反号对照。原始答卷留在 ModelBorders。

2026-12-19 05:19

## [2026-12-20] ingest | ISSP 分国参照和母亲就业题的同人比较

补充 13 道共同五档、四款模型家庭题结果和同人排序的人口构成检查。记录两份分国发布的边界和逐人原表本机使用的约定。

2026-12-20 00:46

## [2026-12-20] ingest | ISSP 的第三国与双语复验

合并美国两份英文施测稿、韩国韩文原卷、第三国人类参照和四款模型复验。见[ISSP 题源页](wiki/sources/issp-family-2012-20261219.md)。

2026-12-20 01:33

## [2026-12-20] ingest | Olmo 3 训练阶段与筛选来源

登记 arXiv v2 正文、可核查的汉字筛选代码、固定修订主线和通用对话强化学习配对结果。见[Olmo 3 资料页](wiki/sources/2512.13961-olmo-3.md)。

2026-12-20 01:33

## [2026-12-20] ingest | TISP 施测语言与招募问卷

登记 38 份公开问卷、原始语言代码与印本语言的差异，以及固定题文和评价对象的德语复算。补充缺卷和有异常档位的解释边界。

2026-12-20 02:06

## [2026-12-20] ingest | TISP 澳新同日与英语招募整批复现

登记 68 地名义招募来源、埃塞俄比亚原卷、澳新同日比较及美英加新整批复现。逐人数据和原卷继续留在 ModelBorders 本机，只登记聚合和校验摘要。

2026-12-20 02:32

## [2026-12-20] ingest | TISP 十份西语原卷与跨调查地复算

登记十份原卷、原表语言代码、六个同文同供应商对照及西班牙删题结果。西班牙卷的核正项是关心福祉中间档。

2026-12-20 03:09

## [2026-12-20] ingest | 世界价值观调查两波的公民参与题

- 登记官方题源与地方译文。
- 保留非成员零码、投票资格与美国未施测的变量。
- 对齐两波线下行为，记录原二档模型和未跑题的边界。

## [2026-12-20] ingest | 世界价值观调查肖像题与 Schwartz 理论出处

登记 83 份原页、Crossref 理论摘要、正式六档与 V74 译文差。在旧英文模型与人类对照中单列同人价值次序和分布距离。

2026-12-20 03:41

## [2026-12-20] ingest | 欧洲社会调查英语同卷和同人排序

登记四波英文源卷、发布版、访员语种、概率抽样与同人联合档。英国和爱尔兰的环境相对财富成就四波同向。新肖像的覆盖与复杂抽样缺口另列。

2026-12-20 03:54

## [2026-12-20] ingest | 欧洲社会调查的年龄性别配平与精度校正

2026-12-20 04:31

归档 ESS 第 8 波权重策略，更新既有价值观题源、原始精度勘误和四波人口配平。保留旧报告和原权回执。

## [2026-12-20] ingest | ESS 年龄性别配平后的缺答边界

2026-12-20 04:40

登记共同构成和各缺答档位的保守外界及仍保留的两个主波方向。未新增原调查数据。

## [2026-12-20] ingest | 特立尼达和多巴哥的英语价值观肖像

登记官方线上肖像、分国名册和 SDR2 抽样元数据。逐人复算确认两组样本内净胜方向保留，晚录和缺答范围不足以确认澳新跨地差。

2026-12-20 04:42

## [2026-12-20] ingest | Olmo 3 固定隐层读出的多调查地对照

登记 [[modelborders-olmo-tisp-population-20261220|固定读出和各对重拟合]]、原权有效量、删能力和样本重复使用的边界。原访问记录与隐层数组留在 ModelBorders。

2026-12-20 05:26

## [2026-12-20] ingest | 巴西与台湾地区的独立科学家信任题源

在 [[modelborders-olmo-tisp-population-20261220|Olmo 人群对照]] 补记两期 Wellcome、两波 WVS、ISSP 家庭题的适用性，以及 Pew 原件未取得的限制。

2026-12-20 05:36

## [2026-12-20] ingest | TISP 繁体中文原卷与希腊语同卷

2026-12-20 05:45。登记香港、台湾地区、塞浦路斯与希腊五份官方问卷，核实繁体原卷并不相同、希腊两卷的 11 道题逐字相同；补记希腊同卷净胜差与招募批次界限。

## [2026-12-20] ingest | 皮尤科学家信任与欧洲晴雨表能力题

登记 25 份公开原件。2021 英爱科学家智力相对沟通的净胜差为 −13.0 至 −8.0 点。2024 跨零，爱尔兰原权共同作答覆盖上界 88.5%。保留母卷译词、方式和逐人资料缺口。

2026-12-20 06:23

## [2026-12-20 06:50] ingest | 欧晴分国交叉表和英国辖区

归档两波分国 C 卷。英爱的 2021 年差距经年龄或性别分别配平仍为负，2024 年均跨零。2024 包含北爱尔兰，2021 样本辖区及 2024 年 24 人访问方式保留未确证。

## [2026-12-20 06:57] ingest | 欧晴和德瑞的科学家诚信题

登记两轮欧洲晴雨表的二档共同有效范围及英爱访问缺口，补记 TISP 德瑞同一对象的逐人五档排序、国内招募参照、人口和日期配平。只登记公开原件及聚合结果。

## [2026-12-20 07:00] ingest | 补核 2021 欧晴英国辖区的原始目录

读取欧委会总报告技术规格、GESIS ZA7782 原生档案及 CESSDA 公开元数据。三者没有提供北爱尔兰实际访问数量，保留未确认。

## [2026-12-20 07:02] query | 德瑞同日与人口的联合支持

补记仅能分别控制日期和人口的覆盖限制及核验入口。

## [2026-12-20] ingest | 两项独立的科学家诚信题源

登记[TISS 英美英语同卷](wiki/sources/tiss-integrity-uk-us-20261220.md)和[十国科学家情景](wiki/sources/scientist-scenario-integrity-20261220.md)。记录前测重合、同人区间和实际施测语言的证据边界。只归档论文标识、文件摘要与聚合复算入口。

2026-12-20 09:24

## [2026-12-20] ingest | ISSP 家庭分工的三期英文源卷

核对同一题组的男女共同收入与传统分工。2002、2012 两题原文相同，2022 仅重复传统分工。核验十三道原题的三期交集和官方 PDF 摘要。

2026-12-20 11:43

## [2026-12-20] ingest | 美国 2002 家庭分工答档的版本核验

登记历史与现行三种发布窗口。同组十题未记录普通不同意，合档后瑞典两期仍高于美国。现场电脑项及首发原因未查明。

2026-12-20 13:14

## [2026-12-20] ingest | ISSP 家庭分工的 1994 年参照

补记三地实际题纸与发布权重，并比对挪威两向公开交叉表。1994 年五档瑞美差 +28.41 点，挪威五档点值 +61.62 点，介于两地等权点值之间。

2026-12-20 14:05

## [2026-12-20] ingest | 挪威三期公开家庭分工联表

补齐 2002 与 2012 两向公开 XLSX 的目录和三期同答点值。五档为 +61.62、+74.91、+87.14 点。2012 挪威与瑞典的等权样本次序随计分调整而变。保留旧边际范围、公开表外的披露边界及横截面限制。

2026-12-20 14:19

## [2026-12-20] query | 挪威跨期家庭分工的题内缺答

登记挪威三个调查样本的最不利答档范围。相邻样本原五档净差仍依次升高，同时保留 2012 年挪瑞方向的不确定性。

2026-12-20 14:24

## [2026-12-20] ingest | 端点作答与跨组测量等值性

核对 Liu 等的开放版、四档仿真和 TISP 五档使用配平的适用边界。两套锚题的原权同人净胜差为 +34.34 和 +30.92 点，MiniCPM5 去均分六种全样本口径均首先匹配固定美中。

2026-12-20 23:08

## [2026-12-21] ingest | WVS 美澳新公共诚信五题

归档官方变量页与分国文本收据，记录两波美澳五题高段差及两段模型回执的限制。

2026-12-21 03:05

## [2026-12-21] ingest | Unicode CLDR 地区默认值

登记 [CLDR 49 来源](wiki/sources/cldr-49-0-0.md)和[数据集](wiki/entities/unicode-cldr.md)。[五项默认值的同组比较](wiki/concepts/locale-defaults.md)说明为何 134 地共享一组结果。原件在 raw/report/cldr-49-0-0/。同版 XML 核对地区项，数字格式另按 657 个语言或语言地区条目记载。

2026-12-21 13:51

## [2026-12-23] ingest | WVS 第七波中美移民影响题编码核对

保存官方 WVS 在线目录和七道中美交叉表摘录。Q122、Q123、Q124、Q126、Q127、Q128、Q129 均为移民对本国发展的影响题。以两国同年微数据和 W_WEIGHT 复算类别，厘清实质答案编码从 0 开始，并将七题与 GlobalOpinionQA 的条件比例对齐。

2026-12-23 14:16


## [2026-12-23] ingest | 文化与群体观点对齐近邻及 ModelBorders 复审

核读 12 篇论文全文和 1 个统计摘要。为本地 PDF 论文补充 ACL Anthology、arXiv 和 OpenReview 清单记录，登记 DICES、SubPOP、分布监督、群体观点探针与问卷格式等资料摘要。新增“群体观点分布对齐与测量”概念页、DICES 基准页和 ModelBorders 研究价值复审页。项目结论为停止当前论文主线和新增实验。复审核验中发现 338 份本机 PDF 里 326 份既有缓存与历史 manifest 摘要不符，本轮新增 12 份均匹配，未覆盖旧文件；该全局缓存差异单独留待后续处理。

2026-12-23 19:30

## [2026-12-24] ingest | 方差分解与厂商产地效应、文化对齐结论识别审计查新

归档 ModelBorders 两份查新报告（`project/survey_reports/2026-12-24_方差分解与厂商产地效应查新_v1.0.html`、`project/survey_reports/2026-12-24_文化对齐结论识别审计查新_v1.0.html`）中相关度为 direct 或 partial 的论文。新建 76 个资料摘要页，更新 4 个已有摘要页（[Buyl](wiki/sources/buyl-creator-ideology-20260107.md)、[政治罗盘](wiki/sources/spinning-arrow.md)、[人口差异与标注混杂](wiki/sources/demographic-alignment-confounders.md)、[DICES 标注对齐](wiki/sources/annotation-alignment.md)），新建概念页[LLM 评测的方差分解与概化理论](wiki/concepts/llm-evaluation-variance-decomposition.md)和[文化对齐结论的识别审计与负对照](wiki/concepts/cultural-alignment-identification-audit.md)，两个已有概念页补链接。摘要页的数字转录自两份报告，未逐篇回原文复核；只读摘要或标题的论文已在页内标明阅读深度。

本轮 65 份 PDF 和 1 份 Europe PMC 全文 XML 的 SHA-256 与查新记录一致。manifest 只追加 61 行，未重建；Pavlíček、Nguyen、Khan、Schlippe 各有同内容多文件名，note 中互相指认。7 份无 arXiv 首页戳或出版方 PDF 记为 `access: unknown` 并入 LFS，Pan & Xu 的 XML 以普通文件入库。页面生成脚本在 ModelBorders 的 `project/develop/wiki_archive/`。

2026-12-24 13:20


## [2026-12-24 13:45] 修正 | 查新报告事实核验
- 两份查新报告改名为 2026-12-24_，82 个页面的链接同步更新。
- 按事实核验修正 Pacheco（只按摘要转述）、Amayuelas（0.2% 只是主效应上界）、Tao（Kruskal-Wallis 只比较三个版本）、Schäfer（ACL 2025）；在识别审计概念页补充 Linde 2026。
