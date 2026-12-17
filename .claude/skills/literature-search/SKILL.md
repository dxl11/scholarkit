---
name: literature-search
description: "Builds a bilingual search protocol with concepts, synonyms, databases, and Boolean strings. Use for 文献检索, 检索式, keywords, or search strategy. It does not claim to have queried databases."
---

# Literature Search

## 1. Purpose

把研究问题转换成可执行、可记录、可复现的检索方案。本 Skill 交付检索式和日志字段。只有用户贴出检索结果，或当前环境确实有可用检索工具时，才处理命中记录。

## 2. When to Use

- 用户要从题目或问题生成中英文检索词。
- 需要为课程综述、学位论文或系统综述写检索策略。
- 已有一次检索，结果太少或太杂，需要改检索式。

## 3. When Not to Use

- 用户已经给了论文，要做阅读笔记：使用 `literature-reading`。
- 要写综述正文：使用 `literature-review`。
- 要核验某一条 DOI 是否像 DOI：使用 `citation-verification`。

## 4. Required Inputs

必须有研究问题或题目，以及学科。最好还有纳入边界：年份、语言、研究类型、必须出现的对象和明确排除的对象。

没有排除边界时，可以先写检索式，但要标明「尚未限定」。

## 5. Workflow

1. 从问题中抽出 2 到 4 个概念块。一个块是一个必须同时满足的概念，不是一个句子。
2. 为每个块列中文词、英文词、缩写和应避免的近义混淆。词来自用户问题；不把没确认的受控词假装成已核对的主题词。
3. 按学科建议数据库，并说明理由：医学优先考虑 PubMed，工程考虑 IEEE Xplore，中文文献考虑用户能访问的 CNKI、万方或维普。不声称代理已经登录这些数据库。
4. 写出一组 AND/OR 检索式。每个数据库的字段语法不同，所以给出逻辑式，并提示用户按该库字段改写。
5. 设计检索日志：日期、数据库、检索式、命中数、导出文件名。命中数留空。
6. 预先列出纳入和排除的草稿，供 `systematic-review` 使用。叙事综述不把这份草稿叫 PRISMA。
7. 若用户贴来结果，只做去重字段建议和明显跑题记录，不补全缺失的书目。

## 6. Execution Instructions

阅读 `prompts/03-literature-search-reading/literature-search-keywords-zh-en/zh-CN.md` 和 `prompts/library/writing/P037.md`。

不输出虚构的命中数、相关度排序或「最重要的 20 篇」。需要真实记录时，说明当前没有数据库连接。`ustc-ai4science/academic-search` 一类外部工具未接入本仓库。

## 7. Quality Control

- 概念块互相独立，没有把整句问题放进一个引号里就算检索。
- 同义词在 OR 内，概念之间用 AND。
- 日志里的命中数没有被填上猜测值。
- 中英文词对应的是同一概念，而不是逐字硬译。

## 8. Output Format

1. 概念块和同义词表。
2. 建议数据库及访问前提。
3. 逻辑检索式。
4. 空白检索日志。
5. 纳入排除草稿，以及下一步是 `literature-reading` 还是 `systematic-review`。

## 9. Limitations

不访问付费数据库，不下载全文，不绕过付费墙。检索式未经用户在目标数据库执行前，不能称为已完成检索。

## 10. References

- `references/literature-review/prisma-2020.md`
- `prompts/03-literature-search-reading/literature-search-keywords-zh-en/zh-CN.md`
- `prompts/library/writing/P037.md`
