---
title: "Unicode CLDR"
type: entity
entity_type: dataset
created: 2026-12-21
updated: 2026-12-21
tags: [Unicode, CLDR, 本地化]
sources: [cldr-49-0-0.md]
---

# Unicode CLDR

2026-12-21 13:51

## 数据对象

Common Locale Data Repository 为软件的本地化提供结构化数据。涉及国家或地区的键、语言地区组合以及格式用途各自有覆盖范围。[49.0.0 同版记录](../sources/cldr-49-0-0.md)保留五项地区级默认值，另列小数分隔符的语言数据。

## 适用边界

全球默认键 001、地区项和语言地区例外须分开读取。以加拿大为例，地区首选 12 小时，fr-CA 单列 24 小时。英语加拿大和法语加拿大还分别使用小数点和逗号。用户设置、替代格式和设备实现也可能改变实际显示。

## 相关页面

- [五项地区默认值的同版参照](../sources/cldr-49-0-0.md)
- [同码地区的比较](../concepts/locale-defaults.md)
