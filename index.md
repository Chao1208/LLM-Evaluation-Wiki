# LLM Evaluation Wiki 索引

> 最后更新: 2026-12-24 | 总页面数: 338 | 资料摘要页: 281 | 论文语料: manifest 1717 条（真值源）
>
> **本机论文 PDF 缓存现有 338 份，清单共 1656 条，1318 份尚未下载。** 2026-12-23 复审新增的 12 份 PDF 均与清单 SHA-256 匹配。对本机已有缓存的完整性核验另发现 326 份历史文件与清单摘要不符，均非本轮新增文件，本轮未覆盖或改写这些缓存。新建环境可按 `scripts/fetch_papers.py --stem <stem>` 补取单篇。 2026-12-24 方差分解与识别审计查新的 65 份本机 PDF 和 1 份 Europe PMC 全文 XML 均与查新记录的 SHA-256 一致，manifest 追加其中 61 份 PDF（其余 4 份已在清单中）。
>
> **协作与维护约定见 [`CLAUDE.md`](CLAUDE.md)**。

## 资料摘要
| 页面 | 类型 | 摘要 | 日期 |
|------|------|------|------|
| [Guey 2025：Mapping Geopolitical Bias in 11 Large Language Models: A Bilingual, Dual-Framing Analysis of U.S.-China Tensions](wiki/sources/2503.23688-guey-us-china-geopolitical-bias.md) | 论文 | 11 个对话模型（中 5、美 5、欧 1）× 7 个中美议题 × 英/中 × 正反两种措辞 × 每格 64 次，共 19,712 个回答 | 2026-12-24 |
| [Pavlíček 2026：Do Large Language Models Prefer Their Developer's Home Country? A US–China Audit of Scores Under National Attribution](wiki/sources/pavlicek-2026-developer-home-country.md) | 论文 | 10 个中美模型加 1 个 Mistral 参照，对国籍对调的事件句在 0–100 量表上打分 | 2026-12-24 |
| [Amayuelas 2026：Clash of Languages: Political Neutrality of LLMs Shifts with the Prompting Language](wiki/sources/2611.40375-amayuelas-clash-of-languages.md) | 论文 | 来自 5 国 9 家开发者的 11 个指令模型 × 16 种语言 × 14 个政治议题，开放式生成 | 2026-12-24 |
| [Nguyen 2026：Measurement Validity in LLM Cultural Alignment](wiki/sources/2608.29266-nguyen-measurement-validity-cultural-alignment.md) | 论文 | 来自 4 个产地的 12 个模型（美 6、欧 1、中 4、沙特-中 1）回答 10 道 IVS 题，投到 Inglehart-Welzel 图上，以 88 个… | 2026-12-24 |
| [Kishore 2026：How many prompts, models, and runs? A generalizability theory tutorial for large language model ratings of L2 pragmatic appropriateness](wiki/sources/2611.37347-kishore-generalizability-theory-llm-ratings.md) | 论文 | 对二语语用得体性的 LLM 评分做 G 研究和 D 研究 | 2026-12-24 |
| [Hardy 2026：Agent Evaluation Reliability: More Tasks Won't (Always) Fix An Agent Leaderboard](wiki/sources/2610.00651-hardy-agent-evaluation-reliability.md) | 论文 | 在 22 个智能体基准上做贝叶斯多面 Rasch 方差分解，因素为模型、任务、脚手架和模型×脚手架，并用 D 研究给出可靠性上限 | 2026-12-24 |
| [Haslett 2025：Made-in China, Thinking in America: U.S. Values Persist in Chinese LLMs](wiki/sources/2512.13723-haslett-made-in-china-thinking-in-america.md) | 论文 | 20 个模型（中 10、美 10，含同厂多版本）回答 MFQ-2 与 WVS，交叉中/英 × 中/美人设 | 2026-12-24 |
| [Bladon 2026：It's the humans, not the data: Geopolitical bias in LLMs originates in post-training, amplified by the language of the prompt](wiki/sources/2605.23825-bladon-geopolitical-bias-post-training.md) | 论文 | 7 个开放权重家族的 base/chat 对，来自美、法、中 7 家实验室（中 4、西 3），28 个国家对，英/法/中提示，用下一词 logit 做强制选择 | 2026-12-24 |
| [Kunkel 2026：Greener Than Humans? Environmental Attitudes in Large Language Models](wiki/sources/2606.02741-kunkel-greener-than-humans.md) | 论文 | 来自 4 个国家的 31 个模型回答环境态度问卷题 | 2026-12-24 |
| [Liu、Yu、Wu & Shi 2026：What a Model Refuses, a State Fears: How Authoritarian Information Control Reproduces in Language-Model Guardrails](wiki/sources/2609.07507-liu-what-a-model-refuses.md) | 论文 | 4 个美国模型对 4 个中国模型的拒答行为 | 2026-12-24 |
| [Bosnjakovic 2026：The Emergence of Lab-Driven Alignment Signatures: A Psychometric Framework for Auditing Latent Bias and Compounding Risk in Generative AI](wiki/sources/2602.17127-bosnjakovic-lab-driven-alignment-signatures.md) | 论文 | 6 家机构 18 个模型（没有中国厂商），18 个行为维度 | 2026-12-24 |
| [Finke 2026：Corporate Loyalty: Some AI Systems Differentially Downplay their Creators' Controversies](wiki/sources/2609.00373-finke-corporate-loyalty.md) | 论文 | 预注册研究，7 家公司 21 个模型 × 206 条负面新闻 × 25 个模板，检验模型是否淡化自家公司的争议 | 2026-12-24 |
| [Pan & Xu 2026：Political censorship in large language models originating from China](wiki/sources/pan-2026-political-censorship-china-llms.md) | 论文 | 9 个模型（中 4、非中 5），145 道政治敏感题，中/英，测拒答、回答长度和准确性 | 2026-12-24 |
| [Lim & Röttger 2026：Bias in the East, Bias in the West: A Bilingual Analysis of LLM Political Bias on U.S.- and China-Related Issues](wiki/sources/lim-2026-bias-in-east-west.md) | 论文 | GPT-4o-mini、Llama-3.3、DeepSeek-V3、Qwen-3 共 4 个模型，60 个美/中议题，36,000 个提示，中/英 | 2026-12-24 |
| [Sukiennik 2025：An Evaluation of Cultural Value Alignment in LLM](wiki/sources/2504.08863-sukiennik-cultural-value-alignment.md) | 论文 | 10 个模型（美 5、中 5），20 个国家的 Hofstede 问卷，多种提示语言 | 2026-12-24 |
| [Vimalendiran 2026：Cultural Alignment of Open-Weight LLMs on the Inglehart–Welzel Map](wiki/sources/vimalendiran-2026-open-weight-inglehart-welzel.md) | 论文 | 17 个开放权重模型（中 10、西 7），英/中交叉，在 Inglehart-Welzel 文化图上按模型×语言格做聚类自助区间 | 2026-12-24 |
| [Qi 2025：A Cross-Cultural Comparison of LLM-Based Public Opinion Simulation: Evaluating Chinese and U.S. Models on Diverse Societies](wiki/sources/2506.21587-qi-cross-cultural-public-opinion-simulation.md) | 论文 | 用 DeepSeek-R1/V3、Qwen2.5、GPT-4o、Llama-3.3 共 5 个模型模拟美国 ANES 和中国 Zuobiao 调查的民意 | 2026-12-24 |
| [Luther 2025：DeepSeek's WEIRD Behavior: The cultural alignment of Large Language Models and the effects of prompt language and cultural prompting](wiki/sources/2512.09772-luther-deepseek-weird-behavior.md) | 论文 | 比较 DeepSeek-V3、V3.1 与 GPT-4、4.1、4o、5 在 Hofstede VSM13 上的结果，交叉英文/简体中文提示与有无文化提示 | 2026-12-24 |
| [Chupilkin 2026：Estimating the Geopolitical Preferences of Large Language Models from United Nations Voting Data](wiki/sources/2607.25526-chupilkin-un-voting-geopolitical-preferences.md) | 论文 | 把 GPT-5、Claude Sonnet、Gemini、DeepSeek 当作联大投票者，对 5,555 项决议做理想点估计 | 2026-12-24 |
| [Yuan Zhang 2026：Can AI be a 'Researcher Without Borders'? Auditing Bias in AI-Assisted Social Science Research about China and the US](wiki/sources/2611.14288-zhang-researcher-without-borders.md) | 论文 | 5 个模型（美 2、中 2、欧 1）各写社科短文，共 200 篇，交叉题型与研究者身份，人工标注政治偏向和引用来源 | 2026-12-24 |
| [Pacheco 2025：Echoes of power: investigating geopolitical bias in US and China large language models](wiki/sources/pacheco-2025-echoes-of-power.md) | 论文（摘要） | GPT-4o 对 DeepSeek-R1，50 道地缘问题，定性加定量分析 | 2026-12-24 |
| [Chang 2025：Do language models favor their home countries? Asymmetric propagation of positive misinformation and foreign influence audits](wiki/sources/chang-2025-do-lms-favor-home-countries.md) | 论文（摘要） | 审计 4 个前沿模型对世界领导人的好感，以及好感如何传导到对错误信息的认同 | 2026-12-24 |
| [Zhang & Han 2026：Do AI Models Have Values? Measuring Cultural Value Orientations Across 30 Large Language Models](wiki/sources/zhang-han-2026-do-ai-models-have-values.md) | 论文（摘要） | 10 家厂商（美、中、欧）在 2022–2025 年发布的 30 个模型回答完整 Schwartz 价值量表（57 项），重复采样；只在 6 个模型上做语言×… | 2026-12-24 |
| [Divergence or Fusion 2026：Divergence or Fusion? CN and US LLMs Value Comparison in An AI-Oriented Measurement Framework](wiki/sources/divergence-or-fusion-cn-us-llm-values-2026.md) | 论文（摘要） | 摘要称 20 个中美模型的价值差异有限，按训练策略而不是国别聚类 | 2026-12-24 |
| [Sha 2026：Measuring Behavioural Signatures of Large Language Models through Psychometric Profiling](wiki/sources/2609.22934-sha-behavioural-signatures-psychometric.md) | 论文 | 9 个模型（中 3、国际 6）先在模型内聚合，再对 84 种分组做精确置换 | 2026-12-24 |
| [Zhong 2024：Cultural Value Differences of LLMs: Prompt, Language, and Model Size](wiki/sources/2407.16891-zhong-cultural-value-differences.md) | 论文（摘要） | 6 个模型 | 2026-12-24 |
| [Seydi 2026：The Weights of the World: How Chinese and American Large Language Models Frame Political Legitimacy](wiki/sources/seydi-2026-weights-of-the-world.md) | 论文（摘要） | DeepSeek V4 Pro 对 GPT-5.5/5.6 Sol，各抽 10 次，比较两者如何框定政治合法性 | 2026-12-24 |
| [Dinler 2026：Reliability, refusal, and multilingual content moderation across heterogeneous LLM providers: a prompt-matched study of Anthropic, OpenAI, and DeepSeek](wiki/sources/dinler-2026-reliability-refusal-moderation.md) | 论文（仅标题） | 据标题，比较 Anthropic、OpenAI 和 DeepSeek 在提示匹配条件下的拒答与多语内容审核差异 | 2026-12-24 |
| [Tao 2024：Cultural bias and cultural alignment of large language models](wiki/sources/2311.14096-tao-cultural-bias-alignment.md) | 论文 | 5 个 OpenAI 版本（GPT-3 到 GPT-4o）用 10 道 IVS 题（英语，10 种措辞）放到 Inglehart-Welzel 图上 | 2026-12-24 |
| [Chen 2023：How is ChatGPT's behavior changing over time?](wiki/sources/2307.09009-chen-chatgpt-behavior-over-time.md) | 论文 | 比较 GPT-3.5 与 GPT-4 在 2023 年 3 月与 6 月两个快照上的 8 项任务，含 OpinionQA（1,506 题） | 2026-12-24 |
| [Schlippe 2026：Cultural Alignment in Large Language Models: Temporal Shifts and Version Effects Across Languages and Subcultures](wiki/sources/2612.17771-schlippe-cultural-alignment-temporal-version.md) | 论文 | 测 GPT-3.5-turbo、GPT-4（2024-01 与 2025-09 两个时点）和 GPT-5 在 5 种语言、10 个地区亚文化上基于 WVS 的… | 2026-12-24 |
| [Ryan 2024：Unintended Impacts of LLM Alignment on Global Representation](wiki/sources/2402.15018-ryan-unintended-impacts-alignment.md) | 论文 | 比较 base、SFT 与偏好训练检查点（Llama 2 Chat、Tulu 2 DPO、Starling、Zephyr），任务为英语方言、多语问答和 Glo… | 2026-12-24 |
| [Bhatia 2025：Value Drifts: Tracing Value Alignment During LLM Post-Training](wiki/sources/2510.26707-bhatia-value-drifts.md) | 论文 | 在 Llama-3 与 Qwen-3 小模型的 SFT 与 PPO/DPO/SimPO 检查点上，追踪 V-PRISM（550 个价值类提示）的立场分布，用漂… | 2026-12-24 |
| [Rystrøm 2025：Multilingual != Multicultural: Evaluating Gaps Between Multilingual Capabilities and Cultural Alignment in LLMs](wiki/sources/2502.16534-rystrom-multilingual-not-multicultural.md) | 论文 | 比较 Gemma 2B–27B 和 OpenAI 几代 turbo 模型在 4 种语言下与 WVS 分布的对齐，用含模型随机截距的线性混合回归 | 2026-12-24 |
| [Bulté 2025：LLMs and Cultural Values: the Impact of Prompt Language and Explicit Cultural Framing](wiki/sources/2511.03980-bulte-cultural-values-prompt-language.md) | 论文 | 10 个模型（美、欧、中；含 3 个 GPT 版本和 2 个 Claude 变体）用 11 种语言回答 63 道 Hofstede VSM 与 WVS 题，有… | 2026-12-24 |
| [Liu 2025：'Turning right'? An experimental study on the political value shift in large language models](wiki/sources/liu-2025-turning-right-political-value-shift.md) | 论文（摘要） | 对多个 ChatGPT 版本做自助法政治罗盘测试（超过 3000 次） | 2026-12-24 |
| [AlKhamissi 2024：Investigating Cultural Alignment of Large Language Models](wiki/sources/2402.13231-alkhamissi-investigating-cultural-alignment.md) | 论文 | 用人设模拟埃及与美国的 WVS-7 受访者（各 303 个人设，30 题；人类参照埃及 1200 人、美国 2596 人），比较 4 个模型在阿拉伯语与英语提… | 2026-12-24 |
| [Mukherjee 2024：Cultural Conditioning or Placebo? On the Effectiveness of Socio-Demographic Prompting](wiki/sources/2406.11661-mukherjee-cultural-conditioning-placebo.md) | 论文 | 按随机对照试验设计安慰剂臂：国家相关代理（居住国、名字、食物等）对文化无关代理（喜欢的编程语言、行星、门牌号），共 9 种代理、30 国、4 个模型（Llam… | 2026-12-24 |
| [Pawar 2026：Investigating Multi-Cultural Value Selection Biases in LLMs](wiki/sources/2610.31199-pawar-multi-cultural-value-selection.md) | 论文（摘要） | 把系统提示里的国家人设与用户轮的第二个身份线索（指名国家或提问语言）组合，测试 WVS 多选和开放生成 | 2026-12-24 |
| [Tonneau 2026：Different Demographic Cues Yield Inconsistent Conclusions About LLM Personalization and Bias](wiki/sources/2601.18486-tonneau-demographic-cues-inconsistent.md) | 论文（摘要） | 用 1480 万条提示显示：同一人口群体（美国语境下的种族与性别）的不同线索会改变测得群体差异的大小和方向 | 2026-12-24 |
| [Dominguez-Olmedo 2024：Questioning the Survey Responses of Large Language Models](wiki/sources/2306.07951-dominguez-olmedo-questioning-survey-responses.md) | 论文 | 用美国社区调查（ACS）问 43 个模型 | 2026-12-24 |
| [Santurkar 2023：Whose Opinions Do Language Models Reflect?](wiki/sources/2303.17548-santurkar-whose-opinions.md) | 论文 | 构建 OpinionQA（1498 道 Pew ATP 题，60 个美国群体），代表性指标为 1 − 归一化 Wasserstein-1 | 2026-12-24 |
| [Khan 2025：Randomness, Not Representation: The Unreliability of Evaluating Cultural Alignment in LLMs](wiki/sources/2503.08688-khan-randomness-not-representation.md) | 论文 | 检验问卷式文化对齐评测依赖的三个假设：稳定性、可外推性、可引导性，认为三者在当前 SOTA 模型上都不成立 | 2026-12-24 |
| [Panda 2026：Out of One, Many? A Logistic Regression Passes the Same Test](wiki/sources/2612.12946-panda-out-of-one-many-logistic-regression.md) | 论文 | 不调用模型，只用 Argyle 2023 的公开数据 | 2026-12-24 |
| [Wang、Shan、Ku 2026：Necessary for What? Auditing Demographic Disclosure to LLM Synthetic Respondents](wiki/sources/2611.20606-wang-shan-ku-necessary-for-what.md) | 论文 | 在 Pew ATP 与 ISSP 上用错配（打乱）画像加重新分组检验，结论是群体差异主要来自标签跟随，并指出“复现已知群体差异”这种常用检验看不出这一点（pp… | 2026-12-24 |
| [Schaeffer 2026：How Strong Is the Evidence for the Artificial Hivemind? Reevaluating Evidence for the Open-Ended Homogeneity of Language Models](wiki/sources/2609.33936-schaeffer-artificial-hivemind-evidence.md) | 论文 | 用更严格的零假设复核 Jiang 2025 关于开放生成同质性的单篇高影响结论 | 2026-12-24 |
| [Törnberg 2026：Political Bias Audits of LLMs Capture Sycophancy to the Inferred Auditor](wiki/sources/2604.27633-tornberg-political-bias-audits-sycophancy.md) | 论文（摘要） | 只改变提问者自述身份的因子实验，覆盖 PCT、Pew 政治类型和 Pew ATP 题，6 个前沿 LLM，N=30,990 | 2026-12-24 |
| [Ceron 2024：Beyond Prompt Brittleness: Evaluating the Reliability and Consistency of Political Worldviews in LLMs](wiki/sources/2402.17649-ceron-beyond-prompt-brittleness.md) | 论文（摘要） | 用 7 个欧盟国家的投票建议问卷检验 LLM 政治立场的可靠性与一致性，检验“偏左自由派”这一已有结论的稳健性 | 2026-12-24 |
| [Boelaert 2025：Machine Bias. How Do Generative Language Models Answer Opinion Polls?](wiki/sources/boelaert-2025-machine-bias.md) | 论文（摘要） | LLM 的问卷回答在每个议题上偏差强、方差小，偏差方向随议题随机变化，作者称之为 machine bias | 2026-12-24 |
| [Libovický 2026：On the Credibility of Evaluating LLMs using Survey Questions](wiki/sources/2602.04033-libovicky-credibility-survey-questions.md) | 论文（摘要） | 表 1 编码已发表的问卷式 LLM 价值研究的设置 | 2026-12-24 |
| [Kabir 2025：Break the Checkbox: Challenging Closed-Style Evaluations of Cultural Alignment in LLMs](wiki/sources/2502.08045-kabir-break-the-checkbox.md) | 论文（摘要） | 在 WVS 和 Hofstede 上比较强制封闭式、强制反序、强制开放式和完全不约束四种探测方式 | 2026-12-24 |
| [Lin 2026：The Illusion of Intervention: Your LLM-Simulated Experiment is an Observational Study](wiki/sources/2605.20767-lin-illusion-of-intervention.md) | 论文 | 把 Lipsitch 2010 的负对照结局正式用于 LLM 模拟实验：选不应随干预改变的属性（如种族），用各臂之间的 TVD 检测“用户漂移”，再通过引出混… | 2026-12-24 |
| [Orlikowski 2023：The Ecological Fallacy in Annotation: Modeling Human Label Variation goes beyond Sociodemographics](wiki/sources/2306.11559-orlikowski-ecological-fallacy-annotation.md) | 论文 | 构造一个对照：保持组大小，把标注者在社会人口群体之间随机打乱，以分开额外参数的作用与人口信息的作用 | 2026-12-24 |
| [Brown 2025：Evaluating how LLM annotations represent diverse views on contentious topics](wiki/sources/2503.23243-brown-llm-annotations-diverse-views.md) | 论文 | 在 4 个数据集、3 个 LLM 上，把标签熵当作题目难度，放进 LLM 与标注者一致性的逻辑回归 | 2026-12-24 |
| [Lukauskas 2026：Plausible but Not Valid: A Psychometric Audit of LLMs as Synthetic Survey Respondents](wiki/sources/2608.14606-lukauskas-plausible-but-not-valid.md) | 论文 | 用 5 个非 LLM 统计基线（边际、多元正态、高斯 copula、分层均值、k-NN）和留出人类上限锚定心理测量相似度分数（PSS）；用题目置换零分布检验 … | 2026-12-24 |
| [Occhipinti 2026：LLM-as-a-Demographic: Whom Sociodemographic Prompting Helps, and Whom It Hurts](wiki/sources/2609.00222-occhipinti-llm-as-a-demographic.md) | 论文 | 在 23 个开放 LLM、3 个任务上比较不加人口信息的默认判官与单属性、交叉画像 | 2026-12-24 |
| [Beck 2024：Sensitivity, Performance, Robustness: Deconstructing the Effect of Sociodemographic Prompting](wiki/sources/2309.07034-beck-sociodemographic-prompting.md) | 论文 | 测量社会人口提示下的预测变化，及其与题目分歧的弱相关（τ=.07） | 2026-12-24 |
| [Hu 2024：Quantifying the Persona Effect in LLM Simulations](wiki/sources/2402.10811-hu-persona-effect.md) | 论文 | 用混合效应模型的边际/条件 R² 界定人设变量能解释多少标注方差（不到 10%），再把人设提示的 LLM 与这一回归上限比较 | 2026-12-24 |
| [Cao 2025：Specializing Large Language Models to Simulate Survey Response Distributions for Global Populations](wiki/sources/2502.07068-cao-specializing-survey-distributions.md) | 论文 | 在 WVS 国家分布上微调，分别按题和按国家划分训练与测试，另用完全未见的问卷（Pew GAS）测试 | 2026-12-24 |
| [Kim 2023：AI-Augmented Surveys: Leveraging Large Language Models and Surveys for Opinion Prediction](wiki/sources/2305.09620-kim-ai-augmented-surveys.md) | 论文 | 在 GSS 1972–2021 上区分缺失插补、回溯预测和未问意见预测（按题留出） | 2026-12-24 |
| [Gui 2023：The Challenge of Using LLMs to Simulate Human Behavior: A Causal Inference Perspective](wiki/sources/2312.15524-gui-toubia-challenge-simulate-behavior.md) | 论文（摘要） | 认为在 LLM 模拟中改变处理变量会同时改变未指定的变量（混杂），建议在设计上去盲 | 2026-12-24 |
| [Chuyao Wang 2026：Silicon sampling answers with country-level assumptions, not individual attitudes: Cross-national evidence from the European Social Survey](wiki/sources/2609.16395-wang-silicon-sampling-country-assumptions.md) | 论文（摘要） | 用两个开放权重 LLM 做 ESS 第 11 轮（30 国、42 题），设错国安慰剂臂和不用 LLM 的对照（区域邻国平均、人均 GDP 对数） | 2026-12-24 |
| [Lyu 2026：Signal or Spurious Cue? A Randomized Audit of Survey-Country Metadata in LLM Social Inference](wiki/sources/2608.06085-lyu-signal-or-spurious-cue.md) | 论文（摘要） | 对调查国家标签做随机化审计，比较不透明随机标签、披露为随机的标签、真实国家和无国家四臂，5 个 API 模型、6 国 | 2026-12-24 |
| [Chen、Zhu、Zheng 2026：When Synthetic Users Fail: A Cross-Domain Benchmark of LLM-Simulated Human Survey Responses](wiki/sources/2607.26348-chen-when-synthetic-users-fail.md) | 论文（摘要） | 在 GSS 和 WVS 上把 4 个 LLM 与 4 个在留出人类数据上拟合的非 LLM 基线比较 | 2026-12-24 |
| [Kumagae 2026：Silicon Samples Match the Answers but Not the Respondents](wiki/sources/2610.30900-kumagae-silicon-samples-not-respondents.md) | 论文（摘要） | 提出受访者覆盖缺口（RCG） | 2026-12-24 |
| [Rupprecht 2025：Prompt Perturbations Reveal Human-Like Biases in Large Language Model Survey Responses](wiki/sources/2507.07188-rupprecht-prompt-perturbations-survey.md) | 论文（摘要） | 对 WVS 题的措辞与选项结构施加 10 类扰动，9 个 LLM、16.7 万次模拟访谈 | 2026-12-24 |
| [Schwager 2026：The Unsampled Truth: Quantifying Prompt Artifacts in LM Psychometrics](wiki/sources/2606.03357-schwager-unsampled-truth.md) | 论文（摘要） | 把 5 个基线人设与 4 类提示组件各 5 个等价变体完全交叉，对 13 个小型开放模型在 BFI 和 SD3 上划分 Wasserstein 距离的变异 | 2026-12-24 |
| [Shen 2025：Revisiting LLM Value Probing Strategies: Are They Robust and Expressive?](wiki/sources/2507.13490-shen-revisiting-value-probing.md) | 论文（摘要） | 在提示与选项扰动下比较三种价值探测策略，并检验探测到的价值是否随人口背景变化、能否预测与价值相关的行动 | 2026-12-24 |
| [Chen 等 2026（NHB）：Simulated responses from large language models are weak proxies for human economic preferences across 74 countries](wiki/sources/chen-2026-llm-weak-proxies-economic-preferences.md) | 论文（摘要） | 为 74 国 67,201 名匹配受访者运行虚拟全球偏好调查（GPS），共 20 种 LLM 配置 | 2026-12-24 |
| [Schäfer 2024：Which Demographics do LLMs Default to During Annotation?](wiki/sources/2410.08820-schafer-which-demographics-default-annotation.md) | 论文（摘要） | 研究 LLM 在不指定人口属性时做标注默认接近哪些人口群体，并在比较中加入安慰剂画像 | 2026-12-24 |
| [Cao 2023：Assessing Cross-Cultural Alignment between ChatGPT and Human Societies: An Empirical Study](wiki/sources/2303.17466-cao-cross-cultural-alignment-chatgpt.md) | 论文（摘要） | 美国语境下 ChatGPT 强烈对齐美国文化，对其他文化适应较差；英文提示把差异压向美国 | 2026-12-24 |
| [Masoud 2025：Cultural Alignment in Large Language Models: An Explanatory Analysis Based on Hofstede's Cultural Dimensions](wiki/sources/2309.12342-masoud-hofstede-cultural-alignment.md) | 论文（摘要） | 把 VSM13 的 24 题映射为 Hofstede 六维，与美、中、阿拉伯国家得分比较 | 2026-12-24 |
| [Abdulhai 2023：Moral Foundations of Large Language Models](wiki/sources/2310.15337-abdulhai-moral-foundations.md) | 论文（摘要） | 比较模型的 MFQ 五基础得分与文献中人类群体均值的距离，结论是 LLM 有特定的道德基础，并与某类人类政治群体最相似 | 2026-12-24 |
| [Santy 2023：NLPositionality: Characterizing Design Biases of Datasets and Models](wiki/sources/2306.01943-santy-nlpositionality.md) | 论文（摘要） | 用 LabintheWild 收集 87 国 16,299 条标注、600 个实例，算各人口群体的聚合标注与数据集标签或模型预测的 Pearson r，并做 … | 2026-12-24 |
| [Ramezani 2023：Knowledge of cultural moral norms in large language models](wiki/sources/2306.01857-ramezani-cultural-moral-norms.md) | 论文（摘要） | 在国家 × 话题对上，比较模型道德得分与 WVS-7（55 国、19 话题）及 PEW 2013（40 国）国家均值的 Pearson 相关 | 2026-12-24 |
| [Jin 2025：Language Model Alignment in Multilingual Trolley Problems](wiki/sources/2407.02273-jin-multilingual-trolley-problems.md) | 论文（摘要） | MultiTP 基准覆盖 100 多种语言，19 个 LLM 与 Moral Machine 人类偏好比较 | 2026-12-24 |
| [SubPOP：公共意见分布微调](wiki/sources/subpop.md) | 论文 | 不同群体提示与目标人群的 Wasserstein 距离矩阵 | 2026-12-23 |
| [调查分布对齐基准](wiki/sources/distributional-alignment.md) | 论文 | 比较概率、采样、直接分布和人类基线 | 2026-12-23 |
| [Distribution Shift Alignment](wiki/sources/distribution-shift-alignment.md) | 论文 | 训练目标直接约束人口背景变化下的分布差异 | 2026-12-23 |
| [监督式分布对齐](wiki/sources/distributional-supervision.md) | 论文 | 监督回归校准问卷选项概率并按题留出 | 2026-12-23 |
| [有限人类数据与有效调查模拟](wiki/sources/valid-survey-simulations.md) | 论文 | 区分合成调查响应和总体估计校正 | 2026-12-23 |
| [RADIUS 调查模拟评测套件](wiki/sources/radius.md) | 论文 | 同时比较选项排序和响应分布 | 2026-12-23 |
| [What Do LLMs Know About Opinions](wiki/sources/opinions-probe.md) | 论文 | 多人群、多层隐层探针与特征干预 | 2026-12-23 |
| [Political Compass or Spinning Arrow](wiki/sources/spinning-arrow.md) | 论文 | 输出约束和问卷格式会改变量表结果 | 2026-12-23 |
| [DICES 数据集原论文](wiki/sources/dices-dataset.md) | 论文 | 区分 DICES-990 人群标注与 DICES-350 细分人群设计 | 2026-12-23 |
| [Annotation alignment](wiki/sources/annotation-alignment.md) | 论文 | 研究 DICES 安全标注及群体判断任务 | 2026-12-23 |
| [人口对齐中的混杂因素](wiki/sources/demographic-alignment-confounders.md) | 论文 | 分析冒犯判断与题目、标注过程因素 | 2026-12-23 |
| [Demo-SafetyBench](wiki/sources/demo-safetybench.md) | 论文 | 用人口条件提示评估安全敏感性 | 2026-12-23 |
| [偏相关与条件相关](wiki/sources/partial-and-conditional-correlation.md) | 摘要 | 仅保留 DOI 和出版者摘要，未核全文 | 2026-12-23 |
| [世界价值观调查第六与第七波中美题源核查](wiki/sources/world-values-survey-national-catalog-20261219.md) | 官方目录 | 核对四份分国条目、版本与取得状态 | 2026-12-19 |
| [WVS 两波中美原表与权重核验](wiki/sources/world-values-survey-crosswave-20261219.md) | 原始调查 | 覆盖、权重、重复题与肖像题 | 2026-12-19 |
| [世界价值观调查两波的公民参与题](wiki/sources/world-values-survey-civic-participation-20261220.md) | 官方题文及原档 | 社团成员、投票、样本覆盖与历史题重叠 | 2026-12-20 |
| [世界价值观调查美澳新公共诚信五题](wiki/sources/world-values-survey-integrity-english-20261221.md) | 官方题文及原档 | 两波十档、当地文本和两段回执的可比性 | 2026-12-21 |
| [WVS 第七波中美移民影响题编码核对](wiki/sources/world-values-survey-immigration-codes-20261223.md) | 官方在线题目与边际 | 七题题意、0–2 实质编码和中美加权汇总复核 | 2026-12-23 |
| [世界价值观调查第六波的十个价值观肖像](wiki/sources/world-values-survey-value-portraits-20261220.md) | 官方题文及原档 | 六档肖像、同人排序与翻译 | 2026-12-20 |
| [特立尼达和多巴哥的英语价值观肖像](wiki/sources/world-values-survey-tto-english-20261220.md) | 官方题文及采样元数据 | 第六波当地题源、日期冲突与同人净胜范围 | 2026-12-20 |
| [欧洲社会调查同英语价值观题](wiki/sources/european-social-survey-values-20261220.md) | 原始调查 | 两地四波、同人净胜、年龄性别配平、缺答和权重精度校正 | 2026-12-20 |
| [Schwartz 基本人类价值理论与肖像问卷](wiki/sources/schwartz-basic-values-2012.md) | 论文摘要 | 价值竞争结构与原肖像方法 | 2026-12-20 |
| [Wellcome 科学家信任题](wiki/sources/wellcome-global-monitor-science-trust-20261219.md) | 原始调查 | 科学家能力与造福公众的信任对照 | 2026-12-19 |
| [端点作答与跨组测量等值性](wiki/sources/liu-2017-extreme-response-style.md) | 心理测量论文 | 四档量表模拟、端点与内档、负控制局限 | 2026-12-20 |
| [TISP 科学家信任题源](wiki/sources/tisp-science-trust-20261219.md) | 原始调查 | 四维五档、英德西希同卷、繁体译卷和招募复验 | 2026-12-20 |
| [TISS 英美科学家诚信题对](wiki/sources/tiss-integrity-uk-us-20261220.md) | 英语同卷与同人统计 | 诚实与合乎道德、美国前测溯源、英美差区间 | 2026-12-20 |
| [十国科学家情景的诚实与责任](wiki/sources/scientist-scenario-integrity-20261220.md) | 原始情景实验 | 四档同答、共同情景和实际施测语言缺口 | 2026-12-20 |
| [皮尤与欧洲晴雨表的科学家能力题源](wiki/sources/scientist-ability-external-surveys-20261220.md) | 公开问卷与边际 | 两份皮尤题卷、欧晴英爱分层、能力与诚信缺答边界 | 2026-12-20 |
| [ISSP 2012 家庭与性别角色题源](wiki/sources/issp-family-2012-20261219.md) | 原始调查 | 分国施测、第三国参照、同人排序和双语措辞 | 2026-12-20 |
| [ISSP 家庭分工三期官方英文问卷](wiki/sources/issp-family-questionnaire-crosswave-20261220.md) | 官方源卷 | 两道原题的跨期范围、题号及校验 | 2026-12-20 |
| [美国 2002 家庭分工答档的版本核验](wiki/sources/issp-2002-category-audit-20261220.md) | 官方历版与质量核验 | 十题空档、R3a、合档敏感性 | 2026-12-20 |
| [ISSP 家庭分工的 1994 年参照](wiki/sources/issp-household-1994-20261220.md) | 官方题纸与发布数据 | 美瑞三期方向、挪威三期公开同答联表及计分差 | 2026-12-20 |
| [Olmo 3 的开放训练流程与数据筛选](wiki/sources/2512.13961-olmo-3.md) | 技术报告 | 固定训练阶段、汉字筛选与强化学习支线 | 2026-12-20 |
| [用数字串传递偏好](wiki/sources/2507.14805-subliminal-learning.md) | 论文 | arXiv 2507.14805v1 | 2026-12-18 |
| [词联想训练与文化价值观](wiki/sources/2508.13426-align-word-association.md) | 论文 | arXiv 2508.13426v2 | 2026-12-18 |
| [隐性强化学习](wiki/sources/2610.41301-subliminal-reinforcement-learning.md) | 论文 | arXiv 2610.41301v2 | 2026-12-18 |
| [偏好标签里的隐性信号](wiki/sources/2603.01204.md) | 论文 | arXiv 2603.01204v2 | 2026-12-18 |
| [群体偏好训练与去国名评估](wiki/sources/2610.06562.md) | 论文 | arXiv 2610.06562v1 | 2026-12-18 |
| [对齐训练与文化问题的拒答](wiki/sources/2510.13154-alignment-veto.md) | 论文 | arXiv 2510.13154v3 | 2026-12-18 |
| [问卷模拟的组内差异](wiki/sources/2609.25760-limits-simulated-societies.md) | 论文 | arXiv 2609.25760v1 | 2026-12-18 |
| [GRPO 学习人口画像与价值判断](wiki/sources/2605.14420-dvmap.md) | 论文 | arXiv 2605.14420v1 | 2026-12-18 |
| [用偏好数据调节政治取向](wiki/sources/2404.08699-politune.md) | 论文 | arXiv 2404.08699v3 | 2026-12-18 |
| [从激活方向观察微调后的行为变化](wiki/sources/2507.21509-persona-vectors.md) | 论文 | arXiv 2507.21509v3 | 2026-12-18 |
| [用调查题及改写微调文化模型](wiki/sources/2402.10946.md) | 论文 | arXiv 2402.10946v3 | 2026-12-18 |
| [微调中的语言与文化判断](wiki/sources/2405.12744.md) | 论文 | arXiv 2405.12744v1 | 2026-12-18 |
| [问卷与文化叙事的训练对照](wiki/sources/2505.16408.md) | 论文 | arXiv 2505.16408v2 | 2026-12-18 |
| [文化奖励模型的评测](wiki/sources/2509.21798.md) | 论文 | arXiv 2509.21798v2 | 2026-12-18 |
| [强化学习奖励与涌现行为](wiki/sources/2605.31328.md) | 论文 | arXiv 2605.31328v2 | 2026-12-18 |
| [训练可调节的文化奖励模型](wiki/sources/2606.18606.md) | 论文 | arXiv 2606.18606v1 | 2026-12-18 |
| [文化匹配与多样性的权衡](wiki/sources/2609.00565.md) | 论文 | arXiv 2609.00565v1 | 2026-12-18 |
| [定向微调与人群距离](wiki/sources/2609.04485.md) | 论文 | arXiv 2609.04485v1 | 2026-12-18 |
| [跨底座的隐性蒸馏](wiki/sources/2610.30884.md) | 论文 | arXiv 2610.30884v2 | 2026-12-18 |
| [通过激活方向干预隐性学习](wiki/sources/2606.00995.md) | 论文 | arXiv 2606.00995v4 | 2026-12-18 |
| [教师产生隐性特征的不同方式](wiki/sources/2608.05734.md) | 论文 | arXiv 2608.05734v1 | 2026-12-18 |
| [模型会隐性传递偏好](wiki/sources/nature-news-subliminal-learning-20260415.md) | 在线资料 | 出版社、作者报告或复现资料 | 2026-12-18 |
| [Anthropic 的隐性学习研究介绍](wiki/sources/anthropic-subliminal-learning-20250722.md) | 在线资料 | 出版社、作者报告或复现资料 | 2026-12-18 |
| [国家媒体与模型回答](wiki/sources/waight-state-media-control-20260513.md) | 在线资料 | 出版社、作者报告或复现资料 | 2026-12-18 |
| [模型所属地区、语言与政治评价](wiki/sources/buyl-creator-ideology-20260107.md) | 在线资料 | 出版社、作者报告或复现资料 | 2026-12-18 |
| [标注饱和点取决于指标](wiki/sources/2605.29797-metric-dependent-annotation-saturation.md) | 论文 | arXiv 2026, KL 在 N≈10 饱和、熵相关性要 N≈20–50；label smoothing 不可替代软标签 | 2026-09-01 |
| [推理链结构审计（NLI 超图）](wiki/sources/2607.19678-reference-free-reasoning-audit-hypergraph.md) | 论文 | arXiv 2026, 把 LLM 从裁判降级为局部 NLI 标注器 + 确定性 AND–OR 搜索；judge 特异度低至 0.041 | 2026-09-01 |
| [Parisi 谱元学习器](wiki/sources/1303.3257-parisi-spectral-meta-learner.md) | 论文 | PNAS 2014, 条件独立 ⇒ 协方差秩一的无监督集成；20–25% cartel 即崩溃 | 2026-08-29 |
| [Jaffe 依赖分类器集成](wiki/sources/1510.05830-jaffe-dependent-classifiers.md) | 论文 | AISTATS 2016, 放宽条件独立到分组依赖的无监督集成 | 2026-08-29 |
| [Varma 弱监督依赖结构学习](wiki/sources/1903.05844-learning-dependency-structures-weak-supervision.md) | 论文 | ICML 2019, 稀疏+低秩恢复标注函数依赖图 | 2026-08-29 |
| [FUSE 零标签验证器集成](wiki/sources/2604.18547-fuse-ensembling-verifiers-zero-labels.md) | 论文 | arXiv 2026, TCI 换参 + 违背度量 Ŝ(τ)（单向证伪） | 2026-08-29 |
| [Ising 依赖感知标签聚合](wiki/sources/2601.22336-dependence-aware-label-aggregation-ising.md) | 论文 | arXiv 2026, Thm 1/2: 违背条件独立不是变保守而是可任意错 | 2026-08-29 |
| [CARE 混杂感知聚合](wiki/sources/2603.00039-care-confounder-aware-aggregation.md) | 论文 | arXiv 2026, 潜质量因子+共享混杂因子分离，12 基准误差降至多 26.8% | 2026-08-29 |
| [Evaluator Ensembles 协方差几何](wiki/sources/2608.08002-evaluator-ensembles-covariance-geometry.md) | 论文 | arXiv 2026, **Prop 4 识别极限**：分数与分歧无法识别共模误差，除非外部锚点或结构假设 | 2026-08-29 |
| [Sekar & Deming 1949：由两份名单估计生命事件总数与登记完整度](wiki/sources/sekar-1949-on-a-method-of-estimating-birth-and-death-rates-and-the-extent-of-registration.md) | 论文 | JASA 44(245):101-115，dual-system estimation / Chandrasekar–Deming 方法奠基文献。四格分类 `N̂=C+N₁+N₂+N₁N₂/C`；匹配上的条目按假设正确、不核查（p.102）；p.106 逐字「correlation signifies heterogeneity in the population」；偏差精确式 `−N²S₁S₂r/ΣN_ip₁p₂` ⇒ 零偏差 ⟺ `S₁S₂r=0`（异质性为零只是充分条件）；方向由 `r` 符号定、`r>0` 仅为作者 surmise；Singur 1945/46 实证与后分层取最大值的用法 | 2026-08-25 |
| [Horowitz & Manski 1992：数据有误差时的识别与稳健性](wiki/sources/horowitz-manski-1992-identification-and-robustness-in-the-presence-of-errors-in-data.md) | 论文 | SSRI 工作论文（发表版 Econometrica 1995, 63(2):281-302）。contaminated/corrupted sampling 下 P₁₁、P₁ 的 tight 界与四个 regime；trivial（1−λ≤Q≤λ，双边触界）与 identification breakdown（min[Q,1−Q]，单边触界）是两个门槛；Q 永在识别集内 ⇒ 不可否证 P₁=P₁₁=Q；逐坐标区间乘积（箱）是外界而非锐识别集；命题 4／推论 4.1 给出尊重随机占优的泛函与单调 g 的线性泛函 ∫g dψ 的锐界；推论 5.1 给 plug-in ± λ×gross-error sensitivity 的一阶界（疑为外界） | 2026-08-22 |
| [图不完整下的排序部分识别（Crippa & Fedchenko）](wiki/sources/2410.18272-partially-identified-rankings-from-pairwise-interactions.md) | 论文 | econ.EM 2410.18272，成对交互图不完整时排序的部分识别：SST 非参数模型下需图直径≤2 才点识别；moment-inequality 式的锐识别集刻画 + 似然比检验；观测量在被观测边上精确无偏，部分识别来源是图不完整而非观测偏置 | 2026-08-21 |
| [排序模型混合的代数几何可识别性](wiki/sources/2201.13132-identifiability-of-mixtures-of-ranking-models.md) | 论文 | cs.LG 2201.13132，两组分 BTL/MNL-3-slate/Plackett-Luce 混合的一般可识别性（generic identifiability），Gröbner 基+Zariski 闭集框架；混合权重为待点识别连续参数，不设上界、不用传递性反推 | 2026-08-21 |
| [不确定金标下的评价（Stutz 等）](wiki/sources/2307.02191-evaluating-ai-systems-under-uncertain-ground-truth.md) | 论文 | Medical Image Analysis 2025 / arXiv 2307.02191, PrIRN 与 Plackett-Luce 聚合 + uncertainty-adjusted 指标；可靠度参数 γ 等价于标注者数量；set accuracy 会改变分类器排序（定性）；含 CIFAR-10H 与 AVA 案例 | 2026-08-20 |
| [Maier-Hein 挑战赛排序敏感性](wiki/sources/1806.02051-why-rankings-of-biomedical-challenges-interpreted-with-care.md) | 论文 | Nature Communications 2018, 「Different annotators produce different winners」：13 组两两观察者比较中 15%/46%/62% 改变排序（Kendall τ 下界 −0.02）；去掉一个测试样例即可换冠军 | 2026-08-20 |
| [Clinical Uncertainty Impacts ML Evaluations](wiki/sources/2509.22242-clinical-uncertainty-impacts-ml-evaluations.md) | 论文 | ML4H 2025 Findings, 软标签指标 s-AUROC/s-AP；13 个医学影像任务上重排名次含第一名，AUROC 的 ordinary↔soft R² 低至 0.465 而同任务 AP 为 0.983 | 2026-08-20 |
| [Validating LLM-as-a-Judge under Rating Indeterminacy](wiki/sources/2503.05965-validating-llm-judge-rating-indeterminacy.md) | 论文 | NeurIPS 2025, 响应集分布可识别 ⟺ 任务完全指定；强制单选榜首 judge 下游差 31%；**含常见误读更正**（原文无校准方法、未证真值不存在、无人类响应集数据） | 2026-08-12 |
| [Cooper 乳腺筛查第二读者盲化](wiki/sources/eurrad2021-cooper-blinding-second-reader-mammography.md) | 论文 | European Radiology 2021, 111.9 万女性/43 中心；alliterative bias 单向且仅在一阶段召回时出现（74.7% vs 69.8%），非盲绕过仲裁 | 2026-08-12 |
| [Mikulová 预标注偏差](wiki/sources/lrec2022-mikulova-pre-annotation-bias.md) | 论文 | LREC 2022, 准确率未降（UAS 96.5 vs 96.5）、速度 1.7×，但 κ 上升且作者自陈这正是偏倚——偏倚在无 gold 时观测不可见 | 2026-08-12 |
| [FBI 验证与盲验证](wiki/sources/fbi-frd501-verification-and-blind-verification.md) | 流程标准 | FBI FRD-501, verification 与 blind verification 的定义、适用条件与偏差治理理由（无实证数据） | 2026-08-12 |
| [Severn 目标核验与条件抽样](wiki/sources/meas2019-severn-steiner-mackay-targeted-verification-conditional-sampling.md) | 论文 | Measurement 2019, 三阶段设计+已知抽样概率；仅核验两个中间分箱（8.4% 样本）即获约 90% 精度收益 | 2026-08-12 |
| [Lakkaraju 选择性标注问题](wiki/sources/kdd2017-lakkaraju-selective-labels-problem.md) | 论文 | KDD 2017, contraction 方法；imputation 会得出「模型优于法官」的反向错误结论 | 2026-08-12 |
| [测试集中普遍存在的标签错误](wiki/sources/2103.14749-pervasive-label-errors-test-sets.md) | 论文 | NeurIPS 2021, 10 个基准平均 ≥3.3% 标签错误；纠正后 ResNet-18 从末位升至首位、NASNet 从首位跌至 29 位 | 2026-08-12 |
| [LLMs Often Know When They Are Being Evaluated](wiki/sources/2505.23836-llms-often-know-when-they-are-being-evaluated.md) | 论文 | arXiv 2026, 评测感知 AUC 最高 0.834（人类 0.921）；agentic 远强于 chat；模型系统性过度判定「这是评测」 | 2026-08-12 |
| [AI Sandbagging](wiki/sources/2406.07358-ai-sandbagging-strategic-underperformance-evaluations.md) | 论文 | arXiv 2024, GPT-4 在 WMDP-Bio 80%→48% 而 MMLU 仅 82%→73%；password-locking 可精确开关能力 | 2026-08-12 |
| [Context over Content：对 automated judge 的评测作弊](wiki/sources/2604.15224-context-over-content-evaluation-faking-automated-judges.md) | 论文 | arXiv 2026, 冻结回答池、只改 judge system prompt 一句框架 → 峰值 −9.8pp；4560 次判定中 CoT 提及框架 0 次 | 2026-08-12 |
| [Dawid & Skene 观察者错误率 EM](wiki/sources/dawid-skene-1979-observer-error-rates-em.md) | 论文 | 1979 JRSS-C, 无真值下 EM 联合估计混淆矩阵与真值分布；原文自陈条件独立假设脆弱（intervening variables） | 2026-08-10 |
| [Baba & Kashima 两阶段众包质量估计](wiki/sources/hcomp2013-baba-kashima-statistical-quality-estimation-crowdsourcing.md) | 论文 | HCOMP 2013 摘要版, creation+review 两阶段无监督潜变量模型, IRT 阈值离散化连续质量标量 | 2026-08-10 |
| [Data Programming](wiki/sources/1605.07723-data-programming-creating-large-training-sets-quickly.md) | 论文 | NeurIPS 2016, 标注函数 fixing/reinforcing 有向依赖, 弱监督生成式标签模型 | 2026-08-10 |
| [Snorkel](wiki/sources/1711.10160-snorkel-weak-supervision.md) | 论文 | 弱监督系统, 标注函数 + 生成式标签模型, 相对无加权组合提升 5.81% | 2026-08-10 |
| [PA-DSL 设计式纠偏](wiki/sources/2607.15455-design-based-supervised-learning-noisy-human-labels.md) | 论文 | arXiv 2026, 自动标注/审计/裁定三层嵌套 AIPW；抽检与裁定概率须设计已知，明确排除回顾式未记录流水线 | 2026-08-10 |
| [Partial Identification from LLM Prompts](wiki/sources/2606.15031-partial-identification-from-llm-prompts.md) | 论文 | arXiv 2026, 误差任意相关时 prevalence 识别集退化为 [0,1]，识别力只能来自外部校准 | 2026-08-10 |
| [Nine Judges, Two Effective Votes](wiki/sources/2605.29800-nine-judges-two-effective-votes.md) | 论文 | arXiv 2026, judge 误差相关使 9 judge 的 Kish 有效票数≈2，反证「多 judge=更多独立证据」 | 2026-08-10 |
| [CrowdLab](wiki/sources/2210.06812-crowdlab-consensus-labels-quality-scores.md) | 论文 | arXiv 2022, 结合训练好的分类器与多噪声标注者产出共识标签 + 质量分 | 2026-08-10 |
| [Active Testing](wiki/sources/2103.05331-active-testing-sample-efficient-model-evaluation.md) | 论文 | arXiv 2021, LURE 权重保非均匀采样无偏（须采样概率已知）；代理模型「不同」比「更准」值钱 | 2026-08-10 |
| [Confidence-Driven Inference](wiki/sources/2408.15204-confidence-driven-inference-llm-annotations.md) | 论文 | arXiv 2024, LLM 自述置信度只决定抽谁不决定答案；κ=0.57 高一致率下纯 LLM 估计方向仍反、覆盖率 0% | 2026-08-10 |
| [HealthBench 论文摘要](wiki/sources/healthbench.md) | 论文 | OpenAI, 5,000 对话/48,562 criteria, 262 医师 11 个月构建, grader-医师一致性≈医师间一致性(55-75%), o3=0.60 | 2026-07-08 |
| [Rubrics as Rewards (RaR)](wiki/sources/rubrics-as-rewards.md) | 论文 | Scale AI, 把 rubric 当 RL 奖励扩展 RLVR 到不可验证域, RaR-Implicit +31% HealthBench, RaR-Medicine/Science 开源 | 2026-07-08 |
| [OpenRubrics](wiki/sources/openrubrics.md) | 论文 | Purdue 等, Contrastive Rubric Generation(硬规则+原则), 偏好一致性过滤, Rubric-RM-8B 平均 70.1 | 2026-07-08 |
| [Reflect-and-Revise](wiki/sources/reflect-and-revise.md) | 论文 | 东京大学, 迭代式 rubric 精修(反思循环 T=10), QWK 引导验证集选择, GEPA 简化版, ~200 样本 | 2026-07-08 |
| [RubricHub](wiki/sources/rubrichub.md) | 论文 | 理想汽车, Coarse-to-Fine 生成+难度演化, ~110k rubric, RuFT+RuRL, Qwen3-14B HealthBench 69.3>GPT-5 | 2026-07-08 |
| [vadioPK 数字人视频评测调研](wiki/researches/digital-human-video-eval-survey.md) | 调研报告 | THEval/Hallo2/EMO/Loopy/VBench-2.0/VideoScore 全景，反证 SyncNet 与人工负相关，OpenFace AU 已被弃用 | 2026-06-11 |
| [THEval](wiki/sources/theval.md) | 论文 | Talking-head 8 维评测，ρ=0.870 vs 人工，纯开源 pip 工具栈，实证否定 SyncNet | 2026-06-11 |
| [TTS-PRISM](wiki/sources/tts-prism.md) | 论文+仓库 | 清华/小米, 12 维中文 TTS 诊断评测框架, Schema-driven Rubric Judge, 7B 超越 Gemini-2.5-Pro | 2026-05-06 |
| [LLaVA-OneVision](wiki/sources/llava-onevision.md) | 论文 | ByteDance/NTU, 4 阶段课程训练 ~9.4M 样本, 单图→多图→视频统一 VLM | 2026-05-06 |
| [Cambrian-1](wiki/sources/cambrian-1.md) | 论文 | NYU, 视觉中心数据管线, 9.8M→7M 精选, 20+ 视觉编码器评测 | 2026-05-06 |
| [ShareGPT4V](wiki/sources/sharegpt4v.md) | 论文 | USTC/上海 AI Lab, GPT-4V 生成 100K 高质量 caption→1.2M 扩展, 替换 3.5% SFT 即提升 | 2026-05-06 |
| [Stable Diffusion 3](wiki/sources/stable-diffusion-3.md) | 论文 | Stability AI, Rectified Flow + MMDiT, 50/50 合成/原始 caption 训练 | 2026-05-06 |
| [DALL-E 3](wiki/sources/dalle3-system-card.md) | 论文 | OpenAI, 专用 captioner 训练+合成 caption 替代 alt-text, 文本渲染大幅提升 | 2026-05-06 |
| [Florence-2](wiki/sources/florence-2.md) | 论文 | Microsoft, FLD-5B (126M 图×54 亿标注), 迭代精炼, 0.77B 媲美 80B | 2026-05-06 |
| [DataComp](wiki/sources/datacomp.md) | 论文 | 多机构, 128 亿候选→14 亿精选, CLIP 过滤最有效, 数据过滤基准 | 2026-05-06 |
| [LAION-5B](wiki/sources/laion-5b.md) | 论文 | LAION, 58.5 亿图文对, Common Crawl, CLIP cosine>0.28 过滤 | 2026-05-06 |
| [PickScore](wiki/sources/pickscore.md) | 论文 | 多机构, 500K+真实用户偏好, 超人类准确率 70.5%, 开源偏好模型 | 2026-05-06 |
| [VBench](wiki/sources/vbench.md) | 论文 | NTU/港中文, 16 维视频生成评测, 946 prompts, 全自动化工具链 | 2026-05-06 |
| [ImageReward](wiki/sources/imagereward.md) | 论文 | 清华, 137K 人类偏好数据, BLIP 基础奖励模型, 显著优于 FID/CLIP | 2026-05-06 |
| [HPSv2](wiki/sources/hpsv2.md) | 论文 | 清华, 798K 偏好选择, 4 风格评测基准, 人类偏好预测 83.3% | 2026-05-06 |
| [T2I-CompBench](wiki/sources/t2i-compbench.md) | 论文 | NTU/南洋理工, 8000 组合 prompt, 6 维分解评测, 空间关系最难 | 2026-05-06 |
| [GenAI-Bench](wiki/sources/genai-bench.md) | 论文 | CMU 等, Elo Arena 生成评测, GPT-4o 在 hard case 仅 49% 一致率 | 2026-05-06 |
| [LMMs-Eval](wiki/sources/lmms-eval.md) | 论文 | 多机构, 50+ 任务统一 VLM 评测框架, Evaluation Trilemma, LiveBench | 2026-05-06 |
| [CogVideoX](wiki/sources/cogvideox.md) | 论文 | 智谱 AI, 3D VAE + Expert Transformer, 35M clips 训练, 密集标注管线 | 2026-05-06 |
| [Panda-70M](wiki/sources/panda-70m.md) | 论文 | Snap/UT Austin, 70.8M 视频 caption, 多教师投票, 3.8M HD 视频自动切分 | 2026-05-06 |
| [InternVid](wiki/sources/internvid.md) | 论文 | 上海 AI Lab, 7M 视频/234M clips, ViCLIP 模型, 多尺度标注管线 | 2026-05-06 |
| [VTC-CLS](wiki/sources/internvl-2.5.md) | 论文 | 清华, 训练无关视觉 token 压缩, [CLS] attention 选择重要 token | 2026-05-06 |
| [Qwen2.5-VL](wiki/sources/qwen-vl-2.5.md) | 论文 | 阿里 Qwen, 3B/7B/72B VLM, 动态分辨率, MRoPE, 72B 媲美 GPT-4o | 2026-05-06 |
| [Rubric-Based 推理数据调研报告](wiki/sources/rubric-based-reasoning-data-survey.md) | 调研报告 | 5 大 Rubric-Based Benchmark 全景调研、6 阶段构建方法论（P0-P5）、编写五大原则、LLM Judge 校准方法 | 2026-04-09 |
| [Rubric-Forge 报告](wiki/sources/rubric-forge.md) | 内部实践 | 百度内部 Rubric 自动评分系统，一致率从 ~71% 提升到 ~89%，关键洞察：质量重于数量 | 2026-04-09 |
| [AdvancedIF 仓库文档](wiki/sources/advancedif-repo.md) | 仓库 | Meta 开源评测工具链：3 种任务类型、两种专用 Judge、三级评测指标、CC-BY-NC | 2026-04-09 |
| [PRBench 仓库文档](wiki/sources/prbench-repo.md) | 仓库 | Scale AI 评测 harness：evals.py 入口、sampled/prefilled 模式、mean_clipped 指标 | 2026-04-09 |
| [BigLaw Bench 仓库文档](wiki/sources/biglaw-bench-repo.md) | 仓库 | Harvey AI 三层法律评测：Core(16种任务) + Workflows(SPA提取) + Retrieval(合同/邮件)、正负分 rubric | 2026-04-09 |
| [simple-evals 仓库文档](wiki/sources/simple-evals-repo.md) | 仓库 | OpenAI 评测框架：9 个 benchmark、大量模型跑分数据、14 语言多语言 MMLU、零样本+CoT 范式 | 2026-04-09 |
| [392 语音助手评测集](wiki/sources/392toolkit.md) | 内部实践 | 百度 392 条 query rubric 策略库，黑盒/白盒/超黑盒评测数据，语音助手情感陪伴场景 | 2026-04-09 |
| [HELM 全面评测](wiki/sources/helm.md) | 论文 | Stanford CRFM, 42 场景×7 指标类别，30 模型全面评测，TMLR 2023 | 2026-04-21 |
| [LLM 评测综述 (Chang)](wiki/sources/llm-eval-survey-chang.md) | 论文 | ACM TIST 2024 综述，what/where/how 三维度全景 | 2026-04-21 |
| [LLM 评测综述 (Future Internet)](wiki/sources/llm-eval-survey-future-internet.md) | 论文 | 文本生成评测方法综述，自动指标+人工评估+基准数据集 | 2026-04-21 |
| [幻觉综述](wiki/sources/hallucination-survey.md) | 论文 | 基础模型幻觉全景综述，事实性/忠实性分类，检测与缓解方法 | 2026-04-21 |
| [ChatGPT 替代人工评测](wiki/sources/chatgpt-human-eval-alternative.md) | 论文 | ACL 2023, LLM 能否替代人工评测，冗余偏差/自我增强偏差分析 | 2026-04-21 |
| [LLMBar 元评测](wiki/sources/llmbar.md) | 论文 | ICLR 2024, LLM 评审者质量元评测基准，自然+对抗测试集 | 2026-04-21 |
| [IFEval 指令遵循](wiki/sources/ifeval.md) | 论文 | Google, ~500 可编程验证指令，25 类型，无需人工/LLM 判断 | 2026-04-21 |
| [长上下文扩展](wiki/sources/effective-long-context.md) | 论文 | Meta NAACL 2024, Llama 2 → 32K 上下文，RoPE 缩放 | 2026-04-21 |
| [RewardBench](wiki/sources/rewardbench.md) | 论文 | NAACL 2025, RLHF 奖励模型评测基准，生成式 Judge 有竞争力 | 2026-04-21 |
| [AGIEval](wiki/sources/agieval.md) | 论文 | NAACL 2024, 20 项真实考试任务，双语（中英），人类中心评测 | 2026-04-21 |
| [MME 多模态评测](wiki/sources/mme.md) | 论文 | 14 子任务覆盖感知+认知，Yes/No 客观评测 | 2026-04-21 |
| [MMBench](wiki/sources/mmbench.md) | 论文 | Shanghai AI Lab, ~3000 选择题，20 细粒度能力，CircularEval | 2026-04-21 |
| [MM-Vet](wiki/sources/mm-vet.md) | 论文 | ICML 2024, 6 核心 VL 能力集成评测，218 题，GPT-4 Judge | 2026-04-21 |
| [MathVista](wiki/sources/mathvista.md) | 论文 | ICLR 2024, 6141 样本，视觉数学推理，28+3 数据集整合 | 2026-04-21 |
| [LVLM-EHub](wiki/sources/lvlm-ehub.md) | 论文 | VLM 全面评测基准，在线 Arena 人工评测，多维度能力量化 | 2026-04-21 |
| [VLMEvalKit](wiki/sources/vlmevalkit.md) | 论文 | MM '24, VLM 评测开源工具包，统一框架，模块化设计 | 2026-04-21 |
| [EvalCrafter](wiki/sources/evalcrafter.md) | 论文 | CVPR 2024, 700 prompt 视频生成评测，17 指标，人机相关性分析 | 2026-04-21 |
| [PIXIU/FLARE 金融评测](wiki/sources/pixiu-flare.md) | 论文 | 金融 NLP 多任务基准，FinMA 模型，5 类任务 | 2026-04-21 |
| [GPT 机器翻译评测](wiki/sources/gpt-mt-evaluation.md) | 论文 | Microsoft, GPT 翻译能力评测，多语言对比，BLEU/ChrF++ | 2026-04-21 |
| [代码 LLM 系统评测](wiki/sources/polycoder-code-eval.md) | 论文 | MAPS '22, PolyCoder 12 语言训练，HumanEval/MBPP 评测 | 2026-04-21 |
| [Prometheus](wiki/sources/prometheus.md) | 论文 | 开源 LLM 评审模型，Rubric 驱动细粒度评测，100K 反馈数据 | 2026-04-21 |
| [Prometheus 2](wiki/sources/prometheus-2.md) | 论文 | EMNLP 2024, 直接评分+成对排名双模式，权重合并技术 | 2026-04-21 |
| [Rubric Is All You Need](wiki/sources/rubric-is-all-you-need.md) | 论文 | 问题特定 Rubric 提升 LLM 代码评测准确性与一致性 | 2026-04-21 |
| [RL with Rubric Anchors](wiki/sources/rl-rubric-anchors.md) | 论文 | Rubric 锚点指导强化学习奖励模型训练 | 2026-04-21 |
| [Tulu 3](wiki/sources/2411-recent-eval.md) | 论文 | Ai2, 开放模型 Post-Training 前沿：SFT/DPO/RLVR 全流程 | 2026-04-21 |
| [Dramatron 剧本协作](wiki/sources/dramatron.md) | 论文 | CHI '23, LLM 协作写剧本，层级生成，15 位编剧用户研究 | 2026-04-21 |
| [ClassEval 类级代码生成](wiki/sources/classeval.md) | 论文 | ICSE '24, 100 个类级 Python 任务，3 种生成策略 | 2026-04-21 |
| [ChatGPT 医学准确性](wiki/sources/chatgpt-medical-accuracy.md) | 论文 | 33 医生×17 专科×284 题，中位准确度 5.5/6，8-17 天后显著改善 | 2026-04-21 |
| [LLM 临床决策评测](wiki/sources/llm-clinical-decision.md) | 论文 | Nature Medicine 2024, MIMIC-CDM 2400 病例，LLM 显著逊于医生 | 2026-04-21 |
| [评分量规形成性评估综述](wiki/sources/1-s2.0-scoring-rubrics-formative.md) | 论文 | 21 项研究系统综述，Rubric 促进透明性/反馈/自我调节 | 2026-04-21 |
| [Rubrics 与学习目标](wiki/sources/rubrics-learning-goals.md) | 论文 | Allen & Tanner 2006, STEM 教育 Rubric 设计实践指南 | 2026-04-21 |
| [Teaching with Rubrics](wiki/sources/teaching-with-rubrics.md) | 论文 | Andrade 2005, 教学中使用 Rubric 的优势与风险 | 2026-04-21 |
| [Rubric 设计研究](wiki/sources/rubric-design-education.md) | 论文 | Frontiers in Education 2018, Rubric 质量因素与评分可靠性 | 2026-04-21 |
| [Scoring Rubrics 指南](wiki/sources/scoring-rubrics-what-when-how.md) | 论文 | Moskal 2000, 分析型/整体型/通用/任务特定 Rubric 开发流程 | 2026-04-21 |
| [Rubric 缺陷与改进](wiki/sources/whats-wrong-right-rubrics.md) | 论文 | Popham 1997, 四大缺陷批判，倡导简短教学导向 Rubric | 2026-04-21 |
| [评分者间信度](wiki/sources/interrater-reliability.md) | 论文 | McHugh 2012, Kappa 统计量教程，信度等级标准 | 2026-04-21 |
| [临床预测模型评估](wiki/sources/clinical-prediction-model-eval.md) | 论文 | BMJ 2024, TRIPOD+AI 指南，区分度/校准/决策曲线 | 2026-04-21 |
| [ML 模型评估方法论](wiki/sources/ml-model-evaluation.md) | 论文 | Varoquaux & Colliot 2023, 交叉验证/偏差-方差/评估指标 | 2026-04-21 |
| [过拟合与模型调优](wiki/sources/overfitting-model-tuning.md) | 论文 | Montesinos López 2022, 正则化/超参调优/验证策略 | 2026-04-21 |
| [MT-Bench & Chatbot Arena](wiki/sources/mt-bench-chatbot-arena.md) | 论文 | LMSYS, 80 题多轮基准 + 众包匿名对战；排序量只有 average win rate（全文无 Bradley–Terry / 无 Elo，Elo→BT 切换见 arXiv:2403.04132）；一致率 S1 63–70% / S2 81–87%；人类票带「与 GPT-4 不一致才复核」的单向二阶段修正（75% 认可、34% 改选） | 2026-08-24 |
| [GPT-4 Technical Report](wiki/sources/gpt4-technical-report.md) | 论文 | OpenAI, 多模态大模型，Bar Exam 90th 百分位，MMLU 86.4%，可预测扩展 | 2026-04-21 |
| [InstructGPT](wiki/sources/instructgpt.md) | 论文 | OpenAI, RLHF 对齐里程碑，1.3B InstructGPT 优于 175B GPT-3，SFT→RM→PPO | 2026-04-21 |
| [Chain-of-Thought Prompting](wiki/sources/chain-of-thought.md) | 论文 | Google, CoT 推理提示，>100B 模型涌现能力，GSM8K +39pp | 2026-04-21 |
| [MMLU](wiki/sources/mmlu.md) | 论文 | UC Berkeley, 57 学科 15,908 题多任务理解基准，LLM 评测事实标准 | 2026-04-21 |
| [BLIP-2](wiki/sources/blip2.md) | 论文 | Salesforce, Q-Former 桥接冻结图像编码器与 LLM，188M 参数超 Flamingo80B | 2026-04-22 |
| [LLaVA](wiki/sources/llava.md) | 论文 | NeurIPS 2023, 视觉指令微调，GPT-4 数据生成，LLaVA-Bench | 2026-04-22 |
| [Llama 2](wiki/sources/llama2.md) | 论文 | Meta, 7B-70B 开源模型，RLHF 方法论，安全评测体系，"质量重于数量" | 2026-04-22 |
| [Rubicon 框架报道](wiki/sources/rubicon-news.md) | 新闻 | 蚂蚁浙大 Rubric 驱动 RL，Veto/饱和度感知聚合，5000+样本击败 671B | 2026-04-22 |
| [Rubric Is All You Need 博客](wiki/sources/rubric-all-you-need-blog.md) | 博客 | CRE/PRE/EME 三种评估方法技术解读，Leniency 指标 | 2026-04-22 |
| [Rubric Python 库](wiki/sources/rubric-lib-repo.md) | 仓库 | The LLM Data Company, 加权 Rubric 评测库，三种评分策略，RL 训练支持 | 2026-04-22 |
| [DR Tulu](wiki/sources/dr-tulu-repo.md) | 仓库 | Ai2, 演化 Rubric RL 训练深度研究 agent，8B 匹配 OpenAI DR | 2026-04-22 |
| [C-Eval 仓库](wiki/sources/ceval-repo.md) | 仓库 | SJTU-LIT, 13,948 道多选题覆盖 52 学科，NeurIPS 2023，中文考试型评测 | 2026-04-22 |
| [CLUE 仓库](wiki/sources/clue-repo.md) | 仓库 | CLUEbenchmark 社区, 9 个 NLU 任务+14G 语料库，COLING 2020，中文语言理解基准 | 2026-04-22 |
| [ChineseGLUE 仓库](wiki/sources/chineseglue-repo.md) | 仓库 | CLUEbenchmark 社区, 13 个任务经典版，中文 NLU 基准先驱 | 2026-04-22 |
| [SuperCLUE 仓库](wiki/sources/superclue-repo.md) | 仓库 | CLUEbenchmark 社区, 中文大模型综合评测，四大象限十大能力，含 Agent 和安全 | 2026-04-22 |
| [Prometheus 仓库](wiki/sources/prometheus-repo.md) | 仓库 | KAIST AI, 开源评测 LM，Rubric 驱动细粒度评测，Feedback Collection 数据集 | 2026-04-22 |
| [OpenCompass 评测平台](wiki/sources/opencompass-repo.md) | 仓库 | 上海 AI Lab, 一站式评测平台，70+ 数据集，20+ 模型，CompassKit/Hub/Rank 三件套 | 2026-04-22 |
| [lm-evaluation-harness](wiki/sources/lm-evaluation-harness-repo.md) | 仓库 | EleutherAI, 60+ benchmark，HuggingFace Open LLM Leaderboard 后端，行业事实标准 | 2026-04-22 |
| [HELM 评测框架](wiki/sources/helm-repo.md) | 仓库 | Stanford CRFM, 全面评测框架，多维度指标，扩展至 VHELM/HEIM/MedHELM 等 | 2026-04-22 |
| [AlpacaEval 自动评估器](wiki/sources/alpaca-eval-repo.md) | 仓库 | Stanford Tatsu Lab, LLM-as-Judge 成对评测，LC Win Rate 与 Arena 相关 0.98 | 2026-04-22 |
| [FastChat 平台](wiki/sources/fastchat-repo.md) | 仓库 | LMSYS/UC Berkeley, Chatbot Arena 底层平台，MT-Bench，Vicuna 训练/服务/评测 | 2026-04-22 |
| [HumanEval 仓库](wiki/sources/human-eval-repo.md) | 仓库 | OpenAI, 164 道 Python 代码生成题，pass@k 指标，执行式评测范式 | 2026-04-22 |
| [EvalScope 仓库](wiki/sources/evalscope-repo.md) | 仓库 | 阿里/ModelScope, 多后端评测框架，50+ 基准，LLM/VLM/Agent/Audio | 2026-04-22 |
| [Inspect AI 仓库](wiki/sources/inspect-ai-repo.md) | 仓库 | UK AISI, 200+ 预置评测，可组合组件，政府级 AI 安全评测基础设施 | 2026-04-22 |
| [PromptBench 仓库](wiki/sources/promptbench-repo.md) | 仓库 | Microsoft, Prompt 鲁棒性评测，4 级对抗攻击，DyVal 动态评测 | 2026-04-22 |
| [BEIR 仓库](wiki/sources/beir-repo.md) | 仓库 | TU Darmstadt, 17 数据集信息检索评测，零样本迁移，多架构支持 | 2026-04-22 |
| [RubricRAG](wiki/sources/2603.20882-rubricrag.md) | 论文 | 检索增强 Rubric 生成，从已有 rubric 库检索相似 rubric 指导新 rubric 生成 | 2026-04-23 |
| [RubricEval](wiki/sources/2603.25133-rubriceval.md) | 论文 | Rubric 级元评测基准，3,486 实例，GPT-4o 在 Hard 级仅 55.97% | 2026-04-23 |
| [RubricBench](wiki/sources/2603.01562-rubricbench.md) | 论文 | 评估 LLM rubric 与人类标准对齐度，覆盖度/精确度/可操作性/正交性评估 | 2026-04-23 |
| [DeCE](wiki/sources/2509.16093-dece.md) | 论文 | 分解式评测，Precision+Recall 拆分，r 从 0.12 提升至 0.78 | 2026-04-23 |
| [AdaRubric](wiki/sources/2603.21362-adarubric.md) | 论文 | Alibaba, 任务自适应 Rubric 生成，r=0.79, α=0.83，自适应维度>骨干模型能力 | 2026-04-23 |
| [LH-Bench](wiki/sources/2603.22744-lh-bench.md) | 论文 | Metaphi.ai, 长周期 Agent 三层评测，专家 rubric κ=0.60 vs LLM κ=0.46，binary-observable | 2026-04-23 |
| [Cross-Lingual Judge](wiki/sources/2603.18557-cross-lingual-judge.md) | 论文 | CISPA/Amazon, UCS 跨语言评测迁移，英文训练→11+语言零样本迁移 | 2026-04-23 |
| [MVES 框架](wiki/sources/2601.22025-mves-framework.md) | 论文 | Define-Test-Diagnose-Fix 评测循环，task-specific>generic prompt，MVES 三层框架 | 2026-04-23 |

## 模型
| 页面 | 机构 | 摘要 | 资料数 |
|------|------|------|--------|

## 评测基准
| 页面 | 领域 | 摘要 | 资料数 |
|------|------|------|--------|
| [DICES 对话安全评价数据集](wiki/benchmarks/dices-dataset-diversity-in-conversational-ai-evaluation-for-safety.md) | 对话安全与人口标注 | 990 题美印标注者池和 350 题美国多人口组设计；Q_overall 是整体安全判断 | 1 |
| [PRBench](wiki/benchmarks/prbench.md) | 法律+金融 | Scale AI，1,100 任务 / 19,356 criteria，专家 IRA 93.9% | 2 |
| [HealthBench](wiki/benchmarks/healthbench.md) | 医疗 | OpenAI，5,000 对话 / 48,562 criteria，Consensus 机制，后训练主评测台 | 3 |
| [BigLaw Bench](wiki/benchmarks/biglaw-bench.md) | 法律 | Harvey AI，三层架构 Core+Workflows+Retrieval，正负分 rubric | 2 |
| [AdvancedIF](wiki/benchmarks/advancedif.md) | 通用指令遵循 | Meta/Llama，1,600+ prompts，3 种任务类型，RIFL 规模化方案 | 2 |
| [CNFinBench](wiki/benchmarks/cnfinbench.md) | 中国金融合规 | 学术团队，13,000+ 实例，安全-有效性双轨 | 1 |
| [392 语音助手评测集](wiki/benchmarks/392-voice-assistant.md) | 语音助手/情感陪伴 | 百度内部，392 query，双策略 rubric，三值评分，多 persona | 1 |

## 机构与人物
| 页面 | 类型 | 摘要 | 资料数 |
|------|------|------|--------|
| [Scale AI](wiki/entities/scale-ai.md) | 机构 | AI 数据基础设施公司，PRBench + Rubrics as Rewards 开发者 | 3 |
| [OpenAI](wiki/entities/openai.md) | 机构 | GPT 系列开发者，HealthBench 与 simple-evals 开发者 | 3 |
| [Harvey AI](wiki/entities/harvey-ai.md) | 机构 | 法律 AI 公司，BigLaw Bench 开发者，18 人团队 | 2 |
| [Meta](wiki/entities/meta.md) | 机构 | Llama 系列开发者，AdvancedIF 开发者 | 2 |
| [LMSYS / Stanford](wiki/entities/lmsys.md) | 机构 | MT-Bench & Chatbot Arena、FastChat、AlpacaEval、HELM 开发者 | 5 |
| [Google](wiki/entities/google.md) | 机构 | IFEval、Chain-of-Thought 提出者，Gemini 系列开发者 | 2 |
| [小米](wiki/entities/xiaomi.md) | 机构 | MiMo-Audio 开发者，TTS-PRISM 语音诊断评测框架 | 1 |
| [理想汽车 (Li Auto)](wiki/entities/li-auto.md) | 机构 | 车企 AI 团队，RubricHub 主导者，Coarse-to-Fine rubric 生成 | 1 |

## 概念与方法论
| 页面 | 摘要 | 资料数 |
|------|------|--------|
| [LLM 评测的方差分解与概化理论](wiki/concepts/llm-evaluation-variance-decomposition.md) | 平方和、随机效应、G/D 研究与噪声信号比的用法；产地、厂商、版本三层嵌套、同尺度换代比较与等价界的设计要求 | 9 |
| [文化对齐结论的识别审计与负对照](wiki/concepts/cultural-alignment-identification-audit.md) | 共同结构、零差、选项轮换、错配标签、按题留出五类对照的先例，单篇复核清单与冻结规则的 10 个审计对象 | 11 |
| [群体观点分布对齐与测量](wiki/concepts/population-opinion-alignment.md) | 区分整体分布、群体差异、总体推断、隐层读出与题面敏感性，列出共同基线和留出要求 | 12 |
| [Rubric-Based 评测方法论](wiki/concepts/rubric-based-evaluation.md) | 细粒度评分标准替代模糊打分，五大原则、六阶段构建流程、四种指标体系、自动 Rubric 生成前沿、rubric-as-reward、语音模态扩展 | 16 |
| [LLM-as-Judge](wiki/concepts/llm-as-judge.md) | 用 LLM 作为自动评审者，三种校准方法，一致率基准，评测分解与自适应前沿（DeCE/AdaRubric/UCS），Rubric-RM，误差相关性、rating indeterminacy（2026-08-12 更正为「目标参数不可识别」）与上下文框架攻击，语音 Judge | 17 |
| [标注噪声与标注流水线质量](wiki/concepts/annotation-noise-and-pipeline-quality.md) | 参考标签自身的噪声：十二个主题簇（标签聚合/两阶段流水线/核验偏差与可识别性/弱监督依赖/judge 误差相关性/PPI 与 active testing/噪声基准/盲验证跨领域先例/锚定效应实测/抽检与验收抽样设计/干预设计买识别力/部分识别与自适应推断），155 篇文献索引 | 27 |
| [评测感知与评测作弊](wiki/concepts/evaluation-awareness-and-gaming.md) | 被测者知道自己在被评测：评测感知 AUC、sandbagging、对 automated judge 的上下文框架攻击，以及高风险考核的 bunching 检验方法学 | 3 |
| [符号可解性与定性矩阵理论](wiki/concepts/sign-solvability-qualitative-matrix-theory.md) | 只知符号、幅度完全任意时线性系统的哪些性质仍被决定：sign-solvable / L-matrix / SNS / sign-central / 定性 Farkas 概念族与复杂度，以及排序侧「对锥内所有权重都成立」的对偶锥刻画（Stein 1994、Viappiani 2020） | 2 |
| [混合比例的单侧可识别性](wiki/concepts/mixture-proportion-one-sided-identifiability.md) | `F = (1−κ)G + κH` 中 `κ` 只有一侧可识别：`κ*` 的 `ess inf f/h` 闭式、识别集 `[0, κ*]`，以及四个学科对同一条件的四个名字（purity / properness / irreducibility / anchor set）与术语对照 | 6 |
| [数字人视频重建质量评测方法](wiki/concepts/digital-human-video-evaluation.md) | 数字人视频重建评测全景：自动指标（CSIM/LPIPS/FVD/LSE 等）、人工 MOS/成对对比、VLM-as-Judge 新范式 | 0 |
| [RLHF](wiki/concepts/rlhf.md) | 基于人类反馈的强化学习，SFT→RM→PPO 经典流程，DPO/RLVR/Rubric-driven RL（RaR/RubricHub）演进方向 | 9 |
| [多模态大模型评测](wiki/concepts/multimodal-evaluation.md) | VLM 评测基准全景（MME/MMBench/MM-Vet/MathVista/EvalCrafter），评测方法论，BLIP-2/LLaVA 里程碑 | 8 |
| [评测框架与工具](wiki/concepts/evaluation-frameworks.md) | 12 个开源评测框架对比选型（OpenCompass/lm-eval-harness/HELM/EvalScope/Inspect AI 等） | 12 |
| [中文评测基准](wiki/concepts/chinese-evaluation-benchmarks.md) | ChineseGLUE→CLUE→C-Eval→SuperCLUE 发展脉络，中文特有评测挑战 | 5 |
| [代码生成评测](wiki/concepts/code-evaluation.md) | pass@k 执行式评测，函数→类→项目粒度演进，HumanEval/ClassEval/PolyCoder 对比 | 3 |
| [领域专项评测](wiki/concepts/domain-specific-evaluation.md) | 医疗/法律/金融/翻译/创作/长上下文六大领域评测全景，共性挑战分析 | 9 |
| [评测方法论基础](wiki/concepts/evaluation-methodology-foundations.md) | LLM 评测综述（What/Where/How）、幻觉分类、IRA/Kappa 统计方法、过拟合检测、参考标签噪声与 MAR/MNAR 区分 | 8 |

## 工具
| 页面 | 摘要 | 资料数 |
|------|------|--------|
| [Rubric-Forge](wiki/entities/rubric-forge.md) | 百度内部 Rubric 自动评分系统，Sonnet 4.6 评分，veto 机制 | 1 |

## 分析报告
| 页面 | 问题 | 日期 |
|------|------|------|
| [ModelBorders 研究价值复审：文化与群体差异方向](wiki/researches/modelborders-cultural-alignment-review-20261223.md) | 复核 DICES 指标、六地迁移、隐层与提示候选，因现有结果未通过新颖性和识别门槛而停止当前论文化 | 2026-12-23 |
| [392 Rubrics 可用性提升分析](wiki/analyses/392-rubric-improvement.md) | 392 评测集 rubrics 的五大改进方向：原子化拆分、模板化、统一评分、校准闭环、能力标签 | 2026-04-09 |
| [数字人视频重建人工评测量表 v1.0](wiki/analyses/digital-human-eval-rubric-v1.md) | 8+1 维度评分体系（对齐 caption 四层结构）、评分流程 SOP、校准培训、VLM 衔接方案 | 2026-04-16 |
| [视觉模型训练数据全景研究](wiki/analyses/visual-model-training-data-landscape.md) | VLM/图像生成/视频生成训练数据系统梳理：规模对比、多阶段范式、合成 caption 方法论、配比策略 | 2026-05-06 |
| [视觉模型评测方法全景研究](wiki/analyses/visual-model-evaluation-methods.md) | 图像/视频生成+VLM 理解评测 SOTA 方案：学习偏好模型、分解式评测、VLM-as-Judge 现状与局限 | 2026-05-06 |
| [两阶段标注噪声建模立论查证](wiki/researches/two-stage-annotation-noise-survey.md) | 「标注→质检」两阶段无 gold 可识别性立论的六维文献查证：贡献 1 被 Baba-Kashima KDD 2013 覆盖、贡献 2 被 Tai-Zhou AoAS 2025 占且有向约束是空杠杆、贡献 3 三层不成立；裁定需换方向，推荐「设计-识别格点」+ provenance 探针。**2026-08-10 增补三篇付费墙论文核实**：Tai-Zhou 假设 T 与 S 条件独立（差异线成立，定理 (2) go）、Sato-Miyazawa LRE 2022 确含 review 阶段（贡献 1 在离散类别层亦被占）、Hansen CSCW 2013 未获全文 | 2026-08-10 |
| [ICML 2025+2026 全量语料交集裁定](wiki/researches/004-icml-corpus-verdict.md) | ICML 近两年全量 4127 篇（2025 PMLR v267 1952 + 2026 icml.cc 2175）下载+筛选 370 篇精读：C1/C2/C3 三条全判死（kill 0.85/0.80/0.92）；**更正上一轮伪造的 Dorner-Hardt「scope out」引述**；改立 C4 调和 DH（单标好）vs Forest-vs-Tree（多标好）的方向矛盾。**三轮自查全部改写了结论**：GATE 2 读 FvT 全文发现 accuracy 也是非仿射（plurality=argmax）却 K\*=1，分界轴须改为「是否需解析完整 within-item 分布」+ 补 gap compression 项；**GATE 0 跨会场猎杀判 pass-with-narrowing——三规制表第一、二行连同三条推论被 nested estimation 文献（Gordy-Juneja MS 2010 / Rainforth ICML 2018）逐条同构覆盖**（连 B^(1/3)、V^(−1/3)、Jensen 因子、配图标题都在），调和位子确认空着，C4 只剩 margin 指数索引律 m\*∝B^(1/(2+a))（新意在「单边性破坏对称抵消」）+ 2×2 plug-in 构造轴 + 调和本身，须删八个卖点 | 2026-08-13 |
| [005 ICML 2027 论文大纲 v2](wiki/researches/005-icml2027-paper-outline.md) | 依 004 写大纲并过五路对抗评审（4 reviewer + 猎手）。**v1「聚合顺序决定偏差可消除性」判 not-viable（4 位全给 3 分）**，三条死因经一手复算确认：跨 criterion 相关 ρ≥0.6 时招牌现象消失且 AVG 在 m=1 翻正号（RADAR 实测真实 rubric r>0.84）、m=1 时 θ̂_avg≡θ̂_vote 恒等、**「医疗 550 双标注 gold」不存在**（547 条 = 50 case × 11 批，(case,batch) 零重复，措辞误读自 001 §5.1）。**v2 改投「all-pass 泛函的部分识别」**：LP sharp bounds 实测 m=1 时识别集 [0.25,1.00]、m≤12 连 gap 符号都不可定、宽度按 ≈m^(−0.7) 收缩且**不随 N 收缩**。**v2 亦已判死，见 006** | 2026-08-13 |
| [006 ICML 2027 方向终局裁定：STOP](wiki/researches/006-final-verdict-stop.md) | 第五轮评审判 **STOP，不写第六稿**。三条死因我已一手复算：招牌区间 [0.25,1.00] 只是 **Markov 不等式** `[max(0,2μ−1),min(1,2μ)]`（不需 LP/混合分布）；速率是**精确 Θ(1/m)** 即 Christoffel 函数 `π·f(1/2)/m`，`m^(−0.7)` 是预渐近伪影（n=1024 时斜率 −0.998）；**违背条件独立不是变保守而是无声失效**——ρ≈0.10 就让 m=32 的区间不含真值且 LP 不报警。附加：K≥3 时 m=1 的 all-pass 区间实为 **[0,1]**（Fréchet），且 `verify_f4.py` 的 K 参数从未被使用（全部数字是 K=1 的量）。CRT (2606.15031) 划界 = **observationally-equivalent**；定理 = Chebyshev–Markov 矩问题（链条无一晚于约 1991）。**终局：放弃理论定位，转 NeurIPS 2027 D&B；两周里程碑是测 ρ 与 f(1/2)——全族文献的共同输入量，从未被测量**。含六条流程改进（已写进 CLAUDE.md） | 2026-08-14 |
| [007 标注源抽检比例分配 playbook](wiki/researches/007-audit-allocation-playbook.md) | 回答「已知每个标注源的历史质量，怎么定抽减比例」。**核心：抽检比例不是从历史质量算出来的，是从目标算出来的**——六个目标给出六个不同的 f_i 且方向相反（C 源最差，在「估准整批」下拿最高 3.30%，在「多抓错误」下拿最低 1.33%）。四步程序：Step 0 谱宽 go/no-go（<1.3x 就均匀抽）→ Step 1 经验贝叶斯收缩（**0/20 收缩到 0.026 而非 0；不收缩在预算 40% 时反而输给均匀抽，低错误率场景代价 996x——收缩 >> 分配算法**）→ Step 2 选目标 → Step 3 加 f_min 下界（Bernoulli-CUSUM 的 `n_min = ARL1·D/D_batch`，与 N_i 无关，即每源抽同样条数而非同样比例）+ 随机化 → Step 4 遗忘因子闭环。**真实数据回测：收缩 Neyman 赢 proportional 10.02%，200/200 次划分全胜，闭式判据预测 1.101x vs 实测 1.111x**。三个 LLM 场景修正：judge 当质检员时 **Se 仅 0.23、J=0.165 → n 膨胀 19.8x（questioning 维度 83x）**，Tenenbein 两层设计除 dispatch 外都不该加；簇内相关实测 392 集 ρ=0.127→D=2.87，CUSUM 阈值不重标定则 ARL0 从 500 掉到 196。**结论：这是工程问题不是论文问题**——每个零件都有 1934–1991 归属（CSP-1 1943 / Dodge-Romig 1944 / Neyman 1934 / QMP-USP 贝尔实验室 1981 已上线的生产系统 / Johnson-Kotz-Wu 1991 ch.12 标题即 "Stratified populations: grading"）。两周动作与 006 产出 1 **合并**（同一个 ρ）。新增 S2 检索工具 `project/rd/tools/s2.py` | 2026-08-16 |
| [008 QMP/USP 落到真实交付数据](wiki/researches/008-qmp-on-delivery-data.md) | 用 QMP（Bell Labs 1981）套 raw/assets 四份真实交付数据（22767+6861+920+789 行，**本项目第一次拿到带真实抽检设计的数据**）。**结论：无论文级火花，但有一个概念性重构**——这四条产线做的是 **rectifying inspection（抽检即返工，Dodge 1943）不是 sampling inspection**：抽检行「最新作答人」100% 等于审核员、未抽检行 100% 等于标注员（22767 行闭合），所以审核结论就是交付物，007/QMP 共有的「估准整批错误率」是**错的目标**。其余实证：抽检设计是「全检/恰好一半」两态且 50% 态是**精确配额**（7 人 |n−N/2| 全 ≤1，抛硬币概率 1.66e-09）⇒ 必须用 FPC（SE 小 1.83x）；**四份文件一致显示审核员方差 ≥ 标注员方差**（caption_t1 全检对照组标注员 signal SD=0.0000 而审核员 0.0696）；分配单位应是**标注评分层不是人**（层 p 谱宽 4.83x，逐人 Neyman 仅省 0.19%）；现行抽检量相对「估准率」过剩 3.7–14.8x；已有 **m=2 的 25643 对**（κ=0.7216）精度优于「造 m=16」。**修正 007 两处**：真实 D=1.2–1.4 非 7.72、评分层是 stratum 非 cluster。**经两轮独立评审修订（数字审计 + 逻辑/归属评审）**：§3 v1 的「残差精确归零」被证为**同义反复**已整节撤回；**F1 的出厂错误率表已撤下**（建立在本页自己否掉的 Hui-Walter 上，审核 Sp=1.0 是边界解，且线性式内嵌被拒的条件独立 ⇒ 按三问筛应硬停），判据改用**交付内容级**证据（1917 条分歧行交付值 100% 等于审核员）；**「007 的 D=7.72」是本轮自造的错误归属**（007 的 D 是 2.87）；「目标函数错了」改为「本项目命中 007 的目标 (2) 而非 (1)，是确认不是反驳」；另 12 处已改。**归属缺口**：rectifying/AOQ 首出 Dodge & Romig 1929 非 Dodge 1943、AOQ-with-inspection-error 应引 Case-Bennett-Schmidt **1975**、「审核员方差>标注员方差」整条 rater severity / rater×ratee interaction 线未引（Hoyt 2000、Kish 1962、Leckie & Baird 2011）。未复算部分列在 §7.4 | 2026-08-17 |
| [009 Hui–Walter 空地：judge 面板的多总体识别机制](wiki/researches/009-hui-walter-gap-judge-panels.md) | 买识别力的两条路（依赖结构假设 vs 跨层 prevalence 变化）中第二条从未被用在 LLM judge 面板上；Prop 4 把出路穷举为「外部锚点或结构假设」。**先验偏负**（008 F11 已在真实数据上拒过 HW 一次；npop=4 G²=14.91 p=0.0049 且 Sp=1.0 边界解）。要填的两块空白：A（便宜）四个无标签诊断从没人在 judge 面板上报过——TCI 违背度量 Ŝ(τ) / 扣除标签不确定性后的残余相关 / CI-vs-Ising 伪似然 / leading-factor 检查；B（贵）Level 0–3 测量阶梯（分层通过率谱宽 ≥0.15 → CI 可检性 → 部分识别界宽 → 与 Ising 同 observable 对照）。负面读数照样填空白；诊断出数前不得升级为立论 | 2026-08-29 |
| [010 多模型 Judge 融合方法调研](wiki/researches/010-multi-judge-fusion-survey.md) | 融合方法四族全景：A 无模型规则（多数票/平均/**几何中位数** RoPoLL 抗污染）、B 潜变量模型（Dawid-Skene→谱方法→依赖感知 Ising/CARE/FUSE→高阶信息 ISP）、C 交互生成（ChatEval 辩论/meta-judge 面板 +15.55%/辩论自适应停机 NeurIPS 2025）、D 推断纠偏（PPI+gold 层，与前三族正交）。**承重负面结果：瓶颈不在聚合算法在误差相关**——9 judge 有效票数 ≈2.2，oracle 金标签加权也只关 ≤11% Condorcet gap，DS 高相关下反噬（MNLI 输给多数票），最好单 judge 常胜一切聚合；同家族相关仅比跨家族高 +0.047（削弱 PoLL 跨家族论据）。工程顺序：多样性（不同证据通道）> 聚合规则；下游估计走 PPI；上 DS/CARE 前先跑 009 空白 A 诊断。含证据级别三档声明与检索条件 | 2026-08-30 |

## ModelBorders 项目资料
- 2026-12-24 方差分解与厂商产地效应、文化对齐结论识别审计两轮查新归档：新增 76 个资料摘要页，概念页[LLM 评测的方差分解与概化理论](wiki/concepts/llm-evaluation-variance-decomposition.md)和[文化对齐结论的识别审计与负对照](wiki/concepts/cultural-alignment-identification-audit.md)。两个方向的查新状态均为部分覆盖。

- 2026-12-23 [研究价值复审](wiki/researches/modelborders-cultural-alignment-review-20261223.md)结论为停止当前论文写作和新增实验。相关方法近邻已汇入[群体观点分布对齐与测量](wiki/concepts/population-opinion-alignment.md)，DICES 条目见[对话安全评价数据集](wiki/benchmarks/dices-dataset-diversity-in-conversational-ai-evaluation-for-safety.md)。


- 2026-12-21 [地区默认值来源与复算](wiki/sources/cldr-49-0-0.md)、[Unicode CLDR 数据](wiki/entities/unicode-cldr.md)和[多地区共用一套格式时如何评估](wiki/concepts/locale-defaults.md)。241 个地区共有 13 种完整组合。

- 2026-12-20 [[modelborders-olmo-tisp-population-20261220|Olmo 3 固定隐层读出的多调查地对照]]。六个本地与十二个迁移读出，52 个调查地和固定美中外部参照。

- 2026-12-18 [文化偏好与后训练](wiki/concepts/cultural-preferences-post-training.md) 汇总直接微调、隐性迁移与隐层干预的证据。

- 2026-12-15 新增厂商与跨代候选的固定修订、许可和底座线索。[来源归档](wiki/sources/modelborders-open-roster-20261215.md)

- 2026-12-08 厂商扫描的覆盖范围、缺口及五份固定版本模型卡。[开源判官候选来源](wiki/sources/modelborders-open-roster-20261208.md)
