# Prompt catalog

本目录只记录仓库里真实存在的指令文件。

## 来源与边界

- 原有阶段指令继续放在 `prompts/01-topic-selection` 至 `prompts/09-final-review`，未删除、未搬迁。
- 64 条写作指令来自 `ailwb_论文科研写作Prompt_64条_网站导入.json`。完整性声明：不得虚构文献、数据、样本、结果或审批信息；AIGC相关模板用于改善学术表达质量，不用于规避检测或保证检测分数。
- 41 条文本质量指令来自 `ailwb_AIGC学术文本质量优化Prompt_41条_网站导入.json`。用途：改善学术文本的具体性、论证质量、作者表达、语言准确性与事实可核验性；不以规避检测或承诺检测分数为目标。
- 质量类指令用于具体性、论证、作者表达和可核验性，不用于规避检测，也不承诺检测分数。
- 主题相近的新旧指令都保留；没有用新文件覆盖旧手册。

## 原有指令

| 文件 |
| --- |
| `prompts/01-topic-selection/topic-feasibility-evaluation/en-US.md` |
| `prompts/01-topic-selection/topic-feasibility-evaluation/zh-CN.md` |
| `prompts/01-topic-selection/undergraduate-thesis-topic-selection/en-US.md` |
| `prompts/01-topic-selection/undergraduate-thesis-topic-selection/zh-CN.md` |
| `prompts/02-research-proposal/research-proposal-complete-handbook/en-US.md` |
| `prompts/02-research-proposal/research-proposal-complete-handbook/zh-CN.md` |
| `prompts/03-literature-search-reading/literature-search-keywords-zh-en/en-US.md` |
| `prompts/03-literature-search-reading/literature-search-keywords-zh-en/zh-CN.md` |
| `prompts/04-literature-review/critical-review-and-hypothesis/en-US.md` |
| `prompts/04-literature-review/critical-review-and-hypothesis/zh-CN.md` |
| `prompts/05-research-methodology/research-methods-and-design/en-US.md` |
| `prompts/05-research-methodology/research-methods-and-design/zh-CN.md` |
| `prompts/06-data-analysis/results-presentation-and-analysis/en-US.md` |
| `prompts/06-data-analysis/results-presentation-and-analysis/zh-CN.md` |
| `prompts/07-academic-writing/discussion-contribution-conclusion/en-US.md` |
| `prompts/07-academic-writing/discussion-contribution-conclusion/zh-CN.md` |
| `prompts/07-academic-writing/research-positioning-problem-formulation/en-US.md` |
| `prompts/07-academic-writing/research-positioning-problem-formulation/zh-CN.md` |
| `prompts/09-final-review/consistency-and-polishing/en-US.md` |
| `prompts/09-final-review/consistency-and-polishing/zh-CN.md` |

## 写作指令（64）

| ID | 标题 | 分类 | Skill | 文件 |
| --- | --- | --- | --- | --- |
| P001 | P001 从研究领域生成可落地选题 | A｜选题与研究设计 | research-topic | `prompts/library/writing/P001.md` |
| P002 | P002 将宽泛题目收窄为可研究的问题 | A｜选题与研究设计 | research-topic | `prompts/library/writing/P002.md` |
| P003 | P003 从主题提炼研究问题与子问题 | A｜选题与研究设计 | research-question | `prompts/library/writing/P003.md` |
| P004 | P004 基于文献证据识别真实研究空白 | A｜选题与研究设计 | research-gap | `prompts/library/writing/P004.md` |
| P005 | P005 形成可检验的研究假设 | A｜选题与研究设计 | research-question | `prompts/library/writing/P005.md` |
| P006 | P006 设计研究目标、研究内容与任务分解 | A｜选题与研究设计 | research-question, thesis-writing | `prompts/library/writing/P006.md` |
| P007 | P007 构建理论框架与概念模型 | A｜选题与研究设计 | research-design | `prompts/library/writing/P007.md` |
| P008 | P008 为研究问题选择合适的方法 | A｜选题与研究设计 | research-design | `prompts/library/writing/P008.md` |
| P009 | P009 提炼可辩护的创新点 | A｜选题与研究设计 | research-topic | `prompts/library/writing/P009.md` |
| P010 | P010 研究可行性、资源与风险评估 | A｜选题与研究设计 | research-topic | `prompts/library/writing/P010.md` |
| P011 | P011 生成规范的开题报告题目与摘要 | B｜开题报告 | thesis-writing | `prompts/library/writing/P011.md` |
| P012 | P012 开题报告研究背景撰写 | B｜开题报告 | thesis-writing | `prompts/library/writing/P012.md` |
| P013 | P013 研究问题提出与问题界定 | B｜开题报告 | thesis-writing | `prompts/library/writing/P013.md` |
| P014 | P014 研究目的与理论/实践意义 | B｜开题报告 | thesis-writing | `prompts/library/writing/P014.md` |
| P015 | P015 开题报告国内外研究现状与述评 | B｜开题报告 | literature-review, thesis-writing | `prompts/library/writing/P015.md` |
| P016 | P016 开题报告研究内容与章节安排 | B｜开题报告 | thesis-writing | `prompts/library/writing/P016.md` |
| P017 | P017 开题报告研究方法与技术路线 | B｜开题报告 | research-design, thesis-writing | `prompts/library/writing/P017.md` |
| P018 | P018 开题报告创新点与特色论证 | B｜开题报告 | thesis-writing | `prompts/library/writing/P018.md` |
| P019 | P019 开题进度安排与预期成果 | B｜开题报告 | thesis-writing | `prompts/library/writing/P019.md` |
| P020 | P020 开题报告整合、逻辑审查与答辩准备 | B｜开题报告 | thesis-writing | `prompts/library/writing/P020.md` |
| P021 | P021 学术论文题目优化 | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P021.md` |
| P022 | P022 中文摘要撰写（结构化/非结构化） | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P022.md` |
| P023 | P023 英文 Abstract 学术化写作 | C｜论文分章节写作 | academic-writing, academic-translation | `prompts/library/writing/P023.md` |
| P024 | P024 关键词选择与规范化 | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P024.md` |
| P025 | P025 绪论/引言章节完整写作 | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P025.md` |
| P026 | P026 核心概念界定与理论基础章节 | C｜论文分章节写作 | academic-writing, research-design | `prompts/library/writing/P026.md` |
| P027 | P027 文献综述章节（主题综合型） | C｜论文分章节写作 | literature-review, academic-writing | `prompts/library/writing/P027.md` |
| P028 | P028 定量研究方法章节 | C｜论文分章节写作 | research-design, academic-writing | `prompts/library/writing/P028.md` |
| P029 | P029 定性研究方法章节 | C｜论文分章节写作 | qualitative-analysis, academic-writing | `prompts/library/writing/P029.md` |
| P030 | P030 混合研究方法章节 | C｜论文分章节写作 | research-design, academic-writing | `prompts/library/writing/P030.md` |
| P031 | P031 研究结果章节撰写 | C｜论文分章节写作 | academic-writing, statistical-analysis | `prompts/library/writing/P031.md` |
| P032 | P032 讨论章节：解释发现与对话文献 | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P032.md` |
| P033 | P033 结论章节：回答问题而非重复摘要 | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P033.md` |
| P034 | P034 研究局限与未来研究方向 | C｜论文分章节写作 | academic-writing | `prompts/library/writing/P034.md` |
| P035 | P035 论文三级目录与章节逻辑重构 | C｜论文分章节写作 | thesis-writing | `prompts/library/writing/P035.md` |
| P036 | P036 图表标题、注释与正文解读 | C｜论文分章节写作 | research-visualization, academic-writing | `prompts/library/writing/P036.md` |
| P037 | P037 系统综述检索策略设计 | D｜科研专项工作流 | literature-search, systematic-review | `prompts/library/writing/P037.md` |
| P038 | P038 PRISMA 文献筛选与排除记录 | D｜科研专项工作流 | systematic-review | `prompts/library/writing/P038.md` |
| P039 | P039 文献数据提取与证据矩阵 | D｜科研专项工作流 | literature-reading, systematic-review | `prompts/library/writing/P039.md` |
| P040 | P040 实验设计与预注册方案 | D｜科研专项工作流 | experimental-design | `prompts/library/writing/P040.md` |
| P041 | P041 样本量估算与统计功效计划 | D｜科研专项工作流 | experimental-design, statistical-analysis | `prompts/library/writing/P041.md` |
| P042 | P042 数据清洗、缺失值与变量字典 | D｜科研专项工作流 | statistical-analysis | `prompts/library/writing/P042.md` |
| P043 | P043 根据变量类型选择统计检验与模型 | D｜科研专项工作流 | statistical-analysis | `prompts/library/writing/P043.md` |
| P044 | P044 将统计软件输出转写为结果段落 | D｜科研专项工作流 | statistical-analysis, academic-writing | `prompts/library/writing/P044.md` |
| P045 | P045 定性资料编码与主题分析 | D｜科研专项工作流 | qualitative-analysis | `prompts/library/writing/P045.md` |
| P046 | P046 混合方法结果整合 | D｜科研专项工作流 | qualitative-analysis | `prompts/library/writing/P046.md` |
| P047 | P047 DOI、引用和参考文献真实性核验 | D｜科研专项工作流 | citation-verification | `prompts/library/writing/P047.md` |
| P048 | P048 研究可复现性与代码/数据附件审计 | D｜科研专项工作流 | manuscript-review | `prompts/library/writing/P048.md` |
| P049 | P049 学术文本模板化表达诊断 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P049.md` |
| P050 | P050 以具体证据替换空泛套话 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P050.md` |
| P051 | P051 调整句式节奏与段落衔接 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P051.md` |
| P052 | P052 中文学术表达规范化 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P052.md` |
| P053 | P053 英文学术论文语言润色 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P053.md` |
| P054 | P054 保留作者个人表达习惯的润色 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P054.md` |
| P055 | P055 学术翻译与双语术语统一 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P055.md` |
| P056 | P056 修改前后对照与编辑日志 | E｜学术语言与文本自然度 | academic-text-quality, academic-editing | `prompts/library/writing/P056.md` |
| P057 | P057 模拟严格同行评审 | F｜审稿、修改与投稿 | manuscript-review | `prompts/library/writing/P057.md` |
| P058 | P058 逐条回复审稿意见（Response to Reviewers） | F｜审稿、修改与投稿 | manuscript-review | `prompts/library/writing/P058.md` |
| P059 | P059 全文逻辑一致性与交叉核查 | F｜审稿、修改与投稿 | manuscript-review | `prompts/library/writing/P059.md` |
| P060 | P060 方法学严谨性与偏差审计 | F｜审稿、修改与投稿 | manuscript-review | `prompts/library/writing/P060.md` |
| P061 | P061 目标期刊格式与投稿规范核对 | F｜审稿、修改与投稿 | latex-formatting, manuscript-review | `prompts/library/writing/P061.md` |
| P062 | P062 学术相似性与引用完整性预检 | F｜审稿、修改与投稿 | citation-verification, manuscript-review | `prompts/library/writing/P062.md` |
| P063 | P063 伦理、数据可用性与 AI 使用声明 | F｜审稿、修改与投稿 | manuscript-review | `prompts/library/writing/P063.md` |
| P064 | P064 投稿 Cover Letter 与亮点摘要 | F｜审稿、修改与投稿 | response-to-reviewers | `prompts/library/writing/P064.md` |

## 学术文本质量指令（41）

| ID | 标题 | 分类 | Skill | 文件 |
| --- | --- | --- | --- | --- |
| aigc-001 | 全文学术表达质量诊断 | AIGC文本诊断与问题定位 | academic-text-quality | `prompts/library/aigc-quality/aigc-001.md` |
| aigc-002 | 段落级模板化表达排查 | AIGC文本诊断与问题定位 | academic-text-quality | `prompts/library/aigc-quality/aigc-002.md` |
| aigc-003 | 空泛与抽象表述定位 | AIGC文本诊断与问题定位 | academic-text-quality | `prompts/library/aigc-quality/aigc-003.md` |
| aigc-004 | 全文观点重复与章节越界检查 | AIGC文本诊断与问题定位 | academic-text-quality | `prompts/library/aigc-quality/aigc-004.md` |
| aigc-005 | 论述连贯性与逻辑跳跃诊断 | AIGC文本诊断与问题定位 | academic-text-quality | `prompts/library/aigc-quality/aigc-005.md` |
| aigc-006 | 作者研究信息访谈式提取 | 作者主体性与真实研究材料融入 | academic-text-quality | `prompts/library/aigc-quality/aigc-006.md` |
| aigc-007 | 研究情境与具体细节补充 | 作者主体性与真实研究材料融入 | academic-text-quality | `prompts/library/aigc-quality/aigc-007.md` |
| aigc-008 | 作者核心观点与研究贡献澄清 | 作者主体性与真实研究材料融入 | academic-text-quality | `prompts/library/aigc-quality/aigc-008.md` |
| aigc-009 | 基于作者样本文风进行一致性编辑 | 作者主体性与真实研究材料融入 | academic-text-quality | `prompts/library/aigc-quality/aigc-009.md` |
| aigc-010 | 研究决策过程的可追溯表达 | 作者主体性与真实研究材料融入 | academic-text-quality | `prompts/library/aigc-quality/aigc-010.md` |
| aigc-011 | 论点—证据—解释三层结构重建 | 论证深化与证据链优化 | academic-text-quality | `prompts/library/aigc-quality/aigc-011.md` |
| aigc-012 | 过度概括与绝对化判断校准 | 论证深化与证据链优化 | academic-text-quality | `prompts/library/aigc-quality/aigc-012.md` |
| aigc-013 | 因果关系与替代解释检查 | 论证深化与证据链优化 | academic-text-quality | `prompts/library/aigc-quality/aigc-013.md` |
| aigc-014 | 理论概念与变量操作化检查 | 论证深化与证据链优化 | academic-text-quality | `prompts/library/aigc-quality/aigc-014.md` |
| aigc-015 | 反方观点与研究边界补充 | 论证深化与证据链优化 | academic-text-quality | `prompts/library/aigc-quality/aigc-015.md` |
| aigc-016 | 文献综述主题综合而非逐篇罗列 | 文献综述与引用质量优化 | academic-text-quality, literature-review, citation-verification | `prompts/library/aigc-quality/aigc-016.md` |
| aigc-017 | 不同研究方法的比较分析 | 文献综述与引用质量优化 | academic-text-quality, literature-review, citation-verification | `prompts/library/aigc-quality/aigc-017.md` |
| aigc-018 | 研究结论分歧与争议脉络分析 | 文献综述与引用质量优化 | academic-text-quality, literature-review, citation-verification | `prompts/library/aigc-quality/aigc-018.md` |
| aigc-019 | 研究空白证据链构建 | 文献综述与引用质量优化 | academic-text-quality, literature-review, citation-verification | `prompts/library/aigc-quality/aigc-019.md` |
| aigc-020 | 引用与论断匹配审查 | 文献综述与引用质量优化 | academic-text-quality, literature-review, citation-verification | `prompts/library/aigc-quality/aigc-020.md` |
| aigc-021 | 摘要信息密度与结果对应检查 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-021.md` |
| aigc-022 | 绪论研究背景具体化 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-022.md` |
| aigc-023 | 研究问题与研究目标一致性检查 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-023.md` |
| aigc-024 | 研究方法章节可复现性增强 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-024.md` |
| aigc-025 | 研究结果章节客观呈现 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-025.md` |
| aigc-026 | 讨论章节机制解释与文献对话 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-026.md` |
| aigc-027 | 结论、局限与未来研究对应优化 | 论文各章节专项优化 | academic-text-quality, academic-writing | `prompts/library/aigc-quality/aigc-027.md` |
| aigc-028 | 中文学术语言准确性与清晰度编辑 | 中文学术表达与自然度编辑 | academic-text-quality, academic-editing | `prompts/library/aigc-quality/aigc-028.md` |
| aigc-029 | 套话与空洞连接语精简 | 中文学术表达与自然度编辑 | academic-text-quality, academic-editing | `prompts/library/aigc-quality/aigc-029.md` |
| aigc-030 | 名词化与抽象词具体化 | 中文学术表达与自然度编辑 | academic-text-quality, academic-editing | `prompts/library/aigc-quality/aigc-030.md` |
| aigc-031 | 中文段落重组与信息顺序优化 | 中文学术表达与自然度编辑 | academic-text-quality, academic-editing | `prompts/library/aigc-quality/aigc-031.md` |
| aigc-032 | 删减冗余但保留学术信息 | 中文学术表达与自然度编辑 | academic-text-quality, academic-editing | `prompts/library/aigc-quality/aigc-032.md` |
| aigc-033 | 英文论文翻译腔诊断 | 英文论文表达与翻译质量 | academic-text-quality, academic-editing, academic-translation | `prompts/library/aigc-quality/aigc-033.md` |
| aigc-034 | 英文摘要逻辑与学术语气优化 | 英文论文表达与翻译质量 | academic-text-quality, academic-editing, academic-translation | `prompts/library/aigc-quality/aigc-034.md` |
| aigc-035 | 英文段落可读性与论证结构编辑 | 英文论文表达与翻译质量 | academic-text-quality, academic-editing, academic-translation | `prompts/library/aigc-quality/aigc-035.md` |
| aigc-036 | 中英文术语与信息一致性核对 | 英文论文表达与翻译质量 | academic-text-quality, academic-editing, academic-translation | `prompts/library/aigc-quality/aigc-036.md` |
| aigc-037 | 保留原意的逐句修订与修改说明 | 事实核验、修订对照与学术规范 | academic-text-quality, citation-verification | `prompts/library/aigc-quality/aigc-037.md` |
| aigc-038 | 事实、数字与内部一致性核查 | 事实核验、修订对照与学术规范 | academic-text-quality, citation-verification | `prompts/library/aigc-quality/aigc-038.md` |
| aigc-039 | 参考文献元数据与格式检查 | 事实核验、修订对照与学术规范 | academic-text-quality, citation-verification | `prompts/library/aigc-quality/aigc-039.md` |
| aigc-040 | 全篇术语、语气与文体一致性检查 | 事实核验、修订对照与学术规范 | academic-text-quality, citation-verification | `prompts/library/aigc-quality/aigc-040.md` |
| aigc-041 | AI辅助写作过程与贡献说明整理 | 事实核验、修订对照与学术规范 | academic-text-quality, citation-verification | `prompts/library/aigc-quality/aigc-041.md` |
