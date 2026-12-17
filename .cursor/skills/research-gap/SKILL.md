---
name: research-gap
description: "Identifies a research gap only from supplied papers or reading notes, and classifies the missing evidence. Use for 研究空白, 缺口, research gap, or what remains unstudied. Do not use when no sources are available."
---

# Research Gap

## 1. Purpose

根据用户已经提供的文献，判断所谓空白属于证据、对象、情境、方法还是理论。没有来源的空白主张会被退回，而不是被写得更流畅。

## 2. When to Use

- 用户给出论文、笔记或综述段落，要求找出可辩护的缺口。
- 引言需要把「不足」改写成有出处的缺口。
- 选题之后需要检查创新说法是否越出了已读文献。

## 3. When Not to Use

- 还没有文献：先用 `literature-search` 和 `literature-reading`。不要在本 Skill 里编文献。
- 只是把题目写窄：使用 `research-topic`。
- 要做正式的系统综述流程：使用 `systematic-review`。

## 4. Required Inputs

至少 5 篇由用户提供的文献，或一份带有篇名和发现的阅读表。每条缺口都要能指回这些材料。

只有主题、没有篇名时，停止并列出需要用户补充的书目字段。

## 5. Workflow

1. 为每篇材料登记：篇名、年份、对象、情境、方法、主要发现、作者自己写出的限度。缺字段就标「笔记未提供」。
2. 只从这些登记中寻找缺口。缺口类型限于：结果互相冲突、重要对象未被纳入、情境不同、方法看不到该问题、概念定义不可比。
3. 每条缺口写两列证据：哪些文献覆盖了相邻问题，哪些文献没有覆盖用户提出的这一点。
4. 拒绝「首次」「尚无研究」等句子，除非用户提供了相应检索日志。即使有日志，也写成「在已检索范围内未看到」，不写成全世界没有。
5. 按「证据是否直接、作者是否有条件补上」排序，只保留前 3 条。
6. 把保留的缺口改写成 `research-question` 可以接手的问题。不在这里展开研究设计。

## 6. Execution Instructions

阅读 `prompts/library/writing/P004.md` 和 `prompts/04-literature-review/critical-review-and-hypothesis/zh-CN.md`。材料不足时只输出缺口证据表的空列，不把空列写成结论。

不使用训练记忆中的论文来填补用户没给的文献。记忆中的论文即使用户后来确认，也要先标成「待用户核对书目」。

## 7. Quality Control

- 每条缺口至少对应一条已提供来源。
- 冲突型缺口引用了双方发现，而不是只说「存在争议」。
- 没有把方法不同说成前人错误。
- 最终问题没有超出所标缺口。

## 8. Output Format

1. 来源登记表。
2. 缺口表：类型、已覆盖内容、未覆盖内容、依据篇名、是否可做。
3. 被拒绝的过强说法。
4. 可交给 `research-question` 的问题草稿。

## 9. Limitations

不进行数据库检索，不计算系统综述的命中数。来源只有二手引用时，缺口只能写成「转引未核对」。

## 10. References

- `references/literature-review/narrative-vs-systematic.md`
- `prompts/library/writing/P004.md`
- `prompts/04-literature-review/critical-review-and-hypothesis/zh-CN.md`
