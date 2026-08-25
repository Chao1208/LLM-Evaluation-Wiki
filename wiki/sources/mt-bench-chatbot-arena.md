---
title: "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"
type: source
created: 2026-04-21
updated: 2026-08-24
tags: [evaluation, LLM-as-Judge, benchmark, chatbot, multi-turn, pairwise-comparison, average-win-rate, 2023]
sources: [2306.05685-mt-bench-chatbot-arena.pdf]
---

> **2026-08-24 勘误（底材全文核对后）**：本页此前把 Arena 的 **ELO 表**与「ELO 评分体系」归给本篇论文，
> 这是错的。本篇论文（arXiv:2306.05685v4，30 页）全文 **没有 Bradley–Terry、没有 Elo**：
> `Bradley` 命中 0 行、`\bElo\b` 命中 0 行、`\bBT\b` 命中 0 行；
> 它唯一的排序量是 **average win rate**。Elo 与 Bradley–Terry 属于 LMSYS 在线排行榜与
> 后续平台论文 arXiv:2403.04132，见下文「排序量的归属」一节。

## 概述

本文由 UC Berkeley LMSYS 团队（Lianmin Zheng, Wei-Lin Chiang, Ying Sheng 等）于 2023 年 6 月发表（arXiv: 2306.05685，NeurIPS 2023），系统性地探讨了使用强 LLM（如 GPT-4）作为评审者来评估聊天助手质量的可行性与方法论。文章提出两个互补的评测系统：**MT-Bench**——一个精心设计的多轮对话基准，和 **Chatbot Arena**——一个基于众包的匿名随机对战平台。两者共同构成了 LLM 评测领域最具影响力的评价体系之一。

## 排序量的归属（本篇 vs 在线排行榜）

- **本篇论文的排序量只有 average win rate**。§4.1 Metrics 逐字：
  > “Average win rate is the average of win rates against all other players.
  > These metrics can be computed with or without including tie votes.”
- 本篇全文只有 2 行提到在线排行榜，且**不给排行榜的统计方法**，只留一条 HF Space 链接
  （`huggingface.co/spaces/lmsys/chatbot-arena-leaderboard`）。
- **Elo → Bradley–Terry 的官方切换写在平台论文 arXiv:2403.04132**
  （*Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference*）。该文 p4 逐字：
  > “Finally, we remark that previous evolutions of our online interface have reported different
  > ranking scores, such as the Elo score (Elo, 1967) instead of the BT coefficients.
  > We made this change because the BT coefficients are better for the purpose of statistical estimation.”
  同文另给 BT 系数的置信区间构造与多重性校正，并在附录 B 给出 BT 的非参数扩展。
- ⇒ 因此引用「Arena 排行榜用 Bradley–Terry」时应引 **2403.04132**，不可引 2306.05685。

## 关键发现

- **LLM-as-Judge 的可行性**：强 LLM（尤其是 GPT-4）作为评审者时，与人类专家评审的一致率超过 **80%**，接近人类评审者之间的一致率水平
- **位置偏差（Position Bias）**：LLM 评审存在系统性偏差，倾向于偏好第一个出现的回答；通过交换位置并取平均可以有效缓解
- **冗余偏差（Verbosity Bias）**：LLM 评审倾向于偏好更长、更详细的回答，即使内容质量并不更优
- **自我增强偏差（Self-Enhancement Bias）**：LLM 评审倾向于给自己生成的回答更高分数（GPT-4 自偏约 +10% 胜率、Claude-v1 约 +25%），但原文明确说样本量与差异都不足以断定存在自偏
- **多轮对话的区分力**：MT-Bench 的多轮设计（follow-up 问题）能有效区分模型在复杂推理和指令遵循上的能力差异
- **一致率有两套口径，差距很大**：S1（含 tie，且把位置不一致记作 tie，随机基线 33%）与 S2（只留非 tie 票，随机基线 50%）。摘要与结论引用的 “over 80%” 是 **S2** 数；同一批数据在 S1 下只有 63–70%
- **人类专家票带一个由自动判官触发的二阶段修正**：数据采集时，仅当人类的票与 GPT-4 judge 不一致，才把 GPT-4 的判词展示给标注者并询问其是否合理；结果是人类认为 GPT-4 合理占 **75%**，且 **34%** 的情形人类愿意改自己的选择（p7 正文 + 附录 C.1 + Figure 18）。原文未说明公开释放的 3K expert votes 记录的是修正前还是修正后的票
- **采集界面另有两条机制只写在图注里**：标注者若不自信可 **skip 最多 5 题**；数学/推理类题目可看参考解。两者的规模原文均未报告

## 方法论

### MT-Bench

- **80 个高质量多轮问题**，覆盖 8 个类别：写作（Writing）、角色扮演（Roleplay）、提取（Extraction）、推理（Reasoning）、数学（Math）、编程（Coding）、知识（STEM）、人文（Humanities）
- 每个问题包含两轮对话：初始问题 + 追问（follow-up），追问通常增加约束或要求修改
- 评分方式：GPT-4 单体评分（1-10 分制）或成对对比
- 参考答案辅助：为数学/推理类题目提供参考答案以提高评分准确性
- 人类侧：**58 名专家级标注者**（多为研究生），每人至少评 20 道随机多轮题，共约 **3K** 票

### Chatbot Arena

- **众包匿名对战**：用户提交问题，两个匿名模型同时生成回答，用户投票选择更优者
- 本篇用于一致性分析的是从 30K 众包数据里**随机抽取的 3K 单轮票**，来自 **2,114 个独立 IP**
- 模型匿名机制确保评价的公正性
- ⚠️ 本篇**不**描述在线排行榜的评分算法（见「排序量的归属」）

### 一致性分析框架

- 一致率定义（§4.1 + 附录 D.3）：两类判官各随机抽一个个体（不能是同一个），在随机抽一题上意见相同的概率。**是 pairwise 一致率，不做偶然一致校正**，改用「两个随机判官」的一致率 R 作为印在表头的基线
- 平局处理：两种口径并列报告 —— **S1** 含非 tie + tie + 位置不一致（位置不一致记作 tie）；**S2** 只留非 tie 票
- 附录 D.3 讨论了「参照本身有噪声会压低可达一致率」，逐字：
  > “Note that the agreement among humans could be a lower estimation compared to the agreement of
  > GPT4 and humans. … The upper bound of the agreement between GPT-4 and humans is the agreement
  > between human-majority and human.”
  对策是引入 **human-majority** 这一聚合判官并把 human-majority × human 当作上界，但不估计噪声率、不做去偏
- 系统分析了三类偏差：位置偏差、冗余偏差、自我增强偏差
- 提出了交换位置（swap，两个顺序都跑、不一致就判 tie）、随机化位置、chain-of-thought judge 与 reference-guided judge 等缓解方法
- **本篇没有任何不确定性量化**：`confidence` / `interval` / `bootstrap` 三词合计命中 0 行；`sample size` 命中 0 行

## 重要数据

### 据本篇论文

| 指标 | 数值 |
|------|------|
| MT-Bench 问题数 | 80（8 类别 × 10 题） |
| 对话轮次 | 2 轮/题 |
| 人类标注者数（MT-Bench） | 58 名专家级 |
| MT-Bench 人类票数 | 约 3K |
| Arena 总投票数 | >30,000（一致性分析用其中随机 3K 单轮票，2,114 个独立 IP） |
| 评测模型数（MT-Bench） | 6 个（GPT-4, GPT-3.5, Claude-V1, Vicuna-13B, Alpaca-13B, LLaMA-13B） |

一致率（Table 5 / Table 6，上格为一致率、下格为票数）：

| 数据集 | 判官对 | S1（含 tie，R=33%） | S2（去 tie，R=50%） | 票数 S1/S2 |
|---|---|---|---|---|
| MT-Bench 第 1 轮 | 人 × 人 | 63% | **81%** | 721 / 479 |
| MT-Bench 第 2 轮 | 人 × 人 | 67% | **82%** | 707 / 474 |
| MT-Bench 第 1 轮 | GPT-4-Pair × 人 | 66% | 85% | 1343 / 859 |
| MT-Bench 第 2 轮 | GPT-4-Pair × 人 | 66% | 85% | 1325 / 864 |
| MT-Bench 第 1 轮 | GPT-4-Single × 人 | 60% | 85% | 1280 / 739 |
| MT-Bench 第 1 轮 | GPT-4-Pair × GPT-4-Single | 70% | 97% | 1138 / 662 |
| Chatbot Arena | GPT-4-Pair × 人 | 64% | **87%** | 3066 / 1944 |
| Chatbot Arena | GPT-3.5 × 人 | 54% | 83% | 3061 / 1567 |
| Chatbot Arena | Claude × 人 | 53% | 84% | 3062 / 1475 |
| Chatbot Arena | 人 × 人 | — | — | **本篇未报告** |

MT-Bench 分数（Table 7 区域，本篇印出的两条）：

| 模型 | MT-Bench 得分 |
|------|--------------|
| GPT-4 | 8.99 |
| GPT-3.5 | 7.94 |

### 据 LMSYS 在线排行榜（**非本篇论文**，抓取时点未知）

⚠️ 下表的 Arena ELO 数值以及 Claude-v1 / Vicuna-13B 的 MT-Bench 分数
**在 arXiv:2306.05685v4 全文中命中 0 次**（逐个数字核过：`1225`/`1195`/`1155`/`1010`/`930`/`826`/`7.90`/`6.57` 全部 0 次）。
它们来自 LMSYS 维护的在线排行榜（HF Space），而该排行榜的数值随时间变动、**本页无法确定抓取时点**。
引用时须标注来源为在线排行榜而非论文，并注明快照时间未知。

| 模型 | MT-Bench 得分（排行榜） | Arena ELO（排行榜） |
|------|--------------|-----------|
| GPT-4 | 8.99 | 1225 |
| Claude-v1 | 7.90 | 1195 |
| GPT-3.5-turbo | 7.94 | 1155 |
| Vicuna-13B | 6.57 | 1010 |
| Alpaca-13B | 4.53 | 930 |
| LLaMA-13B | 2.61 | 826 |

## 局限性

- MT-Bench 仅 80 题，覆盖面有限，可能无法反映所有实际使用场景
- GPT-4 作为评审者本身存在偏差，对其自身生成内容可能存在系统性偏好
- 多轮对话仅两轮，无法测试更长上下文的对话能力
- 数学/推理类评分即使有参考答案辅助，LLM 评审仍可能出错
- Arena 的用户自选问题可能存在分布偏差
- **本篇不做任何不确定性量化**（无置信区间、无 bootstrap、无样本量论证），也不描述标注员质检机制（`quality control` / `screening` / `qualification` 命中 0 行）
- **人类票的可比性受二阶段修正影响**：人只看到 GPT-4 的判词、看不到另一个人的，因此 GPT-4 × 人的一致率与人 × 人的一致率不是在同一条件下测得的
- 在线排行榜的 Elo/BT 排名受用户群体分布影响，不同时期的提问风格变化可能影响排名稳定性（该问题属排行榜与 arXiv:2403.04132，不属本篇）

## 相关页面

- [LLM-as-Judge](../concepts/llm-as-judge.md)
- [Rubric-based 评测方法](../concepts/rubric-based-evaluation.md)
- [OpenAI](../entities/openai.md)
