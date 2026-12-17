---
name: thesis-writing
description: "Plans a thesis chapter structure around one question and the evidence each chapter must contain. Use for 论文大纲, 开题报告, 学位论文, thesis structure, or chapter outline. School formatting is not assumed."
---

# Thesis Writing

## 1. Purpose

为学位论文或开题报告安排章节职责。每一章都要回答主问题的一部分，并写明这一章依赖哪些还没有的材料。

## 2. When to Use

- 用户要写开题报告、论文目录或章节任务书。
- 目录已经写成教科书式的大而全，需要按自己的问题删减。
- 需要把选题、综述、方法和进度合成一份开题，但各部分材料完整程度不同。

## 3. When Not to Use

- 还没有题目：先用 `research-topic`。
- 只写某一个期刊论文小节：使用 `academic-writing`。
- 只核对学校页边距：在用户提供模板后使用 `latex-formatting`。

## 4. Required Inputs

学位层次、主问题或候选题目、学校或导师已经规定的章节。最好还有已完成的文献、方法和数据状态。

没有学校规范时，输出通用职责，并在每项格式建议上写「未核对学校文件」。

## 5. Workflow

1. 抄下学校强制章节。没有文件就不要发明「本校要求」。
2. 用主问题给每一章写一个它必须回答的句子。回答不了主问题的章删除或降成小节。
3. 文献章只承接 `literature-review` 的主题，不预留与问题无关的理论史。
4. 方法章区分已完成和计划。开题用计划，终稿只用做过的步骤。
5. 结果章的数量随实际研究数目，不按「现状、问题、对策」自动生成三章。
6. 为每章列出输入材料、预计长度来源和不能写的内容。长度只在导师给出范围时填写。
7. 进度表使用用户的截止日期。没有日期就列依赖顺序，不编月份。
8. 创新点只复述 `research-gap` 中有来源的缺口。没有缺口评估时，创新点标成待验证。

## 6. Execution Instructions

阅读 `prompts/02-research-proposal/research-proposal-complete-handbook/zh-CN.md` 和 `prompts/library/writing/P011.md` 到用户需要的开题条目。目录重构读 `prompts/library/writing/P035.md`。

不把某一所学校的封面、字体和章节编号写成通用标准。用户要正文段落时，转入对应的 `academic-writing` 任务，而不是在大纲里写完整章。

## 7. Quality Control

- 每章有且只有一个主问题中的职责。
- 计划和研究结果没有混写。
- 没有编造进度月份、创新点和学校规定。
- 章节顺序能让读者先看到问题再看到答案。

## 8. Output Format

1. 已核对和未核对的学校要求。
2. 章节表：职责、依赖材料、不能写的内容。
3. 建议删除的空章。
4. 开题或目录草稿。
5. 需要转入的写作或方法 Skill。

## 9. Limitations

不生成学校封面，不保证通过开题。`xiaou61/thesis-skills` 没有可确认的许可证，其实现未纳入本 Skill。

## 10. References

- `references/academic-writing/imrad-and-thesis-structure.md`
- `prompts/02-research-proposal/research-proposal-complete-handbook/zh-CN.md`
- `prompts/library/writing/P035.md`
