---
name: manuscript-review
description: "Reviews a manuscript's argument, methods, evidence, and internal consistency, then separates fatal issues from edits. Use for 论文审查, 逻辑检查, peer review, or methods review. It does not pretend to be a journal decision."
---

# Manuscript Review

## 1. Purpose

以审稿人的方式阅读用户提供的稿件，优先检查问题与设计、证据与结论、章节之间是否一致。语言问题只在影响理解时提出。

## 2. When to Use

- 用户要求检查论文逻辑、方法或是否答非所问。
- 需要在投稿前做一次结构化自审。
- 需要把意见分成必须修改和建议修改。

## 3. When Not to Use

- 已经有真实审稿意见要回复：使用 `response-to-reviewers`。
- 只润色语言：使用 `academic-editing`。
- 没有稿件，要求模拟一篇论文再审：拒绝。

## 4. Required Inputs

稿件正文。方法学审查还需要方法节；一致性审查需要摘要、结果和结论同时存在。缺哪一部分，就只审已提供的部分。

## 5. Workflow

1. 用五行列出稿件自称的对象、问题、设计、主要发现和结论。某一行在文中找不到就写未陈述。
2. 检查主问题是否被结果回答。没有回答的子问题单独列出。
3. 检查设计能否支持结论中的因果、推广或政策句子。不能支持就指出应降调。
4. 核对摘要、结果和结论中的数字与方向。冲突写成高优先级。
5. 方法是否足以让读者知道做了什么。缺样本、缺测量或缺分析程序时标出，不替作者补。
6. 引用只检查「强主张是否有来源标记」。来源真伪交给 `citation-verification`。
7. 意见按严重程度排列：致命、重大、局部。每条包含位置、理由和建议动作。没有页码时用章节标题，不编页码。

## 6. Execution Instructions

阅读 `prompts/09-final-review/consistency-and-polishing/zh-CN.md` 和 `prompts/library/writing/P048.md`。投稿格式核对读 `prompts/library/writing/P061.md` 与 `references/journal-guidelines/submission-checklist.md`。

不写「建议录用」或「建议拒稿」。本 Skill 不是期刊决定。也不把风格偏好写成方法错误。

## 7. Quality Control

- 每条意见指向稿件中的具体陈述。
- 致命问题确实影响问题、证据或结论，而不是用词。
- 没有要求作者增加不存在的实验却把其写成已完成。
- 摘要和结论的冲突被单独列出。

## 8. Output Format

1. 五要素复述。
2. 致命、重大和局部意见。
3. 数字与主张一致性表。
4. 可交给 `academic-writing` 或 `academic-text-quality` 的修改任务。
5. 审稿范围之外的事项。

## 9. Limitations

不代替正式同行评审，不检测抄袭软件分数。没有全文时，结论只覆盖已读部分。

## 10. References

- `references/journal-guidelines/submission-checklist.md`
- `references/academic-writing/imrad-and-thesis-structure.md`
- `prompts/library/writing/P048.md`
