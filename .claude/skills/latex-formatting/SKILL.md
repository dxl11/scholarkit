---
name: latex-formatting
description: "Checks LaTeX, Markdown, or DOCX structure against a template the user supplies. Use for LaTeX, 论文格式, citation formatting, thesis formatting, or reference list layout. It does not invent a university standard."
---

# LaTeX Formatting

## 1. Purpose

根据用户提供的模板或作者指南，检查结构、交叉引用、图表和参考文献字段。没有模板时，只报告通用文档结构问题，不宣布符合某校或某刊格式。

## 2. When to Use

- 用户提供 LaTeX 源文件、Markdown 文稿或 DOCX，并询问格式问题。
- 参考文献字段已经由 `citation-verification` 查过，需要按一种体例排列。
- 学校或期刊模板编译失败，需要从日志定位缺失的引用和浮动体。

## 3. When Not to Use

- 要改论证或结果：使用 `academic-writing` 或 `manuscript-review`。
- 没有文件，只问「硕士论文格式是什么」：说明各校不同，请用户提供文件。
- 要设计统计图的数据：使用 `research-visualization`。

## 4. Required Inputs

文稿文件，以及模板、班级写作手册或期刊作者指南中的至少一种。只有文稿时，检查限于标题层级、空节、明显的未定义引用和参考文献字段。

## 5. Workflow

1. 记录模板名称和用户引用的条款。没有条款就进入通用结构检查。
2. Markdown 文稿运行 `python scripts/check_markdown_structure.py <文件>`，把标题跳跃和空节写入问题表。
3. LaTeX 只根据用户贴出的日志和源文件检查：未定义引用、重复标签、图表是否被正文提及、参考文献样式名是否与模板一致。不假装已经编译。
4. DOCX 不解析二进制版式。请用户提供样式名、目录截图或导出的文本；没有这些就说明无法核对页眉和页码。
5. 引用体例在 APA、IEEE、Vancouver 中只处理用户指定的一种，字段标准见 `references/citation-standards/apa-ieee-vancouver.md`。
6. 能安全修正的是标签名、空标题和明显的样式名。页边距和学校封面不在没有模板时修改。
7. 输出问题表，而不是一份被宣称已通过格式审查的新论文。

## 6. Execution Instructions

阅读 `prompts/library/writing/P061.md` 和 `references/journal-guidelines/submission-checklist.md`。

不安装额外 LaTeX 发行版，不运行在线模板服务。编译命令只在用户环境已经有该模板时建议，并把失败日志作为下一步输入。

## 7. Quality Control

- 每条格式意见对应模板条款或脚本输出。
- 没有把通用建议写成学校规定。
- 引用格式没有混用。
- 未编译的文件没有被标记为编译通过。

## 8. Output Format

1. 使用的模板或「无模板」。
2. 脚本和日志发现。
3. 问题表：位置、依据、建议修改。
4. 可以局部替换的片段。
5. 仍需用户本地编译或对照模板确认的项目。

## 9. Limitations

不保证 PDF 版心、字体嵌入和盲审匿名化。DOCX 的复杂样式不在没有文本层信息时处理。不把某一所大学的规范推广到其他学校。

## 10. References

- `references/citation-standards/apa-ieee-vancouver.md`
- `references/journal-guidelines/submission-checklist.md`
- `scripts/check_markdown_structure.py`
- `prompts/library/writing/P061.md`
