---
title: "ModelBorders 新增厂商和跨代候选复查（2026-12-15）"
type: source
created: 2026-12-15
updated: 2026-12-15
tags: [ModelBorders, 开放权重, LLM判官]
sources: [vendor_followup_2026-12-15.json]
---

# ModelBorders 新增厂商和跨代候选复查

在 [[modelborders-open-roster-20261208|12 月 8 日收录]] 的基础上复查八家厂商组织，各取近期 20 个仓库，并归档 17 个候选详情及 41 份模型卡、配置和许可。清单标明完整修订、原文网址和 SHA-256。模型卡描述构成候选证据，部署能力要通过实际服务测试。[资料清单](../../raw/report/modelborders-20261215/vendor_followup_2026-12-15.json)

- IBM Granite 4.1 30B 是通用指令模型。Switch 4.1.1 在其上组合了决策和安全适配器，研究若使用 Switch 应声明聊天模式。[Granite 4.1 模型卡](../../raw/report/modelborders-20261215/review_2026-12-15/ibm-granite--granite-4.1-30b--readme.md)
- NVIDIA Bolt 源自 Google Gemma 4 E2B IT 的后训练。可用于研究后训练如何改变判断。按独立底座统计时应记录与 Google 样本的谱系关系。[Bolt 模型卡](../../raw/report/modelborders-20261215/review_2026-12-15/nvidia--nvidia-nemotron-3.5-bolt-e2b-bf16--readme.md) · [OpenMDW 1.1 原文](../../raw/report/modelborders-20261215/review_2026-12-15/openmdw-1.1--license.txt)
- DeepSeek V4.1 Flash 1214 的仓库权重约 475 GiB。机器已存的 1017 与 0731 对应其他修订。Step 5 Preview BF16 约 1,131.5 GiB。MiniMax M3.1 Flash 使用对商业用途另有限制的社区许可。[DeepSeek 模型卡](../../raw/report/modelborders-20261215/review_2026-12-15/deepseek-ai--deepseek-v4.1-flash-1214--readme.md) · [MiniMax 许可](../../raw/report/modelborders-20261215/review_2026-12-15/minimaxai--minimax-m3.1-flash--license)
- Sage-Evolve-35B 使用 Qwen3.5 MoE 架构，初始检查点仍待查。Cola2 卡片标明是基础模型。跨代候选中，Gemma 3 27B IT 与 MiniCPM4.1 8B 的机器副本均已有登记。[Sage-Evolve 卡片](../../raw/report/modelborders-20261215/review_2026-12-15/internlm--sage-evolve-35b--readme.md) · [Cola2 卡片](../../raw/report/modelborders-20261215/review_2026-12-15/bytedance-seed--cola2--readme.md)

撰写者 Codex · 2026-12-15 17:42
