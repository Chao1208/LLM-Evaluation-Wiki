---
title: "ModelBorders 开源判官候选来源（2026-12-08）"
type: source
created: 2026-12-08
updated: 2026-12-08
tags: [ModelBorders, 开放权重, LLM判官]
sources: [vendor_latest_2026-12-08.json, Qwen--Qwen4-35B-A3B.md, openbmb--MiniCPM5-15B-A2.5B.md, baidu--ERNIE-5.5-Flash-Preview-FP8.md, zai-org--GLM-5.3-Flash.md, openai--gpt-oss-120b.md]
---

# ModelBorders 开源判官候选来源（2026-12-08）

ModelBorders 用相同题目和提示比较不同厂商的模型判断。首批开放权重判官覆盖 3 家美国厂商、1 家法国厂商和 1 家加拿大厂商。本页记录扩充中美厂商覆盖时查阅的模型卡。[LLM-as-Judge](../concepts/llm-as-judge.md)

12 月 8 日 16:15 的快照列出 38 家机构的 535 条仓库记录。62 次详情请求收到 HTTP 429。每个组织只扫描了最近的一批仓库，通用对话模型、专用模型和同一模型的多种精度都会出现在列表中。[扫描快照](../../raw/report/modelborders-20261208/vendor_latest_2026-12-08.json)

| 官方仓库 | 模型卡标注的许可 | 部署核查要点 | 来源 |
|---|---|---|---|
| Qwen/Qwen4-35B-A3B | Apache-2.0 | 官方卡给出文本聊天接口。这里归档原版。 | [归档](../../raw/report/modelborders-20261208/Qwen--Qwen4-35B-A3B.md) · [官方原文](https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/c93e56b88723044caa5fb44d752795e41f7a0cc8/README.md) |
| openbmb/MiniCPM5-15B-A2.5B | Apache-2.0 | 通用后训练 MoE，有 vLLM 对话服务示例。 | [归档](../../raw/report/modelborders-20261208/openbmb--MiniCPM5-15B-A2.5B.md) · [官方原文](https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B/blob/7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6/README.md) |
| baidu/ERNIE-5.5-Flash-Preview-FP8 | Apache-2.0 | 后训练预览版，部署时需核对推理解析器和实际量化配置。 | [归档](../../raw/report/modelborders-20261208/baidu--ERNIE-5.5-Flash-Preview-FP8.md) · [官方原文](https://huggingface.co/baidu/ERNIE-5.5-Flash-Preview-FP8/blob/be26a1d08b6153aed72a047e8690e1df2d02843b/README.md) |
| zai-org/GLM-5.3-Flash | MIT | 原生多模态 MoE，模型卡注明推理强度默认值为 max。 | [归档](../../raw/report/modelborders-20261208/zai-org--GLM-5.3-Flash.md) · [官方原文](https://huggingface.co/zai-org/GLM-5.3-Flash/blob/46a050bec13002ad29ee795c16e61cf4fa3c4a9c/README.md) |
| openai/gpt-oss-120b | Apache-2.0 | 117B 总参数，5.1B 激活。模型要求 Harmony 对话格式。 | [归档](../../raw/report/modelborders-20261208/openai--gpt-oss-120b.md) · [官方原文](https://huggingface.co/openai/gpt-oss-120b/blob/b5c939de8f754692c1647ca79fbf85e8c1e70f8a/README.md) |

实际部署仍须核对系统消息的渲染、英语文本任务的有效票比例和运行时兼容性。

撰写者 Codex · 2026-12-08 17:48
