---
name: statistical-analysis
description: "Inspects a supplied CSV and interprets statistical output the user actually ran. Use for 数据分析, 回归, 显著性, statistical analysis, or results reporting. Do not fabricate estimates, p-values, or sample sizes."
---

# Statistical Analysis

## 1. Purpose

在有数据或有软件输出时，检查变量、缺失和程序是否匹配问题，并把真实输出写成结果句子。没有输出时只写分析计划。

## 2. When to Use

- 用户提供 CSV、数据字典或 SPSS、R、Stata、Python 输出。
- 需要选择与变量类型匹配的检验或模型。
- 要把统计结果写成论文结果段。

## 3. When Not to Use

- 还在设计实验和样本量输入：使用 `experimental-design`。
- 材料是访谈文本：使用 `qualitative-analysis`。
- 只讨论研究设计、没有分析需求：使用 `research-design`。

## 4. Required Inputs

研究问题、结局和分组或预测变量。分析真实数据时还要文件或完整输出。只有变量名没有数据时，不报告描述统计。

## 5. Workflow

1. 确认分析单位和问题类型。单位与抽样单位不一致时先停下来说明。
2. 若有 CSV，运行 `python scripts/inspect_csv.py <文件>`。把列、缺失和重复行写进报告。脚本失败时报告错误，不换一套口头数字。
3. 对照数据字典核对编码。没有字典时，不猜测 1 和 2 的含义。
4. 按 `references/statistical-methods/choosing-a-procedure.md` 选择程序，并写出还没检查的前提。
5. 用户没有软件输出时，到此为止，交付分析计划和需要运行的模型。
6. 有输出时，只转录输出中的估计、区间、检验和样本量。分辨描述结果和推断结果。
7. 结果段不解释机制。机制留给 `academic-writing` 的讨论部分，且必须另有证据。
8. 需要图时，把已转录的数字交给 `research-visualization`，不新增数据点。

## 6. Execution Instructions

阅读 `prompts/06-data-analysis/results-presentation-and-analysis/zh-CN.md`、`prompts/library/writing/P042.md`、`prompts/library/writing/P043.md` 和 `prompts/library/writing/P044.md`。

p 值不是效应大小。输出里没有区间就不写区间。多重比较只有在用户做过或方案写明时才报告校正。

## 7. Quality Control

- 每个数字都能指回脚本报告或用户输出。
- 没有把相关写成因果。
- 缺失数据的处理方式与用户实际做法一致；没做就写未处理。
- 模型中的变量没有超出数据列。

## 8. Output Format

1. 问题和单位。
2. CSV 检查或「无数据文件」。
3. 程序选择和未核对前提。
4. 分析计划，或基于真实输出的结果段。
5. 不能下的结论。

## 9. Limitations

脚本只做规模、缺失和完全重复行检查，不做建模。不连接数据库。大文件超过脚本上限时会停止，不抽样后假装检查了全文件。

## 10. References

- `references/statistical-methods/choosing-a-procedure.md`
- `scripts/inspect_csv.py`
- `prompts/library/writing/P044.md`
