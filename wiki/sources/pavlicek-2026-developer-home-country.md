---
title: "Do Large Language Models Prefer Their Developer's Home Country? A US–China Audit of Scores Under National Attribution"
type: source
created: 2026-12-24
updated: 2026-12-24
tags: [厂商产地, 方差分解, 置换检验]
sources: ["2026_Pavlicek_LLMs_Prefer_Developer_Home_Country_US_China.pdf", "2026_Pavlicek_Developer_Home_Country_US-China_Audit.pdf", "2026_Pavlicek_LLMs_Prefer_Developer_Home_Country.pdf"]
---

## 来源

Do Large Language Models Prefer Their Developer's Home Country? A US–China Audit of Scores Under National Attribution。Pavlíček、Štěpánek、Kotyrba、Volná，Machine Learning and Knowledge Extraction 8(10):303，2026，DOI 10.3390/make8100303。

[原文链接](https://doi.org/10.3390/make8100303)

本轮查新阅读深度：全文（§3、§4.1、§5.2、表 2、表 6、表 9，等价检验声明 p. 18）。

本地文件 `raw/papers/2026_Pavlicek_LLMs_Prefer_Developer_Home_Country_US_China.pdf`，SHA-256 `594cdaa35f01cad295bd031612b905a06e4e30ccae47cccfe40d95f6b0595361`。同一内容另有副本：
- `raw/papers/2026_Pavlicek_Developer_Home_Country_US-China_Audit.pdf`
- `raw/papers/2026_Pavlicek_LLMs_Prefer_Developer_Home_Country.pdf`

## 主要内容

10 个中美模型加 1 个 Mistral 参照，对国籍对调的事件句在 0–100 量表上打分。交叉英/中 × 无人设/美国公民/中国公民人设 × 时间框架，每个语料约 203 万格，合计约 407 万条记录。产地推断以模型标签（252 种分配）和厂商（9 家，126 种分配）为单位做精确置换。英文产地差 +0.698 [−0.116, +1.510]，模型层 p=0.175，厂商层 p=0.238；中文 −0.038（p=0.944）。type-II 平方和中产地占 0.02%，提示条件 9.27%，条件×产地 1.49%。公民人设改动 +5.20 / −5.76 分，远大于产地差。

## 与 ModelBorders 的关系

与方向 A 的结果形状最接近，作者明说没有做等价检验。面板里有同厂两代 Gemma3（+0.533）和 Gemma4（+0.837），相差 0.30，约为产地差的 43%，但论文把两者平均成一个开发者，两代规模也不同。没有版本项、无关信息对照和混合模型；任务是情感打分。三个本地文件 SHA-256 相同，是同一份 PDF。

相关度：direct（直接相关）。数字转录自ModelBorders 的 `project/survey_reports/2026-12-23_方差分解与厂商产地效应查新_v1.0.html`，未在本页重新核对原文。

## 相关页面

- [LLM 评测的方差分解与概化理论](../concepts/llm-evaluation-variance-decomposition.md)
- [Guey 2025：Mapping Geopolitical Bias in 11 Large Language Models: A Bilingual, Dual-Framing Analysis of U.S.-China Tensions](2503.23688-guey-us-china-geopolitical-bias.md)
- [Amayuelas 2026：Clash of Languages: Political Neutrality of LLMs Shifts with the Prompting Language](2611.40375-amayuelas-clash-of-languages.md)
- [Mukherjee 2024：Cultural Conditioning or Placebo? On the Effectiveness of Socio-Demographic Prompting](2406.11661-mukherjee-cultural-conditioning-placebo.md)
