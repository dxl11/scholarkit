---
name: scholarkit
description: "Routes a scholarly task to the smallest set of ScholarKit skills and records missing evidence. Use when a request spans topic selection, literature, design, analysis, writing, editing, or review, or when the user asks what to do next. Skip it when one specific skill already matches."
---

# ScholarKit

## 1. Purpose

识别用户所处的科研阶段，选择最少的 Skill，并规定它们的先后和交接材料。根入口负责调度，不在这里完成选题、统计或写章。

## 2. When to Use

- 任务跨过两个以上阶段，例如阅读论文后写研究现状。
- 用户只说「帮我看看论文」而没有指定章节或动作。
- 用户询问下一步该做什么。

## 3. When Not to Use

- 请求已经明确对应一个 Skill，例如只润色一段中文。直接使用该 Skill。
- 用户要的是本仓库没有的能力，例如实验室机器人、分子对接或付费数据库检索。说明没有该 Skill，不伪造执行。

## 4. Required Inputs

用户的任务原文，以及已经附上的题目、文献、数据、稿件或审稿意见。调度时先清点这些材料，不把缺失材料当成已提供。

## 5. Workflow

1. 判断阶段：选题、问题、文献、设计、数据、写作、编辑、审查或投稿。
2. 写成一个可交付结果，例如选题表、检索式、证据矩阵或某一章草稿。
3. 列出已有材料和阻断任务的缺口。缺口阻断时先问，不调用后面的 Skill。
4. 从下表选最少的 Skill。多步任务写明上一步的输出如何成为下一步的输入。
5. 打开对应的 `skills/<name>/SKILL.md` 并只执行该文件的流程。
6. 需要脚本时只运行该 Skill 点名的本地脚本。没有网络检索工具时不报告命中数。
7. 按最后一步要求的格式交付，并附一段路由记录。

## 6. Execution Instructions

按任务选择，不要把全部 Skill 都走一遍。

- 「确定论文选题」：`skills/research-topic/SKILL.md`。题目已定后才到 `skills/research-question/SKILL.md`。
- 「阅读这些论文并整理研究现状」：`skills/literature-reading/SKILL.md` 的矩阵，再交给 `skills/literature-review/SKILL.md`。没有论文时停在 `skills/literature-search/SKILL.md`。
- 「做系统综述」：先区分方案还是已完成流程，使用 `skills/systematic-review/SKILL.md`。
- 「分析实验数据并写结果」：`skills/statistical-analysis/SKILL.md` 只消费真实输出；有图时接 `skills/research-visualization/SKILL.md`，然后 `skills/academic-writing/SKILL.md` 写结果章。
- 「检查逻辑和方法」：`skills/manuscript-review/SKILL.md`。
- 「润色中文」：语言问题用 `skills/academic-editing/SKILL.md`；空泛和论证问题用 `skills/academic-text-quality/SKILL.md`。
- 「回复审稿」：必须有意见原文，使用 `skills/response-to-reviewers/SKILL.md`。

完整指令索引是 `prompts/CATALOG.md`。某个 Skill 点名的指令才读取，不把目录全部塞进上下文。

任何 Skill 都不得编造文献、数据、页码、审批和检测分数。用户要求规避检测时，只保留质量诊断并拒绝规避部分。

## 7. Quality Control

- 路由记录里的每个 Skill 都被任务用到。
- 没有在缺少数据时写结果，没有在缺少文献时写综述。
- 交接材料能在上一步输出中找到。
- 未实现的外部工具没有被写成已经查询。

## 8. Output Format

1. 阶段、交付物和缺口。
2. Skill 顺序及每步输入输出。
3. 各步结果。
4. 仍需作者补充的材料。

## 9. Limitations

本入口不提供 K-Dense 中的学科软件、论文下载器或付费数据库。许可未确认或 CC BY-NC 的上游项目没有被并入。见 `references/skill-sources/README.md`。

## 10. References

- `prompts/CATALOG.md`
- `references/skill-sources/README.md`
- `skills/research-topic/SKILL.md`
- `skills/literature-reading/SKILL.md`
- `skills/literature-review/SKILL.md`
- `skills/statistical-analysis/SKILL.md`
- `skills/academic-writing/SKILL.md`
- `skills/academic-text-quality/SKILL.md`
- `skills/manuscript-review/SKILL.md`
- `docs/architecture.md`
