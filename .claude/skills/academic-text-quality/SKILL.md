---
name: academic-text-quality
description: "Diagnoses templated academic prose, then revises only from supplied evidence while preserving the author's claims. Use for 模板化, 论证薄弱, 作者主体性, text quality, or original expression. It does not evade AI detectors."
---

# Academic Text Quality

## 1. Purpose

改善学术文本的具体性、论证和作者表达。工作顺序固定为先诊断、再说明原因、再找缺口、再改段落、最后对照事实。本 Skill 不把「降低检测分数」当作目标。

## 2. When to Use

- 文本通顺但空泛，大量句子可以换成任何题目。
- 文献综述是逐篇摘要，或讨论没有使用本研究的结果。
- 用户希望保留自己的观点和材料，而不是换成另一套文风。
- 需要修改前后对照，确认没有改掉数据和结论。

## 3. When Not to Use

- 只需要语法和冗余清理，论点已经具体：使用 `academic-editing`。
- 用户要求规避查重、绕过检测或故意写得不自然：拒绝这一部分。
- 没有原文：不演示改写。
- 事实核验涉及 DOI 和书目文件：转入 `citation-verification`。

## 4. Required Inputs

原文、章节职能，以及作者能提供的研究材料。材料可以是数据、观察、文献笔记或作者自己的观点。没有材料时，只完成诊断和缺口清单。

## 5. Workflow

1. 分析原文。概括对象、问题、方法和发现；材料不足就标明无法判断。按段识别空泛、未定义概念、无证据观点、文献堆砌、逻辑跳跃、章节越界和重复。
2. 解释问题。每处引用原句，说明它影响的是信息、结构、证据还是语言。不把所有问题归因于 AI。
3. 识别信息缺口。列出必须由作者补充的数字、过程、观察或观点。不替作者发明这些内容。
4. 制定修改方案。先给段落级动作：删除、合并、调序或等待补充。不立即交出全文改写。
5. 执行修改。只使用已提供的证据。作者没确认的观点保持原意或标成待确认。
6. 对照核查。逐项检查对象、变量、数字、引用方向和结论是否改变。改变了就撤回。
7. 交付修改稿、修改原因和待作者确认事项。同时说明未做检测器相关操作。

## 6. Execution Instructions

边界阅读 `references/academic-writing/text-quality-boundaries.md`。按任务从 `prompts/CATALOG.md` 选择 `prompts/library/aigc-quality/` 中的指令，并阅读 `prompts/library/writing/P049.md` 与 `prompts/library/writing/P050.md`。不要一次把 41 条指令全部套到同一段上。

诊断阶段禁止全文重写。作者没有个人文本样本时，不总结个人风格。

## 7. Quality Control

- 诊断引用了原句。
- 改写没有填上缺口清单里的未知事实。
- 结论强度没有升高。
- 输出中没有检测分数、规避建议或故意不规则的句子。
- 必要的学科术语和逻辑顺序还在。

## 8. Output Format

1. 诊断清单：原句、问题类型、原因、优先级。
2. 作者需补充的材料。
3. 段落级方案。
4. 在证据足够处给出的修改稿。
5. 对照表：原意、改动、是否改变事实。
6. 待确认事项。

## 9. Limitations

不预测检测结果，不证明作者身份，不代替同行评审。41 条指令是可选工具，不是必须逐条执行的清单。

## 10. References

- `references/academic-writing/text-quality-boundaries.md`
- `prompts/CATALOG.md`
- `prompts/library/writing/P049.md`
- `prompts/library/aigc-quality/aigc-001.md`
