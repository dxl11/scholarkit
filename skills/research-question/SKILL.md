---
name: research-question
description: "Turns an agreed topic into a main question, subquestions, and hypotheses whose claim strength matches the design. Use for 研究问题, 假设, research question, or hypothesis. Do not use to invent a topic or to prove a literature gap."
---

# Research Question

## 1. Purpose

把已经大致确定的题目写成一个主问题、必要的子问题，以及只在适当时才出现的假设。问题的类型必须和后面允许使用的结论强度一致。

## 2. When to Use

- 用户已有题目，但问题仍是主题句。
- 需要区分目的、问题、假设和变量。
- 开题或引言要把「研究什么」写成可以回答的句子。

## 3. When Not to Use

- 还在比较多个题目：回到 `research-topic`。
- 要证明空白来自哪些文献：使用 `research-gap`。
- 要选择抽样和测量细节：使用 `research-design`。

## 4. Required Inputs

必须有题目或稳定的主题、学位或文章类型。最好还有对象、情境、可用材料和不能做的设计。

没有对象时，不写带有总体、因果或效应的问题。

## 5. Workflow

1. 把用户文本拆成四行：主题、问题、目的、假设。缺哪一行就留空，不互相替代。
2. 判断问题是描述、关系、因果还是经验解释。因果措辞包括影响、导致、效应；用户的设计若只是横截面调查，把措辞改回关系。
3. 写成一个主问题。主问题只含一个主要未知。
4. 子问题必须是回答主问题的步骤，而不是新的论文。超过 4 个时合并或删除。
5. 只有在变量方向和比较组都清楚时才写假设。定性问题写分析命题或 sensitizing concepts，不勉强写零假设。
6. 给每个问题注明回答它所需的证据类型。证据不存在时标「待收集」，不写预期结果。
7. 检查问题是否仍然大到无法在期限内回答。过大就退回 `research-topic` 的缩小标准。

## 6. Execution Instructions

阅读 `prompts/library/writing/P003.md`、`prompts/library/writing/P005.md` 和 `prompts/library/writing/P006.md`。需要开题表述时再读 `prompts/07-academic-writing/research-positioning-problem-formulation/zh-CN.md`。

假设不是愿望。不能写「预计发现显著影响」来代替方向、比较和结局。一个问题里不堆两个因果。

## 7. Quality Control

- 主问题可以单独回答。
- 子问题没有引入新的研究对象。
- 因果词和设计类型一致。
- 假设都有可观察的比较，定性任务没有被硬写成统计假设。

## 8. Output Format

1. 主题、问题、目的、假设对照。
2. 主问题和不超过 4 个子问题。
3. 每个问题的证据需求和结论上限。
4. 需要删除的过大表述。
5. 下一步：`research-design` 或 `literature-search`。

## 9. Limitations

不判断问题是否发表过。新颖性交给有文献的 `research-gap`。不计算样本量。

## 10. References

- `references/research-methodology/design-selection.md`
- `prompts/library/writing/P003.md`
- `prompts/library/writing/P005.md`
