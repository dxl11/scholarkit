# Getting Started｜入门指南

[中文](getting-started.md) · [English](getting-started.en-US.md)

欢迎使用 **ScholarKit**——面向 AI 辅助学术论文写作的开源指令库。

## ScholarKit 能做什么

ScholarKit 提供按论文写作阶段整理的 AI 指令（Prompt）。你复制指令、填入自己的研究信息，再交给 AI 使用，从而更清楚地表达目标、步骤与输出要求。

它**不能**：自动完成论文、保证发表、替代你的研究判断。

## 如何找到指令

1. 打开仓库根目录 [README.md](../README.md)。  
2. 在 **Explore Prompts** 中按阶段浏览。  
3. 选择需要的指令，打开 `zh-CN.md`（中文）或 `en-US.md`（英文）。

目录结构概览：

```text
prompts/
  01-topic-selection/
  02-research-proposal/
  03-literature-search-reading/
  04-literature-review/
  05-research-methodology/
  06-data-analysis/
  07-academic-writing/
  09-final-review/
```

## 如何复制与使用

1. 打开对应 Markdown 文件。  
2. 复制完整指令文本（含角色、步骤、输出要求与约束）。  
3. 替换占位符，例如【填写】、`[fill in]`、【粘贴】。  
4. 补充必要的研究上下文：专业、题目、已有文献、数据条件、学校要求等。  
5. 将整理后的指令发送给 AI。  
6. 对输出做人工审核与修订。

## 如何提供研究上下文

上下文越具体，输出越可用。建议至少说明：

- 学科与学历阶段  
- 研究问题或候选题目  
- 论文类型与方法偏好  
- 已掌握的文献 / 数据 / 案例  
- 时间、字数与学校规范  
- 学校关于 AI 使用的规定（如有）

不确定的信息可写「待确定」，不要编造条件。

## 如何分阶段使用

建议按写作进度选用，而不是一次塞进全部指令。例如：

选题 → 开题 → 检索 → 综述 → 方法 → 结果表述 → 正文讨论 → 终检

「GPT 论文全流程」系列（指令 1—20）可按编号顺序推进；定量、定性、算法类可按文件内分流说明选择。

## 如何验证生成结果

- 文献作者、题目、年份、DOI 是否可核验？  
- 数据与统计量是否来自你提供的材料？  
- 结论是否超出证据范围？  
- 方法是否与研究问题匹配？  
- 是否符合学校模板与学术规范？

发现问题就修订提示词或补充真实材料后重试，而不是直接采用首次输出。

## 常见问题

**Q：必须用英文指令吗？**  
A：不必。正式指令提供中英版本，语义对齐，可按习惯选用。

**Q：可以改指令吗？**  
A：可以，也鼓励按学科与任务改写。保留核心约束（不编造文献/数据、标注不确定信息）通常更安全。

**Q：AI 输出能直接交作业吗？**  
A：不可以。必须人工审核、核实来源，并遵守学校与期刊规定。

**Q：没有我需要的阶段怎么办？**  
A：可在 Issue 中提出需求，或按 [CONTRIBUTING.md](../CONTRIBUTING.md) 贡献新指令。

## 下一步

- 阅读 [Prompt Guidelines](prompt-guidelines.md)  
- 阅读 [Academic Integrity](academic-integrity.md)  
- 返回 [README](../README.md) 开始选用指令  
