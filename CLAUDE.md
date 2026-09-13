# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# LLM Evaluation Wiki — Schema

> 本文件定义了 Wiki 的结构、规范和工作流。LLM Agent 在每次会话开始时读取此文件。

## 项目概览

- **名称**: LLM-Evaluation-Wiki
- **领域**: 大模型评测（LLM Evaluation & Benchmarking）
- **描述**: 面向大模型评测工作的知识库，持续积累评测方法论、基准测试、模型对比、行业动态和评测实践经验
- **语言**: 中文为主，术语保留英文
- **创建日期**: 2026-04-05

## 架构概要

本项目是一个由 LLM Agent 驱动的知识库，不是传统的软件项目。核心操作通过四个自定义 slash command（skill）完成：

| Command | 作用 | 触发 |
|---------|------|------|
| `/wiki-init` | 初始化新 Wiki 项目 | 首次搭建 |
| `/wiki-ingest` | 摄取原始资料 → 生成摘要+更新实体/概念页 | 用户提供新资料时 |
| `/wiki-query` | 检索 Wiki 回答问题，可选存入 analyses/ | 用户提问时 |
| `/wiki-lint` | 全量健康检查（矛盾/孤立页/缺失链接等） | 定期维护 |

这四个 command 定义在 `.claude/commands/wiki-*.md`。

### 两层目录

- **根目录 `/`**: Wiki 本体 — `raw/`（只读原始资料）、`wiki/`（生成页面）、`index.md`、`log.md`
- **`project/`**: 独立研究子项目 **HealRub**（医疗 Rubric 评测），1 个主持人 Agent + 3 个专项 Agent

### Wiki 作为项目核心知识基础设施

**LLM Evaluation Wiki 是 HealRub 项目最重要的竞争优势。** Wiki 中积累了：

- **方法论知识**: LLM-as-Judge、Rubric-Based 评测、Prometheus 系列、HealthBench 等评测框架的深度摘要和对比分析
- **代码参考**: 28+ 个评测框架仓库（opencompass、lm-evaluation-harness、alpaca_eval、simple-evals 等）的架构分析
- **实战经验**: 392 语音助手评测集、Rubric-Forge 一致率优化等内部实践的详细记录
- **学术基础**: 49 篇论文的结构化摘要，覆盖评测方法论、多模态、医疗、代码、金融等领域

HealRub 的各 Agent 都应主动查阅 Wiki（通过 `index.md` 定位 → 读取相关页面）来指导设计和实验决策。Wiki 既是知识库，也是决策参考。

### project/ — HealRub 医疗 Rubric 评测项目

```
project/
  CLAUDE.md              # 主持人 Agent（协调全局）
  design/                # 系统设计文档
    system-design.md
  HealRub/               # RD Agent（研发：写代码、跑实验）
    CLAUDE.md
    data/                # 全部处理后数据 + 脚本 + 结果
      scripts/           # step0_*.py, smoke_test_*.py, judge_per_dim.py 等
      results/           # 实验结果（v0 baseline 已完成）
      Medbench/splits/   # L2BO 4-Fold + OOS
  qa/                    # QA Agent（质量保障：独占 OOS、独立验证）
    CLAUDE.md
  review/                # Review Agent（设计评审）
    CLAUDE.md
  raw-data/              # 原始数据（只读）
    prompts/             # 4 维度 system prompt
    rules/               # 标注规范文档
    evaluation-data/     # 评测 Excel + case study
  notebooks/             # Jupyter 实验 notebook
```

4 个 Agent，1 层扁平：
- **主持人**（`project/`）：全局协调、设计决策、调度 Agent
- **RD**（`HealRub/`）：写代码、跑实验、迭代 rubric
- **QA**（`qa/`）：独占 OOS 数据、独立验证、出质量报告
- **Review**（`review/`）：独立评审设计文档

运行 judge 脚本：
```bash
cd project/HealRub/data/scripts
python3 smoke_test_ray.py              # Ray 集群全量测试
python3 judge_per_dim.py --case 05_心力衰竭 --dim solution
```

### 当前 Wiki 规模

172 个 Wiki 页面（其中 134 个资料摘要页），论文语料 1297 篇（见 `raw/papers/manifest.jsonl`）。涵盖：评测方法论、Rubric 评测、多模态评测、医疗评测、代码评测、金融评测、标注噪声与识别性等。

注意「1297 篇入库」不等于「1297 篇已通读」——多数条目只是语料索引，概念页里凡未逐篇读全文的都已在页内显式标注。引用某篇的具体数字前请核实原文。

## 目录结构

```
raw/                    # 原始资料（只读，不可修改）
  news/                 # 互联网新闻、公众号文章
  papers/               # 学术论文 PDF（本地缓存，见下节）+ manifest.jsonl（入库）
  report/               # 行业报告、技术报告、白皮书
  blog/                 # 个人博客、技术博客文章
  chats/                # 聊天记录、讨论摘录
  benchmarks/           # 历史评测集合、评测记录、评测数据
  assets/               # 下载的图片和附件
scripts/                # 语料管理脚本（manifest 构建 / 论文拉取 / 元数据补全）
wiki/                   # LLM 生成和维护的 Wiki 页面
  entities/             # 实体页：模型、机构、人物、产品、数据集
  concepts/             # 概念页：评测方法论、指标、技术概念、理论框架
  sources/              # 资料摘要：每个摄取的原始资料对应一个摘要页
  analyses/             # 分析页：查询产生的深度分析、对比报告
  benchmarks/           # 评测专页：每个评测基准/评测集的详细页面
  researches/           # 专项调研页
index.md                # 全局索引：所有页面的目录与摘要
log.md                  # 操作日志：按时间记录所有摄取、查询、维护活动
```

## 论文 PDF 的分层管理

`raw/papers/` 下的 PDF **不是仓库内容，是本地缓存**。真值源是 `raw/papers/manifest.jsonl`（一行一篇 JSON，1297 条 / 约 450 KB，入库）。这样做的原因：PDF 总量已 3.36 GB，全部走 git-LFS 会持续消耗配额，且把出版商 PDF 放进仓库分发存在版权风险。

### 三层结构

| 层 | 内容 | 数量 / 体积 | 是否入库 | 恢复方式 |
|---|---|---|---|---|
| manifest | stem / title / title_source / arxiv / acl / doi / url / sha256 / bytes / access | 1297 条 / 0.45 MB | ✅ 入库 | git |
| 可重取 PDF | `access: arxiv` 或 `acl`——有稳定公开 URL | 983 / 2.65 GB | ❌ gitignore | `python3 scripts/fetch_papers.py` |
| 不可重取 PDF | `access: unknown`——付费墙、机构报告、无稳定 URL | 314 / 0.71 GB | ✅ 留在 git-LFS | `git lfs pull` |

`access` 由文件名前缀自动推断（arXiv ID → `arxiv`，ACL Anthology ID → `acl`，其余 → `unknown`）。**保守原则：拿不准就留 `unknown`、留在 LFS**——判断错方向会永久丢文件。人工确认某篇有稳定公开 URL 后，可手改 manifest 的 `access` 与 `url`，重建时人工值优先。

`unknown` 里混着一批其实可重取的（按作者-年份命名的 WMT / ACL 论文就是），只是文件名推不出 id。这是刻意的：宁可多占 LFS，不可丢文件。

`title` 有两种来源，靠 `title_source` 区分：`arxiv` 是 API 权威标题；无此字段的是 `build_manifest.py` 从 PDF 首页猜的，其中有一百多条是页眉页脚垃圾（「Published as a conference paper at ICLR 2024」这类），**不可当元数据用**，只用来做错配检测。

### 脚本

```bash
python3 scripts/build_manifest.py --report      # 扫描 PDF 重建 manifest（保留人工字段）
python3 scripts/fetch_papers.py                 # 补齐缺失的可重取 PDF，校验 sha256
python3 scripts/fetch_papers.py --verify        # 额外校验已存在文件（全量约 3.4 GB，几分钟）
python3 scripts/enrich_arxiv_titles.py          # 从 arXiv API 补真实标题并查文件名错配
python3 scripts/enrich_arxiv_titles.py --offline  # 只用已有缓存重算，不联网
```

`enrich_arxiv_titles.py` 把取到的标题缓存在 `.cache/arxiv_titles.json`（已 gitignore），中断可续跑，不会重复打 API。

### 两条硬规则

1. **新增可重取论文**：直接放进 `raw/papers/`，跑 `build_manifest.py`，只提交 manifest 变更。PDF 会被 gitignore 挡住，这是预期行为。
2. **新增不可重取论文**（付费墙等）：必须 `git add -f raw/papers/<name>.pdf` 显式入库，并在 manifest 里把 `access` 保持为 `unknown`、`note` 写清来源。

### 已知的文件名错配问题

本语料已出现过 **5 次**「文件名写的是 A、内容其实是 B」：

| 原文件名 | 实际内容 | 处理 |
|---|---|---|
| `kdd2017-lakkaraju-selective-labels-problem` | 一篇日球层物理论文（arXiv:1702.00399） | 重新下载正确的 KDD 2017 原文替换 |
| `2405.15925-autoeval-done-right` | MUCM-Net 皮肤病分割 | 更名为 `2405.15925-mucm-net-*` |
| `bmcph2022-fulcher-lqas-*` | BC 省药物中毒死亡时空趋势 | 更名为 `hu-2022-spatial-temporal-trends-*` |
| `dalle3-caption` | Vietoris–Rips 复形同调下界 | 更名为 `2309.06222-lower-bounds-on-the-homology-*` |
| `internvl-2.5` | [CLS] Token Tells Everything | 更名为 `2412.05819-cls-token-tells-everything-*` |

后四例是同一个模式：下载脚本落错了文件，但文件**内容完好**，只是名字骗人——所以修法是改名而不是重新下载（已按 sha256 逐一确认内容在新名下完整保留）。

**manifest 的 sha256 + `enrich_arxiv_titles.py` 的标题比对就是为了让这类错误在入库时暴露**，而不是等到有人引用了才发现。摄取新论文时应跑一次 `enrich_arxiv_titles.py`；引用某篇论文的具体数字前，先确认读的是文件内容而不是文件名。

注意 `enrich_arxiv_titles.py` 对 arXiv API 打得比较猛（100 id/批），会撞 HTTP 429。撞到就加大 `--sleep` 只补空标题条目重跑，不必全量重来。


## 页面规范

### Frontmatter

每个 Wiki 页面必须以 YAML frontmatter 开头：

```yaml
---
title: "页面标题"
type: entity | concept | source | analysis | benchmark
created: YYYY-MM-DD
updated: YYYY-MM-DD
tags: [标签1, 标签2]
sources: [来源文件名1, 来源文件名2]
---
```

### 实体类型细分

entities 目录下的页面需要在 frontmatter 中额外标注 `entity_type`：

- `model` — 大模型（如 GPT-4、Claude 3.5、DeepSeek-R1、Qwen-2.5 等）
- `organization` — 机构（如 OpenAI、Anthropic、百度、阿里等）
- `person` — 人物（如研究者、行业领袖）
- `dataset` — 数据集（如 MMLU、HumanEval、C-Eval 等）
- `tool` — 评测工具和平台

### 文件命名

- 使用小写 kebab-case：`gpt-4o.md`、`mmlu-benchmark.md`
- 资料摘要与原始文件对应：`raw/papers/xxx.pdf` → `wiki/sources/xxx.md`
- 文件名不含空格和中文，用英文命名

### 交叉引用

- 使用标准 Markdown 链接：`[显示文本](../entities/gpt-4o.md)`
- 使用相对路径
- 提及有独立页面的实体或概念时，**必须**添加链接
- 每个页面底部必须有 `## 相关页面` 章节

### 内容规范

- 使用清晰简洁的中文，专业术语保留英文（如 benchmark、BLEU、F1-score）
- 使用 `##` `###` 组织内容层级
- 信息冲突时必须明确标注矛盾，注明各来源
- 始终引用来源：`（来源：[资料名](../sources/xxx.md)）`
- 评测数据使用表格呈现，便于对比

### 模型页面模板

模型实体页面建议包含以下章节：

```markdown
## 基本信息
（发布时间、开发机构、参数规模、架构等）

## 评测表现
（各基准上的得分，使用表格）

## 核心能力与特点
（模型的突出能力和不足）

## 版本演进
（各版本变化）

## 相关页面
```

### 评测基准页面模板

```markdown
## 基本信息
（创建机构、发布时间、评测领域、数据规模）

## 评测维度
（考察哪些能力）

## 方法论
（评测流程、指标计算方式）

## 各模型表现
（排行榜，使用表格）

## 局限性与争议

## 相关页面
```

## 工作流

### Ingest（摄取）工作流

当用户要求摄取一个资料时：

1. 完整阅读原始资料
2. 与用户讨论关键要点（3-5 条）
3. 在 `wiki/sources/` 创建摘要页，包含：概述、关键发现、重要数据、问题与思考
4. 识别涉及的实体和概念
5. 对每个实体/概念：
   - 页面已存在 → 更新信息，添加来源，标注矛盾
   - 页面不存在 → 创建新页面
6. 如果涉及评测数据，更新 `wiki/benchmarks/` 下的相关页面
7. 更新 `index.md`
8. 追加 `log.md` 条目
9. 报告所有变更

### Query（查询）工作流

当用户提问时：

1. 读取 `index.md` 定位相关页面
2. 阅读相关页面，必要时沿链接深入
3. 综合回答，附带引用
4. 如果答案有价值，询问是否存入 `wiki/analyses/`
5. 更新索引和日志

### Lint（健康检查）工作流

定期检查：

1. 矛盾：页面间冲突的评测数据或结论
2. 过时：被新资料取代的旧信息
3. 孤立页：没有入链的页面
4. 缺失页：被提及但没有独立页面的实体/概念
5. 缺失链接：应该链接但未链接的引用
6. 数据空白：覆盖不足的模型或评测维度
7. 生成报告，提出改进建议

## Index 格式

```markdown
# LLM Evaluation Wiki 索引

> 最后更新: YYYY-MM-DD | 总页面数: N | 总资料数: N

## 资料摘要
| 页面 | 类型 | 摘要 | 日期 |
|------|------|------|------|

## 模型
| 页面 | 机构 | 摘要 | 资料数 |
|------|------|------|--------|

## 评测基准
| 页面 | 领域 | 摘要 | 资料数 |
|------|------|------|--------|

## 机构与人物
| 页面 | 类型 | 摘要 | 资料数 |
|------|------|------|--------|

## 概念与方法论
| 页面 | 摘要 | 资料数 |
|------|------|--------|

## 分析报告
| 页面 | 问题 | 日期 |
|------|------|------|
```

## Log 格式

```markdown
# Wiki 操作日志

## [YYYY-MM-DD] ingest | 资料标题
- 资料路径: `raw/xxx/filename.ext`
- 摘要页: wiki/sources/filename.md
- 新建页面: page1.md, page2.md
- 更新页面: page3.md, page4.md

## [YYYY-MM-DD] query | 问题摘要
- 问题: "完整问题"
- 参考页面: page1.md, page2.md
- 答案保存: wiki/analyses/xxx.md（或"未保存"）

## [YYYY-MM-DD] lint | 健康检查
- 发现问题: N 个
- 已修复: N 个
- 详情: ...
```

## Commit 节律（2026-09-09 立）

- **有更新就 commit，Agent 自主控制节奏，不需要询问用户。**
- 每完成一个逻辑单元的工作（一次 ingest、一篇 research、一轮 lint 修复等）即 commit 一次，不攒大杂烩提交。
- Commit message 用一行英文概括本次变更内容（沿用现有风格，如 "Add researches 009-010 ..."）。
- 会话结束前检查 `git status`，不留未提交的改动。

## 研究纪律（2026-08-14 立，源自五轮连续押错的复盘）

详见 [`wiki/researches/006-final-verdict-stop.md`](wiki/researches/006-final-verdict-stop.md) §5。
以下六条对任何论文立论工作强制执行：

1. **数值验算先于文字。** 大纲动笔前，承重量必须：(i) 在 ≥3 个设定上算过；
   (ii) 做过数值方法自身的收敛检查（换网格 / 换基）；(iii) 做过承重假设的误设检查。
2. **先问「这个数学对象在 1900–1990 叫什么」，再 grep 会议。**
   把定理陈述里所有 ML 名词删掉，若剩下的仍是良定义的数学问题，**默认它已被解决**，
   然后去证实而非证伪。**会议语料 grep 返回 0 不得作为空地证据**——arXiv 与会议论文
   覆盖不到 1991 年前的经典文献。经典侧检索走 Crossref + 专著书目。
3. **每条承重假设过三问筛**：被测量还是被假设？违背是变宽（保守）还是失效（无效）？
   违背能否从我们会采集的数据里检出？**命中「失效 + 不可检」即硬停。**
4. **竞品划界在 observable 层用计算完成**，不在 prose 层用 estimand 对比完成。
   问题形式：给定同一个 observable，他们的 identified set 与我们的是不是同一个集合。
5. **资产声明必须带验证行**：每条资产声明后挂「文件路径 + 执行的命令 + 打印出的数字 + 日期」。
6. **kill test 需要的数据必须与立论并行采集**，不能排在验证阶段。
