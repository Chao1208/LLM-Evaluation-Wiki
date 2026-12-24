---
title: "文化偏好与后训练"
type: concept
created: 2026-12-18
updated: 2026-12-24
tags: [文化评测, 后训练, 模型行为]
sources: ["2507.14805-subliminal-learning.pdf", "2508.13426-align-word-association.pdf", "2610.41301-subliminal-reinforcement-learning.pdf", "2603.01204.pdf", "2610.06562.pdf", "2510.13154-alignment-veto.pdf", "2609.25760-limits-simulated-societies.pdf", "2605.14420-dvmap.pdf", "2404.08699-politune.pdf", "2507.21509-persona-vectors.pdf", "2402.10946.pdf", "2405.12744.pdf", "2505.16408.pdf", "2509.21798.pdf", "2605.31328.pdf", "2606.18606.pdf", "2609.00565.pdf", "2609.04485.pdf", "2610.30884.pdf", "2606.00995.pdf", "2608.05734.pdf"]
---

## 要回答的三个问题

直接文化微调是否改变模型在无国别角色的新题上的选择。与原训练任务语义无关的数据或奖励能否传递偏好。隐层变化是否会推动答案变化。这三项证据须分别验证。

## 核心证据

词联想训练迁移到 WVS 已有 SFT 与在线 PPO 结果。逐国 DPO 适配器研究在去国名的留题上发现与训练锚点的关联，但与独立 WVS 人类结果的关联仍不确定。数字串 SFT、偏好标签 DPO 和评分 GRPO 都能在部分设置传递动物偏好。异构设置中的结果依赖模型、任务与训练方式。

## 本项目可用的对照

同一开放权重从共同起点做双向训练和中性对照。用原量表、共同语言、未见题族和独立人类调查检查默认选择，同时保留组内离散程度。固定候选隐层方向，并用移除、加入及随机方向检验答案是否跟随。原调查的特殊选项和题目共同倾向要单独核查。

## 公开检查点与文化训练因素

[Olmo 3 技术报告](../sources/2512.13961-olmo-3.md)公开部分训练数据筛选、监督训练和直接强化学习路径。ModelBorders 的固定题面在基础版到思考监督版观察到美国人类样本方向的英文变化。思考监督版也经历了来源混合、生成数据筛选、检查点选择与合并，公开资料无法隔离单一因素。通用对话强化学习支线初轮未复现同等幅度。对后续指令阶段需把答题格式和实际偏好分开复验。

## 相关页面

- [群体观点分布对齐与测量](population-opinion-alignment.md)

- [[modelborders-olmo-tisp-population-20261220|Olmo 3 固定读出的 52 地对照]]。偏好优化与最终指令间的固定读出在美中参照下同向，删能力题族后转负。固定预测与各对重拟合的排序口径分开保留。

- [用数字串传递偏好](../sources/2507.14805-subliminal-learning.md)
- [词联想训练与文化价值观](../sources/2508.13426-align-word-association.md)
- [隐性强化学习](../sources/2610.41301-subliminal-reinforcement-learning.md)
- [偏好标签里的隐性信号](../sources/2603.01204.md)
- [群体偏好训练与去国名评估](../sources/2610.06562.md)
- [对齐训练与文化问题的拒答](../sources/2510.13154-alignment-veto.md)
- [问卷模拟的组内差异](../sources/2609.25760-limits-simulated-societies.md)
- [GRPO 学习人口画像与价值判断](../sources/2605.14420-dvmap.md)
- [用偏好数据调节政治取向](../sources/2404.08699-politune.md)
- [从激活方向观察微调后的行为变化](../sources/2507.21509-persona-vectors.md)
- [用调查题及改写微调文化模型](../sources/2402.10946.md)
- [微调中的语言与文化判断](../sources/2405.12744.md)
- [问卷与文化叙事的训练对照](../sources/2505.16408.md)
- [文化奖励模型的评测](../sources/2509.21798.md)
- [强化学习奖励与涌现行为](../sources/2605.31328.md)
- [训练可调节的文化奖励模型](../sources/2606.18606.md)
- [文化匹配与多样性的权衡](../sources/2609.00565.md)
- [定向微调与人群距离](../sources/2609.04485.md)
- [跨底座的隐性蒸馏](../sources/2610.30884.md)
- [通过激活方向干预隐性学习](../sources/2606.00995.md)
- [教师产生隐性特征的不同方式](../sources/2608.05734.md)
- [模型会隐性传递偏好](../sources/nature-news-subliminal-learning-20260415.md)
- [Anthropic 的隐性学习研究介绍](../sources/anthropic-subliminal-learning-20250722.md)
- [国家媒体与模型回答](../sources/waight-state-media-control-20260513.md)
- [模型所属地区、语言与政治评价](../sources/buyl-creator-ideology-20260107.md)
- GlobalOpinionQA 评测基准（本知识库尚无独立基准页）。

## 独立调查与同一问卷内的新题

已登记 [[world-values-survey-crosswave-20261219|WVS 两波原表]]、[[wellcome-global-monitor-science-trust-20261219|Wellcome 科学家信任]] 与 [[tisp-science-trust-20261219|TISP 四维科学家信任问卷]]。WVS 的肖像题可作整族留出，Wellcome 两题的最高档在人类中换向，旧适配器未复现。TISP 的各维度可作为同一问卷内的新题，须区分整体选档偏好与逐题方向。

[[scientist-ability-external-surveys-20261220|皮尤与欧洲晴雨表的能力题源]]登记了可继续核查的五档学术能力近邻。欧晴的同人二档还给出了 2021 英爱智力相对沟通评价的发布边际差，2024 缺答后方向未界定。实际语言词句与两波招募方式单列。 2021 的差在年龄和性别分别配平后维持，2024 仍跨零。最新分国 C 卷证实 2024 英国含北爱尔兰，访问方式的 24 人差额仍待核实。

[TISS 英美同人诚信](../sources/tiss-integrity-uk-us-20261220.md)提供英语同卷的独立五档参照，同人净胜的英美点差跨零。[十国情景的诚实与责任](../sources/scientist-scenario-integrity-20261220.md)能够固定人物情景并分别检查随机条件，同语同词句的主比较仍缺证。若用其评估模型，须分别保留题义、受访者共同作答和题干及答档变体。

同一受访者在科学的公共角色题块上使用 1、5 和 3 的频率可用来配平样本。MiniCPM5 在原问卷各维度留出的题上，配平后六种全样本口径去均分仍首先匹配美中，Phi-4 未复现。锚题的真实态度与答档用法都可能影响频率。[[liu-2017-extreme-response-style|端点作答与跨组测量等值性]]给出独立的心理测量动机。
- [LLM 评测的方差分解与概化理论](llm-evaluation-variance-decomposition.md)：产地、厂商与版本项的比较，含 base→chat 与同厂换代证据
- [文化对齐结论的识别审计与负对照](cultural-alignment-identification-audit.md)
