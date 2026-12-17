---
name: citation-verification
description: "Audits citation metadata, DOI syntax, and BibTeX fields without claiming a source exists. Use for 参考文献, DOI, BibTeX, citation check, or reference list. Online verification happens only when the user supplies a source."
---

# Citation Verification

## 1. Purpose

检查引文是否有足够的书目信息、DOI 语法是否可接受、BibTeX 是否缺字段或重复键。本 Skill 把「格式可检查」和「文献真实存在」分开。

## 2. When to Use

- 用户提供参考文献表、BibTeX 或 DOI 列表。
- 正文观点需要回看是否有对应引用。
- 投稿前要发现缺年份、缺期刊或重复条目。

## 3. When Not to Use

- 要写文献综述：使用 `literature-review`。
- 要按某一格式重写全文：先完成本 Skill 的字段检查，再按用户指定格式处理。
- 没有书目，要求「补一批参考文献」：拒绝补造。

## 4. Required Inputs

参考文献文本、BibTeX 或 DOI 列表。判断某句是否有出处时，还需要正文句子。格式检查需要用户指定 APA、IEEE 或 Vancouver 之一。

## 5. Workflow

1. 把条目拆成作者、年份、题名、来源、卷期页码和 DOI。缺项留空。
2. 对 DOI 运行 `python scripts/check_doi.py`。只报告语法。通过也不写成已核实存在。
3. 对 BibTeX 运行 `python scripts/check_bibtex.py`。报告缺字段和重复键。
4. 正文—文献对应只检查用户指出的句子：该句是事实、他人观点还是作者判断。事实和他人观点没有条目时标出，不自动配文献。
5. 用户指定格式后，按 `references/citation-standards/apa-ieee-vancouver.md` 列出仍缺的字段。不把三种格式混在一张表里输出成同一种。
6. 用户贴出数据库页面或 PDF 首页时，才把状态改为「已对照用户提供的来源」。否则状态是「未核验存在性」。

## 6. Execution Instructions

阅读 `prompts/library/writing/P047.md` 和 `prompts/library/writing/P062.md`。相似性预检只指出未标注的定义、数据和图表来源，不提供规避查重的改写。

不靠题名看起来真实就保留条目。可疑条目的处理是删除或待核验，不替换成另一篇代理记得的论文。

## 7. Quality Control

- 每条都有状态：字段缺失、语法通过、存在性未核验，或已对照用户来源。
- 没有新增用户列表之外的文献。
- DOI 脚本的失败被保留。
- 格式建议只使用一种指定体例。

## 8. Output Format

1. 条目审计表。
2. 脚本输出。
3. 正文中缺少出处的句子。
4. 不能放入终稿的条目。
5. 需要用户打开原始文献核对的项目。

## 9. Limitations

两个脚本都不访问 Crossref、出版商或校园数据库。因此不能证明 DOI 可解析，也不能发现付费墙后的错误页码。

## 10. References

- `references/citation-standards/apa-ieee-vancouver.md`
- `scripts/check_doi.py`
- `scripts/check_bibtex.py`
- `prompts/library/writing/P047.md`
