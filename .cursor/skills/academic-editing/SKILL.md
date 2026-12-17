---
name: academic-editing
description: "Edits Chinese or English academic prose for clarity while locking numbers, citations, and conclusions. Use for 润色, 学术表达, language editing, or grammar. Diagnosis of templated argument belongs to academic-text-quality."
---

# Academic Editing

## 1. Purpose

在不改变研究意思的前提下，修改句子和段落连接。本 Skill 处理语法、冗余、术语不一致和翻译腔。它不负责重建整条论证。

## 2. When to Use

- 用户要求润色中文或英文学术段落。
- 句子难懂、术语前后不统一，或连接词重复。
- 英文读起来像逐句对译，但论点本身是清楚的。

## 3. When Not to Use

- 段落缺少证据、观点重复或结构空泛：使用 `academic-text-quality`。
- 需要从中文重新翻译：使用 `academic-translation`。
- 需要核对文献是否存在：使用 `citation-verification`。

## 4. Required Inputs

待改文本、目标语言和章节职能。最好还有术语表和必须保留的句子。没有原文时不示范改写。

## 5. Workflow

1. 抄下一份不能改动的项目：数字、样本、专有名词、引用方向、否定词和结论强度。
2. 只标出影响理解的问题：歧义、残句、术语漂移、过长的修饰和错误连接。
3. 能用小改完成的，不重写整段。
4. 中文去掉没有信息的套话；英文减少名词化堆叠。学科术语保留。
5. 给出修改稿和一份简短改动表。改动表说明改了什么语言问题，不评价作者身份。
6. 对照第 1 步的锁定项。发现意思变化就撤回该句。

## 6. Execution Instructions

阅读 `prompts/09-final-review/consistency-and-polishing/zh-CN.md`、`prompts/library/writing/P051.md` 和 `references/academic-writing/text-quality-boundaries.md`。

不故意制造语病、错字或随机替换。不承诺任何检测结果。用户若要求降低检测分数，改做质量诊断并说明拒绝原因。

## 7. Quality Control

- 锁定项全部仍在。
- 修改表能对应到具体原句。
- 没有为了变化而换掉作者的术语。
- 未处理的论证问题被转交，而不是被润色掩盖。

## 8. Output Format

1. 锁定项。
2. 语言问题清单。
3. 修改稿。
4. 改动表。
5. 需要作者确认或转入其他 Skill 的位置。

## 9. Limitations

不判断稿件是否由 AI 生成，不代替期刊校对。大段论证缺陷超出本 Skill 的范围。

## 10. References

- `references/academic-writing/text-quality-boundaries.md`
- `prompts/09-final-review/consistency-and-polishing/zh-CN.md`
- `prompts/library/writing/P051.md`
