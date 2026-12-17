---
name: research-visualization
description: "Specifies an honest scientific figure, Mermaid workflow, or chart from data the user already has. Use for 科研绘图, 图表, figure, Mermaid, TikZ, or Draw.io. Do not plot invented numbers."
---

# Research Visualization

## 1. Purpose

决定一张图要回答的问题、应使用的图形和必须标注的单位。有真实数字时才给出绘图数据；没有数字时只给规格。

## 2. When to Use

- 用户要为结果选择图型或修改一张会误导读者的图。
- 需要研究流程、筛选流程或系统结构的示意图。
- 用户使用 Mermaid、TikZ 或 Draw.io，需要可编辑的结构。

## 3. When Not to Use

- 数字还没分析出来：先用 `statistical-analysis`。
- 只写图题所在的结果段：规格完成后交给 `academic-writing`。
- 要做海报或幻灯片美化：当前没有这个 Skill。

## 4. Required Inputs

图要回答的句子，以及数据或流程节点。统计图还需要单位、分组和样本量。缺数据时可以继续做规格，但不能进入绘图数据表。

## 5. Workflow

1. 用一句话写下图的主张。主张不能比数据更强。
2. 按 `references/visualization/figure-specification.md` 选择图形。流程用 Mermaid，数值比较不用流程图。
3. 列出轴、单位、样本量和误差含义。误差类型未知就不要画误差线。
4. 检查纵轴是否被截断、类别是否被排序成夸大趋势、双轴是否没有必要。
5. 有数据时整理一份最小绘图表，数值只复制用户结果或 CSV 检查后的真实列。
6. 需要流程时写 Mermaid。节点是动作或状态，边上写转换条件。PRISMA 图的数字只使用 `systematic-review` 已核对的计数。
7. TikZ 和 Draw.io 输出元素清单：框、箭头、文字和分组。只有在片段短且用户明确使用该工具时才给代码或 XML 结构。
8. 写图题和正文中应解释的一句，标出图不能支持的推论。

## 6. Execution Instructions

阅读 `prompts/library/writing/P036.md`。不使用装饰性 3D、无意义渐变和与数据无关的图标。颜色对比不足时改用线型或标签。

不声称符合某刊配色。期刊有图版规定时，向用户索取规定。

## 7. Quality Control

- 图的主张和图形类型匹配。
- 没有虚构坐标点。
- 误差线的含义已说明。
- 示意图不包含未发生的研究步骤，计划中的步骤标成计划。

## 8. Output Format

1. 图的主张和类型。
2. 标注规格。
3. 绘图数据或「无数据，未生成数据表」。
4. Mermaid、元素清单或短片段。
5. 图题、正文解释和禁止的推论。

## 9. Limitations

不运行需要额外安装的绘图服务，不生成位图海报。复杂统计图由用户的分析软件出图，本 Skill 核对规格。

## 10. References

- `references/visualization/figure-specification.md`
- `prompts/library/writing/P036.md`
- `references/statistical-methods/choosing-a-procedure.md`
