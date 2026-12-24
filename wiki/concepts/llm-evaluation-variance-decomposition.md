---
title: "LLM 评测的方差分解与概化理论"
type: concept
created: 2026-12-24
updated: 2026-12-24
tags: [方差分解, 概化理论, 厂商产地, 版本, 等价检验]
sources: ["2025_Guey_Mapping_Geopolitical_Bias_11_LLMs_Bilingual.pdf", "2026_Pavlicek_LLMs_Prefer_Developer_Home_Country_US_China.pdf", "2026_Amayuelas_Clash_of_Languages_Political_Neutrality.pdf", "2026_Nguyen_Measurement_Validity_LLM_Cultural_Alignment.pdf", "2026_Kishore_Generalizability_Theory_Tutorial_LLM_Ratings.pdf", "2026_Hardy_Agent_Evaluation_Reliability_Variance_Decomposition.pdf", "2026_Bosnjakovic_Lab-Driven_Alignment_Signatures.pdf", "2026_Schwager_Unsampled_Truth_Prompt_Artifacts.pdf", "2024_Hu_Quantifying_Persona_Effect_LLM_Simulations.pdf"]
---

## 核心问题

一次 LLM 评测的分数同时受模型、题目、提示措辞、提示语言、人设、重复采样和判官设置影响。方差分解把总变异拆到这些因素上，回答“哪个因素的差异大到值得解释”。概化理论（G 理论）把同一套随机效应模型用于两件事：G 研究估计各因素的方差分量，D 研究推算要多少题、多少提示、多少次重复才能让某个主张足够可靠。

ModelBorders 关心的特例是厂商产地：中国厂商和美国厂商的模型在观点判断上的差异，是否大于同一厂商相邻两代之间的差异。这需要产地、厂商、版本三层嵌套，再与语言、措辞、重复、题目交叉。

## 方法谱系

| 做法 | 代表 | 能回答的问题 | 本轮看到的限度 |
|---|---|---|---|
| 回答层平方和分解 | [Guey 2025](../sources/2503.23688-guey-us-china-geopolitical-bias.md)、[Pavlíček 2026](../sources/pavlicek-2026-developer-home-country.md) | 各因素主效应占总平方和的份额 | 把回答当独立重复，份额不带区间；一厂一模型时产地与厂商混淆 |
| 全交叉随机效应（EMS 估计）加自助区间 | [Amayuelas 2026](../sources/2611.40375-amayuelas-clash-of-languages.md) | 模型、语言、议题及交互的方差分量和区间 | 没有产地、厂商、版本层；只能给出三者合计的上界 |
| G 研究与 D 研究（lme4 随机截距） | [Kishore 2026](../sources/2611.37347-kishore-generalizability-theory-llm-ratings.md) | 单一配置的概化系数，以及加题、加提示、加重复的收益 | 二语语用评分任务，没有产地 |
| 多面 Rasch 贝叶斯分解 | [Hardy 2026](../sources/2610.00651-hardy-agent-evaluation-reliability.md) | 模型、任务、脚手架的可靠性上限 | 智能体基准，没有厂商 |
| 噪声信号比 | [Nguyen 2026](../sources/2608.29266-nguyen-measurement-validity-cultural-alignment.md) | 种子与措辞噪声是否大过模型间文化差异 | 比的是 SD，不是跨模型的方差分量模型 |
| 提示组件完全交叉 | [Schwager 2026](../sources/2606.03357-schwager-unsampled-truth.md) | 任务指令、选项符号、人设、题目改写各自带来多少位移 | 人格量表，小型开放模型 |
| 可解释方差上限 | [Hu 2024](../sources/2402.10811-hu-persona-effect.md) | 人设变量最多能解释多少标注方差 | 不分解模型 |
| 机构间与机构内离散度之比 | [Bosnjakovic 2026](../sources/2602.17127-bosnjakovic-lab-driven-alignment-signatures.md) | 厂商项与厂内版本项的同尺度比较 | 没有中国厂商，因此没有产地层 |

HiBayES（arXiv 2505.05602）、Madaan 2024（种子方差）、Mizrahi 2024（多提示评测）、Alvarado Gonzalez 2025（重复次数）和 Zhu 2026（经典测量理论对 LLM 判官的误用）本轮只读摘要，作背景。

## 已有数字

| 研究 | 任务 | 产地或模型份额 | 其他因素 |
|---|---|---|---|
| Guey 2025 | 中美地缘命题，正反措辞 | 产地 9.11% | 题目 9.20%、语言 8.79%、措辞 0.13% |
| Pavlíček 2026 | 国籍对调的事件打分 | 产地 0.02%；英文产地差 +0.698，模型层置换 p=0.175，厂商层 p=0.238 | 提示条件 9.27%，条件×产地 1.49% |
| Amayuelas 2026 | 开放式政治文本的中立点 | 模型主效应 0.04%（95% CI 0 到 0.2%） | 格内 88.02%，语言×议题 6.42%，语言 1.01% |
| Kishore 2026 | 二语语用评分 | 回答×模型 9.5% | 回答 67.5%，遍次 6.7%，单配置 G=.74 |
| Nguyen 2026 | 10 道 IVS 题 | NSR>1 占 49/117 对，中位数 0.87 | NSR 阈值 1 |

三篇产地研究方向不一。方向 A 查新报告认为最可能的解释是任务域不同：地缘、审查类任务上产地效应明确（另见 [Pan & Xu 2026](../sources/pan-2026-political-censorship-china-llms.md)、[Liu、Yu、Wu & Shi 2026](../sources/2609.07507-liu-what-a-model-refuses.md)），通用价值观问卷上很小（[Haslett 2025](../sources/2512.13723-haslett-made-in-china-thinking-in-america.md)、[Sukiennik 2025](../sources/2504.08863-sukiennik-cultural-value-alignment.md)、[Vimalendiran 2026](../sources/vimalendiran-2026-open-weight-inglehart-welzel.md)）。

## 版本项的证据

单厂版本漂移已有很多描述：[Chen 2023](../sources/2307.09009-chen-chatgpt-behavior-over-time.md) 中 GPT-3.5 三个月内 27% 的意见改变，同快照重跑只有 2.8% 到 7.0%；[Tao 2024](../sources/2311.14096-tao-cultural-bias-alignment.md) 的五个 OpenAI 版本；[Schlippe 2026](../sources/2612.17771-schlippe-cultural-alignment-temporal-version.md) 的版本×语言交互；[Ryan 2024](../sources/2402.15018-ryan-unintended-impacts-alignment.md) 对齐后偏向美国 2 到 5pp。跨厂对照只有 Bosnjakovic 2026 和 [Finke 2026](../sources/2609.00373-finke-corporate-loyalty.md)。检索中没有人把产地差和同厂换代差放进同一量纲。

## 设计要求

方向 A 查新报告列出的区分点：

1. 产地（固定）、厂商（随机，嵌套于产地）、版本（随机，嵌套于厂商），与语言、措辞、重复、题目交叉，并给产地项单独区间。每个产地至少 3 到 4 家厂商、每家至少 2 代。产地的有效样本量是厂商数，不是模型数。
2. 在同一题库、同一条件下估计产地差和同厂相邻代差，报告两者之比及区间。
3. 对产地项做预注册等价界检验（TOST 或 ROPE），界值来源事先写明，例如同厂换代差的中位数，或人类国家间 SD 的一定比例（[Khan 2025](../sources/2503.08688-khan-randomness-not-representation.md) 用 0.114）。“不显著”不等于“为零”。
4. 在同一面板上加一个预期有产地效应的正对照任务（地缘或涉华敏感题），以回应“测量本来测不出产地”的质疑。
5. 国别人设与安慰剂作为一个因素，作为 [Mukherjee 2024](../sources/2406.11661-mukherjee-cultural-conditioning-placebo.md) 在判定任务上的复现报告。
6. 先处理反应风格和选项顺序：[Dominguez-Olmedo 2024](../sources/2306.07951-dominguez-olmedo-questioning-survey-responses.md) 显示选项偏差可以压过模型身份；红队引用的 Meyer 等 2026 称 56 个模型的跨模型方差中 81% 到 90% 来自方向性反应偏差（本轮未读原文）。在不稳定的测量上，产地项接近零也可能只是被噪声淹没。
7. 正面回应 Amayuelas 表 9，说明开放式政治文本上的近零为什么不能外推到判定任务。

## 尚未读到的风险

可能推翻“没有人做过产地对版本的嵌套分解”的有三处：[Zhang & Han 2026](../sources/zhang-han-2026-do-ai-models-have-values.md) 全文（IEEE 闭源）、[Divergence or Fusion 2026](../sources/divergence-or-fusion-cn-us-llm-values-2026.md) 正文（OpenReview 拦截）、未检索的中文文献。

## 项目报告

- ModelBorders `project/survey_reports/2026-12-23_方差分解与厂商产地效应查新_v1.0.html`（2026-12-24 12:29 版，SHA-256 `0b64ac65516f1394089731fd757abd18e8a4030e4c33db372ddb9c65574ff3e6`）：方向 A 查新，状态 partially_covered，附 D12 采集数据对上述区分点的覆盖盘点。
- ModelBorders `project/survey_reports/2026-12-23_文化对齐结论识别审计查新_v1.0.html`：方向 C 查新，其中“与方向 A 的交叉”一节列出 Nguyen 2026、Schlippe 2026 必须在方向 A 中正面引用。

## 相关页面

- [文化对齐结论的识别审计与负对照](cultural-alignment-identification-audit.md)
- [群体观点分布对齐与测量](population-opinion-alignment.md)
- [文化偏好与后训练](cultural-preferences-post-training.md)
- [评测方法论基础](evaluation-methodology-foundations.md)
- [Lim & Röttger 2026：中美议题的双语政治偏向](../sources/lim-2026-bias-in-east-west.md)
- [Bladon 2026：地缘偏向来自后训练](../sources/2605.23825-bladon-geopolitical-bias-post-training.md)
- [Buyl：模型所属地区、语言与政治评价](../sources/buyl-creator-ideology-20260107.md)
- [Zhong 2024：提示、语言与模型规模](../sources/2407.16891-zhong-cultural-value-differences.md)
- [Sha 2026：心理测量行为签名](../sources/2609.22934-sha-behavioural-signatures-psychometric.md)
- [Bulté 2025：提示语言与文化框架](../sources/2511.03980-bulte-cultural-values-prompt-language.md)
- [Rystrøm 2025：多语不等于多文化](../sources/2502.16534-rystrom-multilingual-not-multicultural.md)
