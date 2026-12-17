---
name: literature-review
description: "Writes a thematic or critical literature review from a supplied evidence matrix. Use for 文献综述, 国内外研究现状, literature review, or synthesis. Do not use to fabricate papers or search results."
---

# Literature Review

## 1. Purpose

用已经读过的文献写成按问题组织的综述。段落综合的是主题、方法和分歧，不是按篇名顺序各写一段摘要。

## 2. When to Use

- 用户提供了阅读矩阵、笔记或多篇论文，要写文献章或研究现状。
- 已有综述草稿，但是一篇篇罗列。
- 需要从文献过渡到自己的研究问题。

## 3. When Not to Use

- 没有可追溯来源：停止，退回 `literature-reading` 或 `literature-search`。
- 任务是系统综述的筛选流程图：使用 `systematic-review`。
- 只改语言：使用 `academic-editing`。论证空洞则使用 `academic-text-quality`。

## 4. Required Inputs

阅读矩阵或等价笔记，以及综述要服务的研究问题。最好还有字数、章节功能和引用格式。没有矩阵时，可以先帮用户设计矩阵，但不写成成品综述。

## 5. Workflow

1. 确认综述类型：叙事、批判或范围。不把叙事综述叫系统综述。判断标准见 `references/literature-review/narrative-vs-systematic.md`。
2. 选择组织方式：主题、方法或时间。只有当时间顺序本身改变了问题，才用时间组织。
3. 每个主题写三层：这一组文献共同说明什么、它们在何处不同、差异可能来自对象还是方法。
4. 每个实质性句子带上来源编号，编号只指向用户矩阵中的文献。
5. 单独写「这些文献没有回答什么」。没有检索日志时，限制在已读文献之内。
6. 最后一段只过渡到用户的问题，不提前报告用户自己尚未做出的结果。
7. 若草稿是逐篇罗列，重组段落，不简单删字。

## 6. Execution Instructions

阅读 `prompts/04-literature-review/critical-review-and-hypothesis/zh-CN.md`、`prompts/library/writing/P015.md` 和 `prompts/library/writing/P027.md`。文本质量问题再读 `prompts/CATALOG.md` 中文献类质量指令。

不新增矩阵之外的论文。需要某篇经典文献而用户没给时，写成待补书目，不写作者和年份。

## 7. Quality Control

- 没有「研究表明」后面却没有具体来源。
- 同一段落的文献确实在讨论同一主题。
- 分歧没有被平均成一个虚假共识。
- 结尾问题与 `research-question` 的主问题一致；若还没有主问题，标出而不是另起一个。

## 8. Output Format

1. 综述类型和组织方式。
2. 主题大纲。
3. 综述正文，句末保留来源编号。
4. 已读范围内尚未回答的问题。
5. 待补文献。

## 9. Limitations

不声称检索穷尽，不做元分析合并。引用格式只在用户指定 APA、IEEE 或 Vancouver 之一时处理，规则见 `references/citation-standards/apa-ieee-vancouver.md`。

## 10. References

- `references/literature-review/narrative-vs-systematic.md`
- `prompts/library/writing/P027.md`
- `prompts/04-literature-review/critical-review-and-hypothesis/zh-CN.md`
