---
name: academic-translation
description: "Translates academic prose between Chinese and English using the author's terminology and preserving claims. Use for 学术翻译, 英文摘要, translation, or 翻译腔. It does not add citations or results."
---

# Academic Translation

## 1. Purpose

把一段学术文本译成目标语言，并保持对象、数字、限定词和结论强度。翻译单位是论证，不是逐词替换。

## 2. When to Use

- 用户提供中文并需要英文摘要或段落，或相反。
- 已有译文，读起来像对照词典逐句写出。
- 需要一份中英术语对照后再翻译。

## 3. When Not to Use

- 原文本身缺证据：先用 `academic-text-quality`，不把空洞原文译得像有证据。
- 只改目标语言的语法、原文不需要重译：使用 `academic-editing`。
- 用户没有原文，只要「写一个英文摘要」：改用 `academic-writing`，且仍需要研究结果。

## 4. Required Inputs

原文、翻译方向和章节职能。最好还有作者指定的术语。术语冲突时停下来列出选项，不擅自选定。

## 5. Workflow

1. 标出数字、比较方向、否定、样本范围和引用位置。这些在译文中保持。
2. 建立本次术语表。同一概念只用一个译名。
3. 按句子群翻译：先确定这群句子的功能，再写目标语言，不保留源语言的全部语序。
4. 源语言有歧义时，给出两种理解和待确认标记，不选一种装成确定。
5. 回译关键句到源语言，只用于自查意思，不把回译当成新版本。
6. 检查是否多出了原文没有的文献、机制或政策含义。多出的删除。

## 6. Execution Instructions

英文摘要同时阅读 `prompts/library/writing/P023.md`。质量类英文指令从 `prompts/CATALOG.md` 的英文分类进入。边界见 `references/academic-writing/text-quality-boundaries.md`。

不把中文套话译成 correspondingly grand English。原文若只是「具有重要意义」，译文保留其空泛或先退回诊断。

## 7. Quality Control

- 数字和限定词一致。
- 术语表里没有一个概念对应两个译名。
- 歧义被标出。
- 译文没有新增发现。

## 8. Output Format

1. 术语表。
2. 译文。
3. 歧义与未译决定。
4. 相对原文被删除的增添。
5. 建议作者确认的术语。

## 9. Limitations

不提供宣誓过的认证翻译，不处理没有原文的创作。引用文献的题名是否官方，需由 `citation-verification` 处理。

## 10. References

- `references/academic-writing/text-quality-boundaries.md`
- `prompts/library/writing/P023.md`
- `prompts/CATALOG.md`
