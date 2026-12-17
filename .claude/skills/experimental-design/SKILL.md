---
name: experimental-design
description: "Specifies factors, controls, randomization, blinding, and the inputs required for sample size. Use for 实验设计, 对照, sample size, or preregistration. Do not invent effect sizes or run a fake power calculation."
---

# Experimental Design

## 1. Purpose

把实验从「做一组对照」写成因素、水平、分配、盲法和结局都清楚的方案。样本量只在输入齐全时讨论计算所需项，不填一个假的人数。

## 2. When to Use

- 用户要设计实验、准实验或预注册方案。
- 已有研究问题，需要因素和对照。
- 审稿人要求说明随机化和盲法。

## 3. When Not to Use

- 研究不是实验或准实验：回到 `research-design`。
- 要分析已经跑出的统计表：使用 `statistical-analysis`。
- 只写问卷：使用 `questionnaire-design`。

## 4. Required Inputs

结局、可操作的因素、实验单位和能否随机分配。样本量计算还需要显著性水平、目标功效、效应大小来源和变异或事件率。缺这些就停在输入清单。

## 5. Workflow

1. 写实验单位和测量单位。两者不同时标出聚类，不按独立个体直接计算。
2. 列出因素、水平和对照条件。对照要写明是空白、标准处理还是匹配观察。
3. 写分配方法。不能随机时，写成准实验，并列出未被控制的混淆。
4. 写谁对分配、处理或结局盲。做不到盲法就写做不到，不写双盲。
5. 区分主要结局和次要结局。主要结局只保留一个，除非用户已有方案规定多个。
6. 按 `references/statistical-methods/choosing-a-procedure.md` 预写分析对应关系。不输出 p 值。
7. 样本量一节只列已提供和未提供的输入。用户给出完整输入后，说明应使用哪种计算，仍建议用统计软件复核，不在缺少公式条件时口算 N。
8. 形成预注册要点：假设、结局、排除、停止规则和分析。未注册不写成已注册。

## 6. Execution Instructions

阅读 `prompts/library/writing/P040.md` 和 `prompts/library/writing/P041.md`。

不借用「中等效应 0.5」填空。效应必须有用户选择的出处或预试验数据。动物、临床和人类实验分别提醒相应报告规范，但不复制清单。

## 7. Quality Control

- 因素水平和对照能对应到研究问题。
- 随机、盲法和注册状态与用户事实一致。
- 样本量部分没有突然出现人数。
- 主要结局只有方案中规定的数量。

## 8. Output Format

1. 单位、因素、水平和对照。
2. 分配、盲法和混淆。
3. 结局与预定分析。
4. 样本量输入清单。
5. 预注册要点和未决项。

## 9. Limitations

不操作实验设备，不审批伦理，不运行 G*Power 或其他软件。用户贴出软件输出后，只核对输入是否与方案一致。

## 10. References

- `references/statistical-methods/choosing-a-procedure.md`
- `references/research-methodology/reporting-guidelines.md`
- `prompts/library/writing/P040.md`
