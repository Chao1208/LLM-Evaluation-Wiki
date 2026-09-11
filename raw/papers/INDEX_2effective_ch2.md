# INDEX — 2effective 论文第 2 章「相关工作」引文原文归档

- 撰写者：Ducc survey subagent
- 建立时间：2026-09-11 15:57
- 归档目录：`/Volumes/baseH/wiki-hub/LLM-Evaluation-Wiki/raw/papers/`
- 元数据依据：`2effective/project/survey_reports/2026-09-11_第2章参考文献核实.html`
- 本目录此前无索引文件；本文件为首个索引，格式沿用目录内 PDF 的命名习惯（arXiv 用 `<id>-<slug>`，ACL Anthology 用 `<anthology-id>`，老经典用 `<作者>-<年>-<slug>`，会议/期刊用 `<venue><year>-<作者>-<slug>`）。
- 校验方法：`file` 看类型 + 读首 5 字节确认 `%PDF-` + `pypdf` 读页数并抽首页文本比对标题。全部 18 条均通过（无 HTML 错误页伪装成 PDF 的情况）。

## 一、已在库（本次只核对可读性，未重复下载）

| 引文键 | 文件名 | 字节数 | 页数 | 校验 |
|---|---|---|---|---|
| Zheng et al. 2023（MT-Bench, NeurIPS 2023 D&B） | `2306.05685-mt-bench-chatbot-arena.pdf` | 1,580,141 | 29 | 已获取 |
| Kohli 2026（Nine Judges, Two Effective Votes） | `2605.29800-nine-judges-two-effective-votes.pdf` | 488,272 | 14 | 已获取 |
| Kim et al. 2025（Correlated Errors in LLMs，arXiv 版） | `2506.07962-correlated-errors-in-large-language-models.pdf` | 4,893,467 | 29 | 已获取（arXiv v1，首页有 `arXiv:2506.07962v1 [cs.CL] 9 Jun 2025` 水印） |
| Kim et al. 2025（**ICML 2025 正式版**，PMLR 267:30038–30066） | `icml2025-kim-correlated-errors-in-large-language-models.pdf` | 5,245,867 | 29 | 已获取（2026-09-11 16:09 补档，见 §五） |
| Dawid & Skene 1979 | `dawid-skene-1979-observer-error-rates-em.pdf` | 802,649 | 10 | 已获取 |

## 二、本次新增归档（12 个文件，覆盖 12 条文献 + 1 条部分获取）

| 引文键 | 文件名 | 来源 URL | 字节数 | 页数 | 下载时间 | 状态 |
|---|---|---|---|---|---|---|
| Verga et al. 2024（Replacing Judges with Juries） | `2404.18796-replacing-judges-with-juries.pdf` | https://arxiv.org/pdf/2404.18796 | 672,920 | 17 | 2026-09-11 15:47 | 已获取（v2，至今仍为预印本，无正式版） |
| Thakur et al. 2024（arXiv 预印本） | `2406.12624-judging-the-judges-alignment-vulnerabilities-arxiv-2024.pdf` | https://arxiv.org/pdf/2406.12624 | 2,159,848 | 27 | 2026-09-11 15:47 | 已获取（v6） |
| Thakur et al. 2025（GEM² 2025 workshop 正式版） | `2025.gem-1.33.pdf` | https://aclanthology.org/2025.gem-1.33.pdf | 2,046,059 | 27 | 2026-09-11 15:49 | 已获取（首页页眉即 pp. 404–430） |
| Dorner et al.（Limits to scalable evaluation，arXiv 版） | `2410.13341-limits-to-scalable-evaluation-at-the-frontier.pdf` | https://arxiv.org/pdf/2410.13341 | 583,110 | 27 | 2026-09-11 15:47 | 已获取（v4，作者自注 “ICLR 2025”） |
| Dorner et al. 2025（ICLR 2025 camera-ready） | — | https://openreview.net/pdf?id=NO6Tv6QcDs | — | — | — | **未获取**：OpenReview 全站人机校验（`ChallengeRequiredError` / Error 403 “Verifying your browser”），API 与 PDF 端点同时被拦，需登录或过验证码。内容以上一行 arXiv v4 为准 |
| Pavlick & Kwiatkowski 2019（TACL 7:677–694） | `Q19-1043.pdf` | https://aclanthology.org/Q19-1043.pdf | 1,509,900 | 18 | 2026-09-11 15:50 | 已获取 |
| Plank 2022（EMNLP 2022, pp. 10671–10682） | `2022.emnlp-main.731.pdf` | https://aclanthology.org/2022.emnlp-main.731.pdf | 438,141 | 12 | 2026-09-11 15:49 | 已获取 |
| Nie et al. 2020（EMNLP 2020, pp. 9131–9143） | `2020.emnlp-main.734.pdf` | https://aclanthology.org/2020.emnlp-main.734.pdf | 791,555 | 13 | 2026-09-11 15:49 | 已获取 |
| Raykar et al. 2010（JMLR 11:1297–1322） | `jmlr2010-raykar-learning-from-crowds.pdf` | https://jmlr.org/papers/volume11/raykar10a/raykar10a.pdf | 238,950 | 26 | 2026-09-11 15:50 | 已获取（首页页眉 “JMLR 11 (2010) 1297-1322”，确为 7 作者版） |
| Comon 1994（Signal Processing 36(3):287–314） | `comon-1994-independent-component-analysis-a-new-concept.pdf` | https://hal.science/hal-00417283/document | 2,052,441 | 29 | 2026-09-11 15:51 | 已获取（**HAL 作者版**，非 Elsevier 排版版；含 HAL 封页，hal-00417283） |
| Laloux et al. 1999（PRL 83(7):1467–1470） | `cond-mat-9810255-laloux-noise-dressing-financial-correlation-matrices.pdf` | https://arxiv.org/pdf/cond-mat/9810255 | 191,453 | 3 | 2026-09-11 15:49 | 已获取（arXiv 预印本 v1，1998-10-20；`journal_ref` = PRL 83(7),1467(1999)） |
| Lu & Rajapakse 2005（IEEE TNN 16(1):203–212） | — | https://doi.org/10.1109/TNN.2004.836795 | — | — | — | **未获取**：IEEE 付费墙。Unpaywall / OpenAlex / Semantic Scholar 三处均报 `closed`、无任何 OA 副本；NTU 机构库只有同主题**博士论文**《Constrained ICA and applications》(Lu, Wei, 2003, Thesis)，非该期刊论文，**不冒充** |
| Dietterich 2000（MCS 2000, LNCS 1857:1–15） | `mcs2000-dietterich-ensemble-methods-in-machine-learning.pdf` | https://web.engr.oregonstate.edu/~tgd/publications/mcs-ensembles.pdf | 200,651 | 15 | 2026-09-11 15:50 | 已获取（作者主页版，页数 15 与 pp. 1–15 一致） |
| Lipsitch et al. 2010（Epidemiology 21(3):383–388） | `lipsitch-2010-negative-controls-confounding-bias.pdf` | https://dash.harvard.edu/server/api/core/bitstreams/7312037d-b555-6bd4-e053-0100007fdf3b/content | 157,180 | 13 | 2026-09-11 15:55 | 已获取（Harvard DASH 绿色 OA，NIH 作者稿 + DASH 封页；PMC3053408 亦有全文但 PMC/Europe PMC 的 PDF 端点被 reCAPTCHA/520 拦住） |
| Kish 1965（Survey Sampling） | `kish-1965-survey-sampling-front-matter-only.pdf` | https://archive.org/download/SurveySampling/SurveySampling.pdf | 401,670 | 10 | 2026-09-11 15:53 | **部分获取**：该 IA 扫描件只有 10 页（书名页 / 版权页 / Preface），**无目录、无正文**。全书 XVI+643 页；另两个 IA 件 `surveysampling00kish`、`surveysampling00lesl` 为 `access-restricted-item`（仅限借阅），不可下载 |
| Condorcet 1785（Essai…pluralité des voix） | `condorcet-1785-essai-application-analyse-probabilite-decisions-pluralite-voix.pdf` | https://www.e-rara.ch/zut/download/pdf/1175327 （DOI 10.3931/e-rara-3791） | 85,631,126 | 509 | 2026-09-11 15:54 | 已获取（**全书 509 页**，ETH-Bibliothek 扫描，A Paris 1785 原版；Gallica 的 `bpt6k1057808s`（519 视图）因 “Vérification de sécurité” 无法脚本下载） |

## 三、未获取清单（3 项）与原因

1. **Dorner et al. 2025 ICLR camera-ready** — OpenReview 人机校验拦截（API 返回 `ChallengeRequiredError`，PDF 端点返回 Error 403 页面；真实浏览器亦停在 “Verifying your browser” 验证码）。已归档 arXiv v4，作者自注 “ICLR 2025”，页数同为 27。
2. **Lu & Rajapakse 2005, IEEE TNN 16(1):203–212** — IEEE 付费墙，三个 OA 索引（Unpaywall / OpenAlex / S2）一致报 closed，无合法免费副本。
3. **Kish 1965 全书正文** — Internet Archive 唯一可下载件仅含前置页（10 页）；完整扫描件为受限借阅。已归档前置页并在文件名中标 `front-matter-only`，避免被误当全书使用。

## 四、与核实报告的核对结果（3 处主动复核）

- **Laloux 的 arXiv 编号**：核实报告未给编号，用户记忆为 `cond-mat/9810255` — **确认正确**。arXiv API `ti:"Noise dressing of financial correlation matrices"` 唯一命中 `cond-mat/9810255v1`，提交 1998-10-20，`journal_ref` = *Physical Review Letters 83(7), 1467 (1999)*。注意**预印本是 1998 年**，PRL 正式发表是 1999 年。
- **Plank 的 Anthology 编号**：`2022.emnlp-main.731` — **确认正确**，PDF 首页页眉即 pp. 10671–10682，副标题 “On Ground Truth in Data, Modeling and Evaluation” 与核实报告一致。
- **Thakur 两版标题差异**：arXiv v6（2406.12624）与 GEM² 2025 正式版（2025.gem-1.33）**标题字面完全相同**（*Judging the Judges: Evaluating Alignment and Vulnerabilities in LLMs-as-Judges*），两版均为 27 页；差别只在正式版有 Anthology 页眉与 pp. 404–430。区分靠年份与 venue，不靠标题。
- **Pavlick & Kwiatkowski 的 Anthology 编号**：核实报告只给了 TACL 卷页与 DOI，本次补定为 `Q19-1043`（Anthology 页标题逐字匹配）。
- **Lu & Rajapakse 的第一作者名**：OpenAlex 把第一作者显示为 “Weirui Lu” 并挂了 ORCID，但同一记录的 `raw_author_name` 是 “W. Lu”、原始署名邮箱是 `wei.lu@ap.sony.com`，NTU 机构库同人条目署名 “Lu, Wei.” — **OpenAlex 的 display_name 应属消歧错误，正字是 Wei Lu**，写参考文献时按 “Lu, W.”。

## 五、补档（2026-09-11 16:09）：Kim et al. 2025 ICML 正式版

| 项 | 内容 |
|---|---|
| 引文键 | Kim et al. 2025（ICML 2025 正式版） |
| 文件名 | `icml2025-kim-correlated-errors-in-large-language-models.pdf` |
| 来源 URL | `https://raw.githubusercontent.com/mlresearch/v267/main/assets/kim25e/kim25e.pdf`（此即 PMLR 官方 BibTeX 里 `pdf =` 字段登记的地址，也是卷索引页 “Download PDF” 的链接目标；`proceedings.mlr.press/v267/kim25e/kim25e.pdf` 这条路径返回 404 HTML，未采用） |
| 字节数 / 页数 | 5,245,867 / 29 |
| 下载时间 | 2026-09-11 16:09 |
| 状态 | 已获取 |
| 校验 | 首 5 字节 `%PDF-`；`file` = PDF 1.5；pypdf 29 页；首页首行标题 “Correlated Errors in Large Language Models”；**首页含 ICML/PMLR 版式脚注「Proceedings of the 42 nd International Conference on Machine Learning, Vancouver, Canada. PMLR 267, 2025. Copyright 2025 by the author(s).」，且无 arXiv 水印** —— 确认是 PMLR 排版而非 arXiv 排版 |
| 命名依据 | 本目录**无既有 `pmlr-*` 命名先例**；既有 ICML 论文一律是 `icml<year>-<第一作者>-<slug>`（`icml2019-li-…`、`icml2022-akbari-…`、`icml2024-xia-…`），故跟随该形式 |
| 与 arXiv 版并存 | `2506.07962-…pdf`（arXiv v1，29 页，4,893,467 B）保留不动；两份页数相同，靠首页水印 / 脚注区分 |

**核对结果两项：**

1. **起止页确为 30038–30066。** PMLR v267 卷索引条目：`Proceedings of the 42nd International Conference on Machine Learning, PMLR 267:30038-30066`；PMLR 官方 BibTeX（key `pmlr-v267-kim25e`）：`pages = {30038--30066}`。旁证一致：紧邻的上一条 `kim25d` 止于 30037，且 30038 + 29 − 1 = 30066，与 PDF 页数吻合。注意 PDF 内部的版权脚注只写 “PMLR 267, 2025”、**不印页码**，页码只能取自卷索引 / BibTeX。
2. **第一作者署名两处不一致（需裁定）。** PMLR 的**元数据**写全名：卷索引 authors = “Elliot Myunghoon Kim, Avi Garg, Kenny Peng, Nikhil Garg”，官方 BibTeX = `author = {Kim, Elliot Myunghoon and Garg, Avi and Peng, Kenny and Garg, Nikhil}`；但**camera-ready PDF 的作者行只印 “Elliot Kim”**（`Elliot Kim * 1 Avi Garg* 2 Kenny Peng * 1 Nikhil Garg 1`），与 arXiv 版署名一致。即出版方登记 = Elliot Myunghoon Kim、纸面署名 = Elliot Kim。参考文献若跟出版方官方 BibTeX，则 `Kim, E. M.` 成立（现状可保留）；若跟纸面署名，则应改 `Kim, E.`。

