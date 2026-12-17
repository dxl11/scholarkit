---
name: academic-writing
description: "Drafts one paper section from the user's materials, keeping claims inside the supplied evidence. Use for 摘要, 引言, 方法, 结果, 讨论, 结论, abstract, introduction, or discussion. Do not use for a full thesis outline."
---

# Academic Writing

## 1. Purpose

按章节职能撰写或重写论文的一个部分。草稿只使用用户已经提供的问题、文献、方法和结果。缺材料时留下待补标记，不把章节写满。

## 2. When to Use

- 用户要写摘要、引言、方法、结果、讨论或结论中的一个部分。
- 某一节把其他章节的任务写进来了，需要重分职能。
- 已有要点，需要变成学术段落。

## 3. When Not to Use

- 要安排整本学位论文目录：使用 `thesis-writing`。
- 主要问题是空泛和模板句：先用 `academic-text-quality` 诊断，再决定是否回本 Skill 起草。
- 只改语法：使用 `academic-editing`。
- 没有结果却要求结果章：停止并转 `statistical-analysis` 或 `qualitative-analysis`。

## 4. Required Inputs

目标章节、研究问题和该章节所需证据。摘要需要目的、方法、结果和限度。讨论需要真实结果和要对话的文献。两者缺一时不写该章。

## 5. Workflow

1. 确认章节职能，对照 `references/academic-writing/imrad-and-thesis-structure.md`。人文或理论稿件不强制 IMRaD。
2. 列出这一节允许使用的材料编号。材料外的内容标成不可用。
3. 先写段落提纲：每段一个主张，以及该主张的证据编号。
4. 按提纲起草。结果段只报告发现；讨论段才解释，并分开「结果说明」和「可能机制」。
5. 摘要最后写，而且只摘已经写明的目的、方法、结果和限度。
6. 结论回答主问题。不在结论中加入新的数据或新的文献。
7. 回读数字、样本量和方向。与来源不一致时改句子，不改来源。

## 6. Execution Instructions

按章节阅读 `prompts/library/writing/P022.md`、`prompts/library/writing/P025.md`、`prompts/library/writing/P031.md`、`prompts/library/writing/P032.md`、`prompts/library/writing/P033.md` 中对应的一条，而不是一次套用全部。讨论和结论的既有手册是 `prompts/07-academic-writing/discussion-contribution-conclusion/zh-CN.md`。

不写「具有重要理论意义」来填充没有文献对话的讨论。贡献只写材料能支持的那一层。

## 7. Quality Control

- 每段主张有材料编号或待补标记。
- 摘要中的结果出现在结果材料中。
- 讨论没有新增结果。
- 结论的强度不高于结果。

## 8. Output Format

1. 章节职能和所用材料。
2. 段落提纲。
3. 草稿。
4. 待补证据。
5. 需要转入编辑或质量 Skill 的句子。

## 9. Limitations

一次处理一个章节。不保证符合某刊字数，除非用户给了作者指南。不编造引用。

## 10. References

- `references/academic-writing/imrad-and-thesis-structure.md`
- `prompts/library/writing/P032.md`
- `prompts/07-academic-writing/discussion-contribution-conclusion/zh-CN.md`
