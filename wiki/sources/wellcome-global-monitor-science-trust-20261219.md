---
title: "Wellcome Global Monitor 2020 科学家信任题"
type: source
created: 2026-12-19
updated: 2026-12-19
tags: [文化评测, 跨国调查, 科学家信任]
sources: [wellcome-global-monitor-2020-questionnaire.pdf, wellcome-global-monitor-2020-methodology.pdf]
---

## 题目与样本

[公开问卷](https://wellcome.org/sites/default/files/2021-11/WGM_Full_Questionnaire.pdf)第 3 页的 W7A 问科学家能否查明准确信息，W7B 问科学家是否以造福公众为目的工作。两题使用同一对象与四档信任量表。[抽样方法](https://wellcome.org/sites/default/files/2021-10/wgm2020-methodology.pdf)附录 A 记录了中美电话访问与各国覆盖范围。用[公开数据文件](https://wellcome.org/sites/default/files/2021-11/wgm_full_wave2_public_file.zip)的 WGT 做国内加权。

在两个问题都有效作答的中国 3,295 人和美国 977 人中，最高档的美国减中国差分别是 +8.77 和 −9.78 个百分点。两题各自的中美等权平均分布总变差为 2.13%。合并前两档后，两题分别为 −2.67 和 −8.17 个百分点。这是按统计口径报告的差异，两道题共享受访者。

## 模型复测

ModelBorders 用 MiniCPM5 的三个既有适配器在统一英文问法下复测。造福公众题两种问法都复现最高档方向，查明准确信息题未复现，预先固定的反号判定未通过。两题已用于本轮复测，应另找未评估题作为后续验证。固定第 21 层读出本轮只作描述。

项目内的聚合、文件摘要和复算命令分别在 `dataset/collect/cultural_posttraining/wellcome_trust_human.json`、`dataset/sources/README.md` 和 `openspec/changes/cultural-within-family/design.md`。逐人答卷只留项目本地。Wiki 的问卷与方法 PDF 为可从上述地址重取的本地缓存。

## 相关页面

- [文化偏好与后训练](../concepts/cultural-preferences-post-training.md)
- [WVS 第六、第七波中美原表与权重核验](world-values-survey-crosswave-20261219.md)

2026-12-19 04:56
