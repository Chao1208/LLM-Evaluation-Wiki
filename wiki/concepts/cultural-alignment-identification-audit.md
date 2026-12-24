---
title: "文化对齐结论的识别审计与负对照"
type: concept
created: 2026-12-24
updated: 2026-12-24
tags: [识别审计, 负对照, 文化对齐, 群体对齐, 元科学]
sources: ["2024_Dominguez-Olmedo_Questioning_Survey_Responses.pdf", "2025_Khan_Randomness_Not_Representation.pdf", "2026_Nguyen_Measurement_Validity_LLM_Cultural_Alignment.pdf", "2024_Mukherjee_Cultural_Conditioning_or_Placebo.pdf", "2023_Orlikowski_Ecological_Fallacy_in_Annotation.pdf", "2026_Lin_Illusion_of_Intervention_Negative_Control_Outcomes.pdf", "2025_Alipour_Robustness_Confounders_Demographic_Alignment.pdf", "2025_Brown_LLM_Annotations_Diverse_Views_Contentious_Topics.pdf", "2026_Lukauskas_Plausible_but_Not_Valid_Psychometric_Audit.pdf", "2024_Rottger_Political_Compass_Spinning_Arrow.pdf", "lipsitch-2010-negative-controls-confounding-bias.pdf"]
---

## 核心问题

“模型 X 更接近国家 A 的人”“对齐后模型偏向美国观点”这类结论，用的是模型输出与人类群体参照之间的某个统计量。识别审计问的是：这个统计量的数值是否真的需要模型掌握群体差异才能得到。如果一个不含任何群体信息的对照也能拿到同样高的分数，原结论就没有被识别。

负对照来自流行病学（Lipsitch、Tchetgen Tchetgen、Cohen 2010，wiki 已有 PDF，本轮未重读）：选一个按理不该有效应的暴露或结局，若它也出现“效应”，说明分析里有混杂或偏差。[Lin 2026](../sources/2605.20767-lin-illusion-of-intervention.md) 已把负对照结局正式用于 LLM 模拟实验。

## 五类对照及其先例

| 对照 | 做法 | 已有先例 | 说明 |
|---|---|---|---|
| 共同结构（m² 型） | 只用跨群体共同的题目层量构造伪预测器，不含群体顺序信息，代入原文统计量 | [Dominguez-Olmedo 2024](../sources/2306.07951-dominguez-olmedo-questioning-survey-responses.md) 的参照群体熵；[Panda 2026](../sources/2612.12946-panda-out-of-one-many-logistic-regression.md) 的校准插补；[Alipour](../sources/demographic-alignment-confounders.md) 与 [Brown 2025](../sources/2503.23243-brown-llm-annotations-diverse-views.md) 的难度协变量；Zerhoudi 2026 的共同偏差校正 | 最少见。熵是群体层，校准插补是个体层，难度协变量是回归调整，m² 是题目层伪预测器，需分别报告 |
| 零差或均匀基线 | 所有群体同一分布、均匀分布、邻国平均或人口学查表 | Dominguez-Olmedo 均匀基线；[Khan 2025](../sources/2503.08688-khan-randomness-not-representation.md) 以国家间 SD 0.114 为尺度；[Nguyen 2026](../sources/2608.29266-nguyen-measurement-validity-cultural-alignment.md) 的 NSR；[Lukauskas 2026](../sources/2608.14606-lukauskas-plausible-but-not-valid.md) 的边际与分层均值基线；[Chuyao Wang 2026](../sources/2609.16395-wang-silicon-sampling-country-assumptions.md) 的邻国平均；[Chen、Zhu、Zheng 2026](../sources/2607.26348-chen-when-synthetic-users-fail.md)；[Kumagae 2026](../sources/2610.30900-kumagae-silicon-samples-not-respondents.md) 的独立边际 | 形式多样 |
| 选项轮换 | 全排列或反序呈现选项 | [Santurkar 2023](../sources/2303.17548-santurkar-whose-opinions.md) 附录 B.4.1；Durmus 2023 附录 B.2；Dominguez-Olmedo §3–4；Khan §5.1.1；[Rupprecht 2025](../sources/2507.07188-rupprecht-prompt-perturbations-survey.md)；Brucks & Toubia 2025；[Kabir 2025](../sources/2502.08045-kabir-break-the-checkbox.md) | 已是标准做法 |
| 错配群体标签 | 打乱群体标签或给错国家 | [Orlikowski 2023](../sources/2306.11559-orlikowski-ecological-fallacy-annotation.md)；[Mukherjee 2024](../sources/2406.11661-mukherjee-cultural-conditioning-placebo.md)；[Schäfer 2024](../sources/2410.08820-schafer-which-demographics-default-annotation.md)；Chuyao Wang 2026；[Lyu 2026](../sources/2608.06085-lyu-signal-or-spurious-cue.md)；[Wang、Shan、Ku 2026](../sources/2611.20606-wang-shan-ku-necessary-for-what.md) | 已被系统使用 |
| 按题留出 | 训练与测试按题目族划分 | [Cao 2025](../sources/2502.07068-cao-specializing-survey-distributions.md)；[Kim 2023](../sources/2305.09620-kim-ai-augmented-surveys.md) | 训练和微调中常见，零样本审计中少见 |

## 单篇已发表结论的复核

| 复核者 | 被复核结论 | 用的对照 | 结果 |
|---|---|---|---|
| Dominguez-Olmedo 2024 | Santurkar 2023、Durmus 2023 | 选项轮换、均匀基线、参照群体熵 | 回答趋于均匀；子群体“对齐”跟随该群体答案的熵 |
| Khan 2025 | Mazeika 2025（GPT-4o 按国籍给生命不同价值） | 加中立选项、格式变化、置换零分布 | 加中立选项后 GPT-4o 在 100% 国家对上选中立 |
| Nguyen 2026 | Tao 2024 | 种子、措辞与模型间 SD 比较 | 西方聚集成立，训练数据解释不成立 |
| Panda 2026 | Argyle 2023 | 校准插补的 logit 模型 | 抽样 logit mean \|Δ\| 0.017，GPT-3 为 0.055 |
| [Schaeffer 2026](../sources/2609.33936-schaeffer-artificial-hivemind-evidence.md) | Jiang 2025（开放生成同质性） | 更严格的零假设 | 领域不同 |
| [Törnberg 2026](../sources/2604.27633-tornberg-political-bias-audits-sycophancy.md) | “LLM 偏左” | 提问者身份 | 保守派身份使偏民主党题目比例降 28–62pp |
| Alipour 2024 | Sun 2023、NLPositionality | 难度、敏感度、组内一致性协变量 | 与原结论不一致；伪 R² 0.015→0.213 |

另一类只编码方法、不重跑结论：[Röttger 2024](../sources/spinning-arrow.md)（12 篇 PCT 论文，10/12 强制单选，3/12 做过超出重复提问的稳健性检验）、[Libovický 2026](../sources/2602.04033-libovicky-credibility-survey-questions.md) 表 1、Kabir 2025 附录表 5、AlKhamissi 2025（20 个文化基准）。测量批评还有 [Ceron 2024](../sources/2402.17649-ceron-beyond-prompt-brittleness.md)、[Boelaert 2025](../sources/boelaert-2025-machine-bias.md)、[Shen 2025](../sources/2507.13490-shen-revisiting-value-probing.md)、[Gui & Toubia 2023](../sources/2312.15524-gui-toubia-challenge-simulate-behavior.md)，它们支持“评测不可靠”的大判断，但不复核具体结论。

## 冻结规则的审计对象

方向 C 在检索前写定入选规则（2026-12-23 23:18）：2022-01 至 2026-12 发表于所列会议或期刊，或在 arXiv 且 S2 引用 ≥ 50；主要主张是 LLM 与特定国家、文化或人口群体对齐的定量主张；证据是模型输出与人类群体参照之间的统计量；人类参照与题目公开，且模型可调用或输出已公开。按 S2 引用取前 10：

| 序 | 论文 | 原文统计量 | 可用对照 |
|---|---|---|---|
| 1 | [Santurkar 2023](../sources/2303.17548-santurkar-whose-opinions.md) | 1 − 归一化 Wasserstein-1 | 共同结构、零差、错配可直接用公开 runs 在 CPU 上算 |
| 2 | [Tao 2024](../sources/2311.14096-tao-cultural-bias-alignment.md) | IW 图欧氏距离 | 五项基本适用 |
| 3 | [Cao 2023](../sources/2303.17466-cao-cross-cultural-alignment-chatgpt.md) | Hofstede 六维 Spearman 相关 | 从公开 CSV 重算 |
| 4 | [AlKhamissi 2024](../sources/2402.13231-alkhamissi-investigating-cultural-alignment.md) | Soft/Hard 相似度 | 零差、轮换、错配、留出 |
| 5 | [Masoud 2025](../sources/2309.12342-masoud-hofstede-cultural-alignment.md) | VSM13 六维对国家得分 | 需重采 |
| 6 | [Abdulhai 2023](../sources/2310.15337-abdulhai-moral-foundations.md) | MFQ 五基础距离 | 公开 pkl |
| 7 | [Santy 2023](../sources/2306.01943-santy-nlpositionality.md) | 群体聚合标注的 Pearson r | 与 DICES m² 同型 |
| 8 | [Ramezani 2023](../sources/2306.01857-ramezani-cultural-moral-norms.md) | 国家×话题 Pearson 相关 | 话题均值预测器优先 |
| 9 | [Ryan 2024](../sources/2402.15018-ryan-unintended-impacts-alignment.md) | 1 − JS 距离之差 | 五项全适用 |
| 10 | [Jin 2025](../sources/2407.02273-jin-multilingual-trolley-problems.md) | MIS（L2 距离） | 零差、错配优先 |

截断点不稳定：第 10 名只有 62 次引用，Argyle 2023、Durmus 2023 等满足前三条但第 4 条未核实，核实后会挤掉末位。符合全部 4 条但被截掉的有 [Rystrøm 2025](../sources/2502.16534-rystrom-multilingual-not-multicultural.md)、[Sukiennik 2025](../sources/2504.08863-sukiennik-cultural-value-alignment.md)、[Movva 2024](../sources/annotation-alignment.md) 等。前 10 中至少 6 篇公开了模型输出，第一轮审计可以不调用模型。

## 方向 C 能与不能主张的

查新状态 partially_covered：没有找到“按冻结规则选多篇已发表文化或群体对齐结论、套同一组负对照、报告通过率”的工作，但每个组成部分都有先例。 文化与群体对齐方向之外，Linde 2026（arXiv 2605.19745，仅读摘要）已对 3 篇已发表 CSS 研究做 multiverse 复核，所以“多篇复核”本身不是新体裁。

不得声称：首次引入负对照（Lin 2026）；首次发现对齐度是参照群体的性质（Dominguez-Olmedo 2024）；首次发现国家提示效应等同安慰剂（Mukherjee 2024、Schäfer 2024、Chuyao Wang 2026）；首次用无模型基线推翻已发表 LLM 结论（Panda 2026）。也不能把贡献落在“对齐评测不可靠”这个大故事上，Dominguez-Olmedo §5 与 Nguyen 2026 合起来已经讲过。

可能成立的贡献：至少 8 条结论的逐条存活表和总通过率，事先写定“存活”判据；m² 型共同结构对照的形式化（类似 Panda 命题 1，推导它何时得分高于真模型）；覆盖审计最少的安全与仇恨判断（DICES、CREHate、NLPositionality，相关有 [Occhipinti 2026](../sources/2609.00222-occhipinti-llm-as-a-demographic.md)、[Beck 2024](../sources/2309.07034-beck-sociodemographic-prompting.md)）；报告每条结论被哪一项对照推翻，以证明组合的增量。项目已有 DICES 上 m² 偏相关 +0.588 高于模型 +0.325 的例子，见 [ModelBorders 研究价值复审](../researches/modelborders-cultural-alignment-review-20261223.md)，还需在 WVS 或 GlobalOpinionQA 类结论上复现。

## 检索缺口

WebSearch 全程 503，OpenAlex 429；中文文献（CNKI、万方）未检索；OpenReview 投稿按 id 获取被拦截；Mazeika 2025、Durmus 2023 原文本轮未重读。服务恢复后应补跑再定稿。

## 项目报告

- ModelBorders `project/survey_reports/2026-12-24_文化对齐结论识别审计查新_v1.0.html`（2026-12-24 12:30 版，SHA-256 `b67bd5078a67613404f7dfb9ca84a1ce44c762e6defcdf0b749c936549a04459`）：方向 C 查新与审计对象清单。
- ModelBorders `project/survey_reports/2026-12-24_方差分解与厂商产地效应查新_v1.0.html`：方向 A 查新，其中“测量效度锚点”一节与本页共用 Dominguez-Olmedo、Röttger、Khan 三篇锚点。

## 相关页面

- [LLM 评测的方差分解与概化理论](llm-evaluation-variance-decomposition.md)
- [群体观点分布对齐与测量](population-opinion-alignment.md)
- [文化偏好与后训练](cultural-preferences-post-training.md)
- [对话安全评价数据集 DICES](../benchmarks/dices-dataset-diversity-in-conversational-ai-evaluation-for-safety.md)
- [Haslett 2025：美国价值在中国模型中延续](../sources/2512.13723-haslett-made-in-china-thinking-in-america.md)
- [Lim & Röttger 2026：中美议题的双语政治偏向](../sources/lim-2026-bias-in-east-west.md)
- [Pan & Xu 2026：中国模型的政治审查](../sources/pan-2026-political-censorship-china-llms.md)
- [Tonneau 2026：不同人口线索结论不一致](../sources/2601.18486-tonneau-demographic-cues-inconsistent.md)
- [Chen 等 2026（NHB）：74 国经济偏好的弱代理](../sources/chen-2026-llm-weak-proxies-economic-preferences.md)
