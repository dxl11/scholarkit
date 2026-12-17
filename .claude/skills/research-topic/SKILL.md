---
name: research-topic
description: "Narrows a field into feasible thesis or paper topics and compares scope, materials, and risk. Use when the user asks for 选题, 论文题目, 选题可行性, research topic, or topic selection. Do not use for literature synthesis or data analysis."
---

# Research Topic

## 1. Purpose

把一个研究方向收成少量可以在既定学位、时间和材料条件下推进的题目。本 Skill 比较候选题目，不宣布某个题目已经被文献证明为创新。

## 2. When to Use

- 用户要为本科、硕士、博士或期刊论文确定题目。
- 已有领域，但题目过大、过空，或只是一串听起来完整的标题。
- 需要在几个候选题目之间判断哪一个做得完。

## 3. When Not to Use

- 题目已经确定，只需要写成可检验的问题：使用 `research-question`。
- 要论证文献空白：使用 `research-gap`，并且必须有文献。
- 要写完整开题报告：先完成题目筛选，再使用 `thesis-writing`。

## 4. Required Inputs

必须有学科或专业、学位或论文类型、大致方向。最好还有可用材料、期限、导师限制和已经排除的题目。

缺学科或方向时，只追问这两项。不要先生成一组具体题目来掩盖缺失。

## 5. Workflow

1. 用用户的原话复述条件，并把缺失项标成「待补充」。
2. 把方向拆成 5 到 8 个子议题。每个子议题写研究对象，不写口号。
3. 每个子议题最多产生 2 个题目。写明核心问题、关键概念或变量、最低材料和方法轮廓。
4. 按五列筛选：问题价值、材料是否已经在手、方法是否在作者当前能力内、期限、伦理或准入风险。
5. 分成稳妥型、改进型和探索型。探索型必须写出额外前提，例如新的数据许可。
6. 新颖性一律写成「待文献检索验证」。
7. 推荐不超过 3 个，并说明推荐依据的是可行性还是问题重要性。
8. 指出下一步是 `literature-search` 还是 `research-question`。

## 6. Execution Instructions

先阅读 `prompts/01-topic-selection/undergraduate-thesis-topic-selection/zh-CN.md`、`prompts/01-topic-selection/topic-feasibility-evaluation/zh-CN.md`、`prompts/library/writing/P001.md`、`prompts/library/writing/P002.md`、`prompts/library/writing/P009.md` 和 `prompts/library/writing/P010.md`。英文任务改读同目录的 `en-US.md`。

不把热门、政策口号或技术名词本身当成可做的题目。不假设存在用户未提到的样本、设备、内部数据或批件。本科题目的范围要明显窄于博士题目。

## 7. Quality Control

- 每个推荐题目都有对象、问题和最低材料。
- 没有出现「尚无研究」这种未证实的句子。
- 推荐理由引用的是用户已经拥有的条件。
- 做不完的题目给出了缩小方式，而不是只写「可以考虑」。

## 8. Output Format

1. 条件与缺口。
2. 比较表：题目、问题、对象、最低材料、方法轮廓、可行性、主要风险。
3. 推荐及理由。
4. 应放弃或缩小的题目。
5. 下一步 Skill。

## 9. Limitations

不能代替导师定题，也不能在没有题库时判断学校是否已经有人做过。没有检索结果时，不评价创新性。

## 10. References

- `references/research-methodology/design-selection.md`
- `prompts/CATALOG.md`
- `prompts/library/writing/P001.md`
