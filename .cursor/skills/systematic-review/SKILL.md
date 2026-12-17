---
name: systematic-review
description: "Plans or records a systematic review using eligibility rules and user-supplied PRISMA counts. Use for 系统综述, PRISMA, meta-analysis protocol, or screening logs. Never invent search hits or pooled effects."
---

# Systematic Review

## 1. Purpose

区分系统综述的方案、筛选记录和完成后的写作。计数、排除原因和效应量只来自用户记录。本 Skill 不把普通文献章升级成系统综述。

## 2. When to Use

- 用户要设计系统综述或范围综述的方案。
- 用户已有检索和筛选记录，要整理 PRISMA 流程。
- 用户询问一组已提取的效应能否合并。

## 3. When Not to Use

- 只是课程论文的文献章：使用 `literature-review`。
- 还没有检索式：先用 `literature-search`。
- 要阅读单篇论文：使用 `literature-reading`。

## 4. Required Inputs

问题、预期的研究类型和用户能访问的数据库。进入流程计数阶段时，还必须有各库命中数和排除记录。讨论元分析时，必须有效应量提取表。

## 5. Workflow

1. 确认产品是方案、筛选记录还是综述正文。三者不在同一次输出里假装都已完成。
2. 用适合的框架写问题。干预和结局清楚时用 PICO；定性经验用 SPIDER 或用户学科的等价框架。框架缺元素就留空。
3. 在筛选前写下纳入和排除。标准包括对象、设计、年份、语言和结局。筛选开始后的修改单独记为方案偏离。
4. 把 `literature-search` 的检索式放进方案。没有执行日期和命中数时，流程图标题写「方案，尚未执行」。
5. 用户提供计数后，按 `references/literature-review/prisma-2020.md` 填写识别、去重、筛选、全文和纳入。加总不平就报告不平，不改数字。
6. 质量评价只选择工具名称，例如随机试验考虑 RoB 2，观察性研究考虑 ROBINS-I 或 NOS。用户没做评价时不填低风险。
7. 元分析前检查结局定义、设计是否接近、效应量是否齐全。任一不满足就建议叙事综合，不计算总效应。

## 6. Execution Instructions

阅读 `prompts/library/writing/P037.md`、`prompts/library/writing/P038.md` 和 `prompts/library/writing/P039.md`。官方清单以 `references/research-methodology/reporting-guidelines.md` 指向的 PRISMA 页面为准，不把本 Skill 当成清单复制件。

不创建虚假的筛选者间一致性。只有一名筛选者时就写一名。

## 7. Quality Control

- 方案和结果没有混用完成时态。
- 流程图数字可加总，或明确标出无法加总的原因。
- 没有未提供的效应量。
- 综述类型名称与实际流程一致。

## 8. Output Format

1. 当前阶段：方案、记录或正文。
2. 问题框架和空缺。
3. 纳入排除与检索式。
4. 计数表或「尚未执行」。
5. 能否合并的判断和下一步。

## 9. Limitations

不检索注册库，不运行 meta 分析软件。PRISMA 清单的措辞以官网当前版为准。

## 10. References

- `references/literature-review/prisma-2020.md`
- `references/literature-review/narrative-vs-systematic.md`
- `prompts/library/writing/P038.md`
