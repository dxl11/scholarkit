---
name: response-to-reviewers
description: "Prepares a point-by-point response from the actual reviewer comments and drafts a cover letter from real contributions. Use for 审稿意见, 回复信, cover letter, or response to reviewers. Do not invent completed experiments."
---

# Response to Reviewers

## 1. Purpose

把真实的审稿意见变成逐条回复，并区分已经修改、尚未修改和无法完成的事项。封面信只概括稿件中已经存在的贡献。

## 2. When to Use

- 用户粘贴了审稿人或导师的意见。
- 需要规划修改，但还没开始改稿。
- 需要根据现有稿件写投稿信。

## 3. When Not to Use

- 没有意见，只想预审稿件：使用 `manuscript-review`。
- 要选择期刊：只在用户给出候选刊和作者指南时，按 `references/journal-guidelines/submission-checklist.md` 做匹配，不估计录用率。
- 要求编造补实验已经完成：拒绝。

## 4. Required Inputs

逐条意见的原文。回复已修改的稿件时，还需要修改后文本或差异说明。封面信需要题目、投稿期刊和稿件中的主要结果。

意见是转述而不是原文时，先标明可能丢失语气和范围。

## 5. Workflow

1. 给每条意见编号，保留审稿人原句。合并只有在两条要求同一修改时进行，并说明合并。
2. 判断类型：事实错误、方法、结果解释、文献、格式或超出本研究的新实验。
3. 能用现有材料修改的，写出拟修改位置和修改动作。位置用章节或原句，不用假页码。
4. 需要新数据、新实验或新文献才能回答的，状态写成「未完成」。不写成「我们已经补充」。
5. 不同意意见时，写出依据来自稿件哪一节。不同意不是辩解模板。
6. 封面信只含问题、做法、主要发现和投稿类型。不写夸大的首创，除非 `research-gap` 已有检索范围内的证据。
7. 期刊格式要求未提供时，投稿信不声称已符合该刊。

## 6. Execution Instructions

阅读 `prompts/library/writing/P064.md`。修改动作若涉及结果或讨论，分别转 `academic-writing`。意见涉及语言时转 `academic-editing`，涉及论证空洞时转 `academic-text-quality`。

不替作者承诺修订期限之外的实验。多个审稿人冲突时并排列出，请作者选择，不擅自偏向。

## 7. Quality Control

- 每条回复都能对上原意见。
- 未完成的事项没有被写成完成。
- 封面信中的发现出现在稿件结果中。
- 没有录用概率或关系性措辞。

## 8. Output Format

1. 意见编号和类型。
2. 回复表：原意见、回应、稿件改动、状态。
3. 需要作者决定的冲突。
4. 可选的回复信正文。
5. 在材料足够时给出的封面信，否则说明缺什么。

## 9. Limitations

不联系期刊，不猜测审稿人身份。没有意见原文时不生成看起来像正式回复的信。

## 10. References

- `references/journal-guidelines/submission-checklist.md`
- `prompts/library/writing/P064.md`
- `prompts/CATALOG.md`
