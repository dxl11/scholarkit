---
name: literature-reading
description: "Extracts comparable evidence from papers the user supplies and builds a reading matrix. Use for 读文献, 论文笔记, paper reading, or evidence extraction. Do not invent quotations, pages, or results."
---

# Literature Reading

## 1. Purpose

把用户提供的论文或笔记整理成可以比较的证据，而不是写成一篇新的综述。每篇文献保留自己的发现和限度，供后续综合使用。

## 2. When to Use

- 用户上传或粘贴了论文、摘要或笔记，要求阅读。
- 需要为多篇文献建立同一套字段。
- 综述写作前要先提取证据。

## 3. When Not to Use

- 还没有文献，只想找论文：使用 `literature-search`。
- 要把多篇综合成章节：提取完成后使用 `literature-review`。
- 只核验参考文献格式：使用 `citation-verification`。

## 4. Required Inputs

每篇至少要有篇名。最好还有作者、年份、目的、方法、数据和发现。只有篇名时，只建立待读字段，不编写发现。

用户要求阅读 20 篇时，按用户实际提供的篇数处理，不把未提供的篇目补齐。

## 5. Workflow

1. 先点名收到了哪些篇，哪些只有题名。
2. 对有正文或笔记的文献提取：目的、对象、设计、数据来源、主要发现、作者声明的限度、与用户问题的关系。
3. 原文没有的字段写「未提取到」。不根据题名推断实验已经成功。
4. 引语必须是用户文本中的原句，并保留用户给出的页码。没有页码就不编页码。
5. 用同一批字段做横向表，标出结论冲突和方法不可比之处。
6. 冲突先并排列出，不在本 Skill 中裁定谁更正确，除非用户提供了质量评价标准。
7. 把表交给 `literature-review`。如果目的是系统综述，改交给 `systematic-review`，并保留排除记录。

## 6. Execution Instructions

阅读 `prompts/library/writing/P039.md`。逐篇工作时不合并段落，避免把 A 的样本写成 B 的样本。

批量阅读时先交表，不直接写综述正文。用户明确要求综述时，说明将转入 `literature-review`。

## 7. Quality Control

- 行数等于已提供文献数，没有多出来的论文。
- 发现和限度能在用户材料中定位。
- 没有虚构 DOI、页码、样本量或显著性。
- 不可比的研究没有被放进同一个效应句子。

## 8. Output Format

1. 收到与缺失清单。
2. 逐篇笔记。
3. 比较矩阵。
4. 冲突和不可比项。
5. 交给下一个 Skill 的材料边界。

## 9. Limitations

不识别扫描版 PDF 中用户没贴出的正文，也不访问出版社。笔记来自摘要时，发现的适用范围只限于摘要。

## 10. References

- `references/literature-review/narrative-vs-systematic.md`
- `prompts/library/writing/P039.md`
- `prompts/CATALOG.md`
