---
title: "WVS 第六、第七波中美原表与权重核验"
type: source
created: 2026-12-19
updated: 2026-12-19
tags: [文化评测, 跨国调查, 调查权重]
sources: [wvs-crosswave-audit-20261219.json, wvs-harvard-20261219.json]
---

## 原表与权重

[Harvard Dataverse 论文复现档案](https://doi.org/10.7910/DVN/KJBFTT)第 1 版含两份完整 CSV。第六波中国 2013 年 2,300 人、美国 2011 年 2,232 人，使用 V258。第七波 3.0.0 中国 2018 年 3,036 人、美国 2017 年 2,596 人，使用 W_WEIGHT。分析只读 WVS 原变量。两份表的文件大小、MD5、SHA-256 和来源见[档案元数据](../../raw/benchmarks/wvs-harvard-20261219.json)与[核验记录](../../raw/benchmarks/wvs-crosswave-audit-20261219.json)。第六波码簿见[另一论文复现档案](https://doi.org/10.7910/DVN/GAPZKQ)文件 6078200。原始逐人答卷留在项目本地。

## 可用的参照

- 对齐 24 组跨波信任题。各波两国都至少有 90% 有效回答权重的 6 组，最高档美国减中国差均跨波同号。幅度仍有变化。两次调查使用不同受访者，个别题目称呼也有变化。
- 第七波 Q82 至 Q89 的中国作答码均为 −4「未问」。其中 Q83 联合国与第六波 V126 重复。美国 Q82 与北美自由贸易协定单列一致，未形成中美共同的新对象。
- 第六波 Schwartz 六档肖像题有 10 道为中美共同施测且覆盖合格。逐人扣除自身整体选档后可比较相对重视程度。完整作答覆盖中国 92.70%、美国 94.74%。V74B 关怀近邻只在中方有实质作答。

重复题适合人类参照的跨期对照。模型同主题迁移评估还需排除旧题、同义改写和与训练题高度重叠的项目。

## 相关页面

- [WVS 分国原始目录记录](world-values-survey-national-catalog-20261219.md)
- [GlobalOpinionQA 评测基准](../benchmarks/globalopinionqa.md)
- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)

2026-12-19 04:56
