<p align="center">
  <img src="assets/logo.svg" alt="ScholarKit" width="88" height="88" />
</p>

<h1 align="center">ScholarKit</h1>

<p align="center">科研与学术写作 Skills 精选资源库</p>

<p align="center">
  汇集 GitHub 上优秀的科研与学术写作 Skills，帮助研究者快速发现适用于研究选题、学术文献检索、文献综述、研究方法、数据分析、论文写作及学术审查等场景的实用工具。
</p>

<p align="center">
  70 项资源条目
  &nbsp;·&nbsp;
  11 个科研分类
  &nbsp;·&nbsp;
  中英双语文档
  &nbsp;·&nbsp;
  <a href="LICENSING.md">根许可证尚未选择</a>
</p>

> ### 还想探索更多 AI 工具？
>
> 科研与学术写作只是 AI 应用生态的一部分。我们也在持续关注更广泛的 AI 工具与应用。
>
> **[前往 AILWB，发现更多 AI 可能性 →](https://ailwb.com)**

<p align="center">
  <a href="#about"><strong>关于</strong></a>
  &nbsp;·&nbsp;
  <a href="#categories"><strong>分类</strong></a>
  &nbsp;·&nbsp;
  <a href="#collection"><strong>收录</strong></a>
  &nbsp;·&nbsp;
  <a href="#contribution"><strong>贡献</strong></a>
  &nbsp;·&nbsp;
  <a href="#license"><strong>许可</strong></a>
  &nbsp;·&nbsp;
  <a href="README.en-US.md">English</a>
</p>

<a id="about"></a>

## 关于 ScholarKit

ScholarKit 收集、整理并展示 GitHub 上与科研和学术写作有关的 Skills。

相关项目分散在不同仓库中。研究生、科研人员和开发者往往难以判断哪一个适合自己的选题、检索、综述、设计、分析、写作或审查任务。

本仓库按科研任务分类，给出用途说明和原始链接。功能、安装方式、依赖和许可证以原仓库为准。ScholarKit 不运行这些项目，也不代表原作者或原团队。

当前展示 70 项：69 条原始候选记录，另加 1 条补充索引。索引和多技能套件不是可以单独执行某项科研任务的技能。审核字段见 [references/skill-sources/catalog.md](references/skill-sources/catalog.md)。

<a id="categories"></a>

## 分类

| | 分类 | 条数 |
| --- | --- | ---: |
| 01 | [研究选题与研究设计](#01-research-discovery) | 7 |
| 02 | [学术文献检索](#02-literature-search) | 5 |
| 03 | [文献阅读与综述](#03-literature-review) | 5 |
| 04 | [研究方法与实验设计](#04-research-methodology) | 5 |
| 05 | [科研数据与统计分析](#05-data-analysis) | 14 |
| 06 | [科研图表与可视化](#06-scientific-visualization) | 10 |
| 07 | [学术论文写作](#07-academic-writing) | 3 |
| 08 | [学术编辑与语言优化](#08-academic-editing) | 1 |
| 09 | [论文审查与投稿](#09-paper-review) | 2 |
| 10 | [学位论文与论文排版](#10-thesis-and-formatting) | 3 |
| 11 | [综合套件与索引](#11-research-collections) | 15 |

第 11 类共 15 条：69 条候选中的 14 条套件或索引，加上索引表中的 [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills)。

<a id="collection"></a>

## 收录目录

同一仓库中的不同技能分别列出。名称相近但仓库不同的项目也分别保留。介绍依据 2026-12-17 读取的技能说明或仓库首页，不补充没有写明的数据库、平台或星标。

<a id="01-research-discovery"></a>

## 01. 研究选题与研究设计

收录把观察收成假设、寻找研究空白和形成选题计划的技能。适合开题前收敛方向。输出是待验证提案，不是已经成立的发现。

### [Hypothesis Generation](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/hypothesis-generation)

把观察收成可挑战的研究计划：候选假设、竞争性解释、因果或相关主张、可区分的预测、测量方式，以及可预注册的分析方案。技能说明要求把假设写成提案，而不是发现、事实或建议。随附脚本只用本地 Python 标准库，不联网，也不需要凭证。适合实验开始前整理初步观察。

**适用场景：** 理工科研究生、科研人员

**类型：** 独立 Skill

**Tags：** Research · Hypothesis

**Repository：** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Scientific Brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/scientific-brainstorming)

把早期方向分开处理：独立产生想法、写明假设、做对抗性审查，再留下决策记录。技能说明把构思、证据判断和假设检验分成三步，并写明头脑风暴不能验证假设。核心流程不联网；可选脚本同样只用本地标准库。适合课题还没定、需要比较几条路线的时候。

**适用场景：** 科研选题、跨学科研究团队

**类型：** 独立 Skill

**Tags：** Research · Ideation

**Repository：** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Archora: Hypothesis](https://github.com/richard-kim-79/archora-skills/tree/HEAD/skills/hypothesis)

从用户提供的笔记和文档里抽出主题，生成四到六条可证伪的假设，并按材料中的证据标成高、中、低置信。技能说明要求假设具体、可被推翻，并能回溯到所给内容，而不是一般知识。仓库未检测到许可证文件；文件头里的 MIT 声明不能当作仓库许可。适合已有笔记、需要结构化假设的构思阶段。

**适用场景：** 研究构思、假设形成

**类型：** 独立 Skill

**Tags：** Research · Hypothesis

**Repository：** [richard-kim-79/archora-skills](https://github.com/richard-kim-79/archora-skills)

**License：** 未确认。2026-12-17 未检测到许可证文件。候选表记录 Skill 文件头自称 MIT，这不能当作仓库许可。

### [Research Gap Finder](https://github.com/chtc66/academic-skills/tree/HEAD/research-gap-finder)

根据研究主题、若干论文或早期想法，整理已有覆盖、方法路线、瓶颈和争议，再写出可能的研究空白和小的切入问题。技能说明要求区分真正的空白和只是读得不够，文献很少时只能写成待核实的切入点。适合开题和综述前收缩问题，不能把未检索到写成创新。

**适用场景：** 硕博论文选题、文献综述

**类型：** 独立 Skill

**Tags：** Research · Gap

**Repository：** [chtc66/academic-skills](https://github.com/chtc66/academic-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Literature Weakness Scanner](https://github.com/flonat/flonat-research/tree/HEAD/skills/weakness-scanner)

扫描一批文献中反复出现的薄弱论证、缺少支持的假设，以及被其他工作反驳的发现。技能说明建议输入题录、论文目录或约十到二十篇论文，并写明它检查的是他人工作，不是对自己稿件做同行评审。矛盾检索可能调用外部检索工具。适合写贡献陈述之前寻找可挑战的论点。

**适用场景：** 文献综述、研究问题论证

**类型：** 独立 Skill

**Tags：** Research · Literature

**Repository：** [flonat/flonat-research](https://github.com/flonat/flonat-research)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Brainstorming Research Ideas](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/HEAD/21-research-ideation/brainstorming-research-ideas)

用十个互补的构思框架，把模糊兴趣收成可辩护的研究方向，包括问题优先和方法优先两种起点。技能说明写明：问题已经明确、或需要实验设计和文献综述时，不应使用这一技能。它不证明想法具有创新性。适合新开课题、转向或组会前的构思。每个框架对应不同思考方式，可以单独使用，也可以组合。

**适用场景：** 课题组、研究生、科研工作者

**类型：** 独立 Skill

**Tags：** Research · Ideation

**Repository：** [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Claude Scholar: Research Ideation](https://github.com/Galaxy-Dawn/claude-scholar/tree/HEAD/skills/research-ideation)

把含糊想法整理成可追踪的研究约定：问题、假设、所需证据、可证伪标准、方法选择和下一步。技能说明包含 5W1H 构思，并写到可用网络检索查阅 arXiv、Google Scholar 等来源。这是开题流程，不表示检索已经完成。适合博士课题起步；检索依赖外部环境。它没有内置数据库客户端，检索是否可用取决于当前环境。

**适用场景：** 科研选题、博士课题构思

**类型：** 独立 Skill

**Tags：** Research · Planning

**Repository：** [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar)

**License：** MIT（GitHub SPDX，2026-12-17）

<a id="02-literature-search"></a>

## 02. 学术文献检索

收录写明信息源的检索技能，包括预印本、会议源、知网、专利和文献标识。专利检索不是期刊检索。使用前需确认访问权限和接口。

### [bioRxiv Database Search](https://github.com/OpenLAIR/dr-claw/tree/HEAD/skills/biorxiv-database)

用 Python 检索 bioRxiv 预印本。技能说明支持按关键词、作者、日期和学科类别查询，返回标题、摘要、DOI 和引用信息的 JSON，并可下载 PDF。关键词默认查标题和摘要。结果是预印本，需要和正式发表版本区分。适合生命科学的近期文献追踪。也可以只追踪某一作者在一段日期内的预印本。

**适用场景：** 生命科学研究者

**类型：** 独立 Skill

**Tags：** Literature · bioRxiv

**Repository：** [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

### [CCF Literature Monitor](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-literature-monitor)

监控 arXiv、OpenReview、会议和期刊源、实验室与指定竞争对象，寻找和当前想法重叠的新工作。技能说明要求给出带日期的证据和相对上次扫描的变化，并用重叠信号区分可放松、需继续研究或需跟进。它不是同一仓库里的广泛相关工作检索。来源覆盖会变。适合计算机方向的定期追踪。

**适用场景：** 计算机学科研究者

**类型：** 独立 Skill

**Tags：** Literature · arXiv

**Repository：** [mikubaka88/CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [CNKI Skills](https://github.com/cookjohn/cnki-skills/tree/HEAD/skills/cnki-search)

通过 Chrome DevTools 打开知网检索页，按中英文关键词取回结果数量，以及标题、链接、作者、期刊和日期。技能说明包含验证码是否真正出现的判断。它依赖用户本人的合法访问，不能绕过知网权限。仓库未检测到许可证文件。适合已有知网权限的中文论文检索。打开某一条结果时，技能说明要求直接使用结果中的链接。

**适用场景：** 中文论文作者、高校用户

**类型：** 套件中的技能

**Tags：** Literature · CNKI

**Repository：** [cookjohn/cnki-skills](https://github.com/cookjohn/cnki-skills)

**License：** 未确认。2026-12-17 未检测到许可证文件，不表示可以复制、修改或再分发。

### [Patent Research](https://github.com/borghei/Claude-Skills/tree/HEAD/research/patent)

协助专利现有技术检索计划、按权利人、分类号和年份整理已给专利，并对照可专利性条件做初步核对，也可讨论自由实施。技能说明要求发明描述、CPC 或 IPC 分类和目标法域。这不是期刊论文检索，也不能代替专利代理师的意见。文件头写明 MIT 加 Commons Clause；仓库 SPDX 仍无法识别。

**适用场景：** 技术研究、成果转化

**类型：** 独立 Skill

**Tags：** Search · Patent

**Repository：** [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION。Skill 文件头写明 MIT + Commons Clause，这不是仓库级许可证。

### [Wenxian](https://github.com/njzjz/wenxian/tree/HEAD/skill)

把 DOI、PMID、arXiv 号或论文题名转成 BibTeX、纯文本或 Markdown 参考文献。技能说明写明查询这些标识，并需要 Python 3.10 及以上，推荐用 uv 安装。它整理的是引用条目，不是文献综述。许可证为 LGPL-3.0，再分发义务以许可证原文为准。题名中的空格需要按工具说明加引号。它不判断论文是否支持某个主张。

**适用场景：** 引用条目整理、文献库维护

**类型：** 独立 Skill

**Tags：** Search · BibTeX

**Repository：** [njzjz/wenxian](https://github.com/njzjz/wenxian)

**License：** LGPL-3.0（GitHub SPDX，2026-12-17）。再分发义务以许可证原文为准。

<a id="03-literature-review"></a>

## 03. 文献阅读与综述

收录单篇精读、跨论文比较和 PRISMA 综述写作。适合已有文献之后的阅读与综合。系统综述条目不包含统计合并，也不代替已完成的检索。

### [Critical Integrative Review](https://github.com/ozzyzhou99/critical-integrative-review-skill/tree/HEAD/write-critical-literature-review)

围绕一个问题设计批判性整合综述：比较不同传统、写主张与来源账本、综合矩阵和空白账本，并形成有边界的命题。技能说明禁止把逐篇摘要当成综述，也禁止在没有检索方案时称作系统综述。种子阅读清单不能当作代表性证据。适合理论性或方法性综述的设计和改写。

**适用场景：** 硕博论文文献综述、理论综述

**类型：** 独立 Skill

**Tags：** Review · Synthesis

**Repository：** [ozzyzhou99/critical-integrative-review-skill](https://github.com/ozzyzhou99/critical-integrative-review-skill)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Paper Analyzer](https://github.com/zsyggg/paper-craft-skills/tree/HEAD/skills/paper-analyzer)

把论文做成可分享的 HTML 长文。技能说明要求六步：取全文、查找公开代码、分析方法、选定文风、写出页面、再自查。学术文风要求用公式渲染并引用图表。代码和公式仍需对照原文。仓库未检测到许可证。适合单篇精读，不表示结论已被独立验证。学术文风对公式和图表引用有单独的最低要求。

**适用场景：** 论文精读、科研入门

**类型：** 独立 Skill

**Tags：** Review · Reading

**Repository：** [zsyggg/paper-craft-skills](https://github.com/zsyggg/paper-craft-skills)

**License：** 未确认。2026-12-17 未检测到许可证文件，不表示可以复制、修改或再分发。

### [Paper2Scroll](https://github.com/khuang9104/paper2scroll/tree/HEAD/skills/paper2scroll)

把每篇 PDF 做成一张可单独阅读的纵向图，并交付主张与证据表；多篇材料再加一到五张综合图。技能说明把准确性放在压缩和美观之前，语言可配置，默认可以中英对照。输出是阅读辅助，图中的主张仍要回原文核对。适合论文比较和组会讲解。同一研究的不同版本也各自成图，并标明关系。

**适用场景：** 论文摘要展示、文献比较

**类型：** 独立 Skill

**Tags：** Review · Comparison

**Repository：** [khuang9104/paper2scroll](https://github.com/khuang9104/paper2scroll)

**License：** MIT（GitHub SPDX，2026-12-17）

### [SLR PRISMA](https://github.com/keemanxp/slr-prisma)

按 PRISMA 2020 的二十七项清单协助撰写系统综述：纳入排除、检索策略的写法、研究筛选、偏倚风险和叙述性综合。技能说明产出期刊体例的 Word 手稿、带注释的流程图和 APA 第七版参考文献。它不包含 Meta-analysis 的统计合并，也不代替已经完成的数据库检索。清单用于逐节起草，不表示检索式已经在数据库中执行。

**适用场景：** 系统综述、范围综述

**类型：** 独立 Skill

**Tags：** Review · PRISMA

**Repository：** [keemanxp/slr-prisma](https://github.com/keemanxp/slr-prisma)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

### [Surveying Literature](https://github.com/chgagne/claude-skills-research/tree/HEAD/surveying-literature)

从稿件出发做相关工作补漏：围绕具体方法、系统或作者构造少量精确检索，并用网络搜索寻找草稿漏掉的文献；引用图谱脚本是可选的。技能说明写明空结果不等于该文献不存在，而且这是按需检索，不是内置数据库。适合检查新颖性之前，不适合代替系统综述。

**适用场景：** Related Work、研究新颖性核查

**类型：** 独立 Skill

**Tags：** Review · Related Work

**Repository：** [chgagne/claude-skills-research](https://github.com/chgagne/claude-skills-research)

**License：** MIT（GitHub SPDX，2026-12-17）

<a id="04-research-methodology"></a>

## 04. 研究方法与实验设计

收录实验设计、联合分析、临床试验方案、基金结构和 Lean 4 证明。学科边界不同。临床方案不能代替伦理审查或法规审查。

### [Clinical Trial Protocol](https://github.com/anthropics/healthcare/tree/HEAD/plugins/healthcare/skills/clinical-trial-protocol)

为药物或医疗器械起草临床试验方案，并可按技能说明检索相似试验、监管指导和已发表方案。流程分模块推进。仓库未检测到许可证。这是写作辅助，不能代替伦理审查、法规审查或申办方的责任。适合临床研究人员准备方案草稿。相似试验调研和方案正文分成可中断后继续的步骤。

**适用场景：** 临床研究人员

**类型：** 独立 Skill

**Tags：** Methods · Clinical Protocol

**Repository：** [anthropics/healthcare](https://github.com/anthropics/healthcare)

**License：** 未确认。2026-12-17 未检测到许可证文件，不表示可以复制、修改或再分发。

### [Conjoint Experiment Designer](https://github.com/scdenney/open-science-skills/tree/HEAD/plugin/skills/conjoint-design)

设计联合分析或因子化情境实验：属性结构、随机化限制、有效样本量、强迫选择或评分，以及 AMCE、边际均值和 AMIE 等估计量。技能说明会指出联合分析并不适合单一处理或无法独立随机的问题。仓库许可证无法从 SPDX 识别。适合市场、社会和政策调查的设计阶段，不分析已经导出的数据。

**适用场景：** 市场研究、社会科学、政策研究

**类型：** 独立 Skill

**Tags：** Methods · Survey Experiment

**Repository：** [scdenney/open-science-skills](https://github.com/scdenney/open-science-skills)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

### [Experimental Design](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/experimental-design)

在收集数据之前选择实验结构：随机化、区组、析因或部分析因、反应面、交叉、重复测量、整群随机和序贯设计。技能说明把样本量计算交给另一个技能，把已有数据的分析也分开。矩阵生成需要 Python 及 numpy、pandas、pydoe。不能代替伦理审批。适合实验科学、工程和医学的方案阶段。

**适用场景：** 实验科学、工程与医学科研

**类型：** 独立 Skill

**Tags：** Methods · Experiment

**Repository：** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Lean 4 Theorem Proving](https://github.com/cameronfreer/lean4-skills/tree/HEAD/plugins/lean4/skills/lean4)

编辑 Lean 4 证明、排查编译错误、在 mathlib 中查找引理、检查 sorry 和公理，并寻找反例。技能说明写明不用于 Coq、Isabelle 等其他证明助手。它依赖本机 Lean 和 mathlib，不是通用数学写作工具。适合数学和理论计算机科学中的形式化证明。它优先检索 mathlib 中已有引理，再决定是否补写证明。没有 sorry 且能编译，才表示检查器接受了这段证明。

**适用场景：** 数学、理论计算机科学

**类型：** 独立 Skill

**Tags：** Methods · Formal Proof

**Repository：** [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Grant Proposal Skill](https://github.com/borghei/Claude-Skills/tree/HEAD/research/grants)

按资助方和具体项目指南检查是否值得申请，并整理提案结构、叙事、预算和提交前的常见问题。技能说明举例政府、基金会和 SBIR 等类型，但要求以用户给出的申报书为准。文件头写明 MIT 加 Commons Clause；仓库 SPDX 无法识别。适合申请前的结构设计，不代替当年官方指南。篇幅、评审标准和预算都要回到用户给出的申报书，而不是固定模板。

**适用场景：** 项目申请、基金申请书

**类型：** 独立 Skill

**Tags：** Methods · Grant

**Repository：** [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION。Skill 文件头写明 MIT + Commons Clause，这不是仓库级许可证。

<a id="05-data-analysis"></a>

## 05. 科研数据与统计分析

收录数据字典、数据集查找、实验记录、泄漏检查和统计或计量分析。多数条目绑定特定语言或方法，不能当成通用统计软件。

### [Dataset Codebook Generator](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/generate-codebook)

为表格数据生成数据字典。技能说明支持 CSV、Excel、Parquet、Stata 和 SAS，用本地 pandas 脚本写出每个变量的类型、取值、范围和缺失，并生成 Markdown 与 JSON。编码含义无法从数据看出时标成待查，而不是猜测。数据不外传。适合定量研究和医学数据管理的第一步。可以只输出 Markdown 或 JSON，并限制分类变量展开的水平数。

**适用场景：** 定量研究、医学数据管理

**类型：** 独立 Skill

**Tags：** Data · Codebook

**Repository：** [Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Dataset Discovery](https://github.com/OpenLAIR/dr-claw/tree/HEAD/skills/dataset-discovery)

按研究任务在 Hugging Face、OpenML、GitHub 和论文来源中查找数据集，去重后给出来源、规模、许可证和链接。技能说明允许按模态和规模筛选。找到条目不等于可以训练或发表；数据集许可、个人信息和使用范围仍要单独核对。仓库 SPDX 无法识别。适合机器学习选题时寻找数据。默认在去重和排序后最多返回三十条，并列出下载量与标签。

**适用场景：** 机器学习、计算科研

**类型：** 独立 Skill

**Tags：** Data · Datasets

**Repository：** [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

### [PhD Skills: Dataset Curation](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/dataset-curation)

在训练前检查数据集的类别分布、标签共现、来源多样性和公平性，并讨论分层抽样或重采样是否可行。技能说明针对机器学习数据，不等同于社会调查的数据质量评估。它不改写论文结论。适合发现类别失衡和虚假相关。它会区分现实中本来存在的不均衡，和可能导致不公平预测的偏差。

**适用场景：** 机器学习、AI 研究

**类型：** 独立 Skill

**Tags：** Data · Machine Learning

**Repository：** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Data Leakage Audit](https://github.com/isshikiayane/research-workflow-skills/tree/HEAD/data-leakage-audit)

检查机器学习流程是否守住评价边界：训练、验证和测试的标识重叠，时间或空间泄漏，目标泄漏，重复样本，以及在划分之后才允许的预处理。技能说明要求先读分割清单和特征代码。没有发现明显问题，也不等于可以宣称没有泄漏。适合实验前和改管道之后。

**适用场景：** 机器学习、预测建模

**类型：** 独立 Skill

**Tags：** Data · Leakage

**Repository：** [isshikiayane/research-workflow-skills](https://github.com/isshikiayane/research-workflow-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Experiment Log Summarizer](https://github.com/chtc66/academic-skills/tree/HEAD/experiment-log-summarizer)

把训练日志、评价结果、超参改动和备注整理成中文实验记录：目标、改动、有数字支撑的结果、标明为推测的原因、当前最佳配置和周报摘要。技能说明禁止把缺失轮次补成已经做过，也禁止把单次波动写成稳定结论。适合实验室复盘。多次重复运行时，优先概括稳定趋势，而不是单次起伏。

**适用场景：** 实验室周报、实验过程管理

**类型：** 独立 Skill

**Tags：** Data · Experiment Log

**Repository：** [chtc66/academic-skills](https://github.com/chtc66/academic-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [PhD Skills: Compare](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/compare)

比较多次训练时，先把曲线对齐到同一步或同一轮，再区分代理指标和下游目标。技能说明会识别 Weights & Biases、Neptune、MLflow、TensorBoard 或本地结果文件。用当前轮次对基线的最终成绩会得到错误结论。比较平台可能需要相应密钥。适合消融和选模。它也会起草实验报告，并制止用进行中的轮次去比基线的最终分数。

**适用场景：** 模型实验比较、消融实验

**类型：** 独立 Skill

**Tags：** Data · Comparison

**Repository：** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [PhD Skills: Debug](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/debug)

诊断失败的机器学习实验时，先查看进程、系统日志、GPU、磁盘和检查点，再把原因写成待验证假设，并用一次小规模运行检验。技能说明反对先猜原因再改代码。这是工程排障，不是论文语言修改。适合训练发散、显存不足或进程挂起。进程、显存和磁盘属于必须先收集的证据，之后才允许写出原因。

**适用场景：** AI/ML 实验室

**类型：** 独立 Skill

**Tags：** Data · Debugging

**Repository：** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [PhD Skills: Reproduce](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/reproduce)

从 arXiv 或会议链接开始复现机器学习论文：获取论文、寻找官方代码、列出缺失的训练脚本和超参，并在数据不公开时说明用了哪个相近的公开数据集。技能说明把流程分成多个阶段，要求最后报告与论文数字的可测量差异。复现结论必须写明环境和未对齐的条件。

**适用场景：** 论文复现、计算机科研

**类型：** 独立 Skill

**Tags：** Data · Reproduction

**Repository：** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Prepare Artifacts](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/tree/HEAD/skills/prepare-artifacts)

把代码和数据整理成可提交的复现材料：工件说明、依赖和运行步骤、双盲用的匿名仓库，以及 Zenodo 与 Software Heritage 的归档提示。技能说明会对照会议的徽章类别做检查清单，但会重新核对当年规则。它不运行实验，也不代为投稿。适合系统、程序语言和机器学习会议的工件轨道。

**适用场景：** 计算机顶会投稿、开放科学

**类型：** 独立 Skill

**Tags：** Data · Artifacts

**Repository：** [ShaishavMaisuria/research-paper-lifecycle-skills](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills)

**License：** Apache-2.0（GitHub SPDX，2026-12-17）

### [Guided Statistical Analysis](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/statistical-analysis)

为已经明确的研究问题选择检验并做假设检查，涵盖 t 检验、方差分析、卡方、相关、回归、非参数和贝叶斯分析，同时计算效应量和把握度，并按 APA 体例起草结果。技能说明写明数值筛查不能证明假设成立。需要研究者确认变量和设计。运行依赖 Python 科学计算环境。

**适用场景：** 定量研究、心理/教育/医学与社会科学

**类型：** 独立 Skill

**Tags：** Data · Statistics

**Repository：** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Medical Statistical Analysis](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/analyze-stats)

为医学数据分析生成可重复的 Python 或 R 代码，并整理可发表的表图。技能说明覆盖基线表、诊断准确性、一致性、回归、生存分析、倾向评分、加权和重复测量。汇总多项研究或计算样本量不属于这一技能。读取数据前要确认没有可识别的健康信息。样本量计算和多项研究的合并不在这一技能内。

**适用场景：** 医学统计与临床研究

**类型：** 独立 Skill

**Tags：** Data · Medical Statistics

**Repository：** [Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Complex Survey Analysis (Python)](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/svy)

用 Python 包 svy 做复杂抽样分析。技能说明要求写明层、PSU 和权重，并支持泰勒线性化、平衡重复抽样、刀切法和自助法，以及调查加权广义线性模型和子总体估计。它明确写出普通加权最小二乘不能代替抽样设计。数据例子包括 NHANES 等公开调查。许可证为 LGPL-3.0。若实际使用的是 R，应改用同仓库的 survey 技能。

**适用场景：** 抽样调查、公共卫生、社会科学

**类型：** 独立 Skill

**Tags：** Data · Survey

**Repository：** [DAAF-Contribution-Community/daaf](https://github.com/DAAF-Contribution-Community/daaf)

**License：** LGPL-3.0（GitHub SPDX，2026-12-17）。再分发义务以许可证原文为准。

### [Complex Survey Analysis (R)](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/survey-r)

用 R 的 survey 包做同一类复杂抽样分析：svydesign 指定设计，再估计均值、总和、比例和调查加权回归，并可处理重复权重。技能说明写明带权重的普通 lm 不是抽样推断。它与同仓库的 Python 版 svy 对应，差别是执行语言和函数名。没有设计权重时不应使用。许可证为 LGPL-3.0。描述统计可以到分位数，回归可以到有序结果和 Cox 模型。

**适用场景：** 抽样调查、公共卫生、社会科学

**类型：** 独立 Skill

**Tags：** Data · Survey

**Repository：** [DAAF-Contribution-Community/daaf](https://github.com/DAAF-Contribution-Community/daaf)

**License：** LGPL-3.0（GitHub SPDX，2026-12-17）。再分发义务以许可证原文为准。

### [Fixest](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/fixest)

用 R 包 fixest 估计高维固定效应，包括 feols、泊松和广义线性模型，以及工具变量、双向固定效应和 Sun-Abraham 双重差分。标准误可选聚类、异方差稳健和空间形式，并用 etable 输出表格。技能说明把面板随机效应交给 plm，把 Python 用户指向 pyfixest。适合经济学回归，不代替识别假设的论证。许可证为 LGPL-3.0。

**适用场景：** 经济学、计量经济学

**类型：** 独立 Skill

**Tags：** Data · Econometrics

**Repository：** [DAAF-Contribution-Community/daaf](https://github.com/DAAF-Contribution-Community/daaf)

**License：** LGPL-3.0（GitHub SPDX，2026-12-17）。再分发义务以许可证原文为准。

<a id="06-scientific-visualization"></a>

## 06. 科研图表与可视化

收录 TikZ、Draw.io、Mermaid、生物机制图和统计图。多数交付可编辑源文件，或需要本地编译器。图示规划不等于已经完成出版级绘图。

### [Academic Figure Drawing (TikZ)](https://github.com/nanoAgentTeam/research-claw/tree/HEAD/config/.skills/figure-drawing)

为论文单独写 TikZ 源文件，编译成 PDF 或 PNG，再以插图命令放进正文。技能说明禁止把 TikZ 环境直接写进章节。作图前要选定类型，例如分类树、架构、流程或统计图，节点过多时拆图。需要本机 LaTeX。编译通过还不等于科学内容和正文一致。技能说明要求节点过多时拆成多张图，并在插入论文前做视觉检查。

**适用场景：** LaTeX 论文作者

**类型：** 独立 Skill

**Tags：** Visualization · TikZ

**Repository：** [nanoAgentTeam/research-claw](https://github.com/nanoAgentTeam/research-claw)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Biomedical Mechanism Figures](https://github.com/yiyanli123/biorender-mechanism-figures-skill/tree/HEAD/biorender-mechanism-figures)

把生物医学通路、信号机制和图文摘要规划成可读的示意图，默认用可编辑的 SVG 图标拼装，而不是直接交一张不可改的位图。技能说明允许在用户明确要求时再写图像生成提示。图中的机制需要领域核对。仓库未检测到许可证；若使用第三方图标，仍受其条款约束。

**适用场景：** 生物医学、生命科学

**类型：** 独立 Skill

**Tags：** Visualization · Biomedical

**Repository：** [yiyanli123/biorender-mechanism-figures-skill](https://github.com/yiyanli123/biorender-mechanism-figures-skill)

**License：** 未确认。2026-12-17 未检测到许可证文件，不表示可以复制、修改或再分发。

### [CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure)

先判断计算机论文的研究类型、问题和方法机制，再选择流程、架构、比较矩阵、消融矩阵或分类树。技能说明禁止机械套用左输入、中模型、右输出的三栏，除非论文确实是这种结构。它需要标题、摘要或方法段落作为输入。图的逻辑仍要和正文核对。适合人工智能和计算机论文的图示规划。

**适用场景：** 计算机论文图示设计

**类型：** 独立 Skill

**Tags：** Visualization · Figures

**Repository：** [Deepshare-Official/CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Draw.io Diagrams](https://github.com/Agents365-ai/drawio-skill/tree/HEAD/skills/drawio-skill)

生成可编辑的 draw.io 文件，而不是只导出一张图片。技能说明覆盖架构、UML、ER、时序、BPMN、网络和泳道，也可从代码、SQL 或接口描述转换。核心流程需要 Python 3；导出 PNG、SVG 或 PDF 需要本机 draw.io。适合论文中的技术路线和系统结构，导出后仍要核对文字和连线。Graphviz 只用于可选的自动布局，导出图片才需要 draw.io。

**适用场景：** 论文技术路线、系统架构、模型结构

**类型：** 独立 Skill

**Tags：** Visualization · Draw.io

**Repository：** [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Draw.io Reconstruction](https://github.com/HKUSTDial/Supervisor-Skills/tree/HEAD/others/drawio-reconstruction)

把已有的流程图、架构图、幻灯片或界面截图重建为 draw.io 文件。技能说明把视觉一致放在语义大致相似之前：文字和结构用原生元素，简单图标用 SVG，复杂部分保留裁切后的透明 PNG。脚本能打开文件不等于复刻完成。参考图的版权需要单独确认。仓库 SPDX 无法识别。

**适用场景：** 已有图示复刻、技术路线图

**类型：** 独立 Skill

**Tags：** Visualization · Draw.io

**Repository：** [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

### [Mermaid Diagram Generator](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/HEAD/skills/mermaid-diagram)

按需求生成 Mermaid 代码并做语法检查，输出到 figures 目录。技能说明列出流程、时序、类、状态、ER 和甘特等类型。含公式时要按 Mermaid 的数学写法处理。不同渲染器的结果可能不一致。适合研究流程和交互关系，不代替需要精确排版的出版级插图。技能说明还包含状态图，并提醒不同渲染器的结果可能不同。

**适用场景：** 研究流程图、研究设计示意

**类型：** 独立 Skill

**Tags：** Visualization · Mermaid

**Repository：** [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

**License：** MIT（GitHub SPDX，2026-12-17）

### [OpenTikZ](https://github.com/opentikz/opentikz/tree/HEAD/skills/using-opentikz)

在 OpenTikZ 的图标库和可编辑模板中查找神经网络、编码器、训练流程、系统框图和流程图，复制到用户自己的 LaTeX 工程里修改并编译。技能说明要求不改动库本身，除非用户正在给该仓库贡献。本地编译仍然必要。仓库 SPDX 无法识别。适合需要可改 TikZ 源文件的论文图。

**适用场景：** 神经网络结构图、流程图、系统框图

**类型：** 独立 Skill

**Tags：** Visualization · TikZ

**Repository：** [opentikz/opentikz](https://github.com/opentikz/opentikz)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

### [PaperBanana](https://github.com/dwzhu-pku/PaperBanana/tree/HEAD/skill)

根据方法章节和图注生成方法图或流程图。技能说明描述检索、规划、风格、绘制和批评这几步，输出 PNG，并可选宽高比和批评轮数。运行需要 OpenRouter 或 Google 的 API 密钥。技能文件头写 MIT-0，仓库 SPDX 为 Apache-2.0，二者不一致。生成结果仍要对照方法文本核对。默认使用较宽的画幅，批评步骤可以重复数轮，文件格式为 PNG。

**适用场景：** AI/ML 论文方法图、流程图

**类型：** 独立 Skill

**Tags：** Visualization · Method Figure

**Repository：** [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana)

**License：** Apache-2.0（GitHub SPDX，2026-12-17）。候选表记录 Skill 声明为 MIT-0，与仓库许可不一致，未逐文件复核。

### [Scientific Illustration Guide](https://github.com/wentorai/research-plugins/tree/HEAD/skills/tools/diagram/scientific-illustration-guide)

指导 graphical abstract、研究流程和系统架构的画法，并同时给出程序作图和设计工具两条路径。技能说明里的示例使用 Python 绑制组件和箭头。它提供的是构图和步骤，不是一份已经完成的出版图。科学关系仍要由作者确认。适合动笔前确定图的阅读顺序。示例把普通组件和数据库画成不同形状，并导出 PDF。

**适用场景：** 论文插图、科研示意图

**类型：** 独立 Skill

**Tags：** Visualization · Illustration

**Repository：** [wentorai/research-plugins](https://github.com/wentorai/research-plugins)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Figures4Papers](https://github.com/ChenLiu-1996/figures4papers/tree/HEAD/scientific-figure-making)

用 Matplotlib 画适合论文、幻灯片和报告的柱图、趋势、散点、热图和多面板图，并按该仓库的字体、配色和导出习惯输出 PDF、SVG 或高分辨率图。技能说明排除交互式网页图、纯探索作图，以及以 Illustrator 为主的信息图。应保留绘图代码和数据来源。仓库 SPDX 无法识别。它不用于三维图、地理图，或以设计软件为主的信息图。

**适用场景：** AI 会议和期刊绘图

**类型：** 独立 Skill

**Tags：** Visualization · Matplotlib

**Repository：** [ChenLiu-1996/figures4papers](https://github.com/ChenLiu-1996/figures4papers)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

<a id="07-academic-writing"></a>

## 07. 学术论文写作

收录面向 CCF 会议、经济学论文和目标期刊风格的写作技能。它们约束论证和证据边界，不代替作者对结果和结论负责。

### [CCF Paper Writer](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-paper-writer)

起草、修改、压缩 CCF 会议论文的正文，并可改成演示文稿用的文字。技能说明要求保留用户给出的问题、机制、设定、测量、引用键和结论，除非研究本身被授权修改。审稿意见和回复信属于同仓库的其他技能。会议模板以当年官方指南为准。适合计算机会议论文的文字阶段。

**适用场景：** 计算机学科论文写作

**类型：** 独立 Skill

**Tags：** Writing · Conference Paper

**Repository：** [mikubaka88/CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Econ Writing Skill](https://github.com/hanlulong/econ-writing-skill/tree/HEAD/skills/econ-write)

按一批经济学写作指南改写论文，覆盖应用实证、理论、结构和混合类型，以及摘要、引言、结果和文献综述等部分。技能说明要求保留作者的含义和贡献，并写明读者是非本方向的经济学博士。它也提到 LaTeX 和审稿回复，但规则来自经济学传统，不宜当成通用写作标准。

**适用场景：** 经济学、计量经济学论文

**类型：** 独立 Skill

**Tags：** Writing · Economics

**Repository：** [hanlulong/econ-writing-skill](https://github.com/hanlulong/econ-writing-skill)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Journal Adapt Writing Skill](https://github.com/wantongc/journal-adapt-writing-skill/tree/HEAD/skill)

用目标期刊或领域的参考论文观察写作习惯，再逐节修改稿件。技能说明分成构建临时写作规则和执行修改两段，并禁止新增事实、数据、引文，也禁止改动公式、数值和引用键。语料不能被改写成新的主张。适合投稿前的表达调整，不适合改变研究结论。

**适用场景：** 期刊投稿前语言和风格调整

**类型：** 独立 Skill

**Tags：** Writing · Journal

**Repository：** [wantongc/journal-adapt-writing-skill](https://github.com/wantongc/journal-adapt-writing-skill)

**License：** MIT（GitHub SPDX，2026-12-17）

<a id="08-academic-editing"></a>

## 08. 学术编辑与语言优化

本类目前只有一条基于公开论文语料的英文学术文体技能。中文润色和审稿回复主要在综合套件中，这里不另造未核对的项目。

### [academic-writing-skill（509 篇论文语料）](https://github.com/felixschrimpff/academic-writing-skill)

对照五百零九篇开放获取论文测得的写作习惯，修改研究报告、论文章节、学位论文或技术报告，使句子更接近已发表文章，而不是助手草稿。技能说明按材料判断六个学科家族，再读取相应规则。语料没有放进 ScholarKit，其版权独立。本页不把它描述成规避文本检测的工具。仓库许可证为 MIT。

**适用场景：** 英文学术写作、科研表达

**类型：** 独立 Skill

**Tags：** Editing · Academic Style

**Repository：** [felixschrimpff/academic-writing-skill](https://github.com/felixschrimpff/academic-writing-skill)

**License：** MIT（GitHub SPDX，2026-12-17）。论文语料的版权另计，本仓库未收录语料。

<a id="09-paper-review"></a>

## 09. 论文审查与投稿

收录引用核验和会议海报制作。核验不能证明解释正确。海报是投稿材料，不是同行评审，也不能代替审稿回复。

### [claimcite](https://github.com/wasabihu/claimcite/tree/HEAD/skills/claimcite)

核对草稿中的 DOI、PMID、arXiv 号、引文是否与题名和年份相符、撤稿状态，以及没有链到文献的参考文献。技能说明提供不需要 API 密钥的命令行，也可以选 MCP。它能发现不存在或已撤稿的条目，不能证明作者对文献的解释正确。适合投稿前的引用审查。也可以检查稿件末尾没有标识符的参考文献条目。

**适用场景：** 论文引用审校、参考文献核验

**类型：** 独立 Skill

**Tags：** Review · Citation

**Repository：** [wasabihu/claimcite](https://github.com/wasabihu/claimcite)

**License：** MIT（GitHub SPDX，2026-12-17）

### [Conference Poster Builder](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/pptx-posters)

用作者已经确认的本地内容和素材，生成单页、无宏的 PowerPoint 海报，并检查尺寸、打印、无障碍和素材来源。技能说明要求内容以本地 JSON 给出，不调用图像服务或网络。缺作者、资助、图表许可或会议尺寸时会停止而不是猜测。这是海报文件，不是同行评审。本地校验不能代替作者对打印效果和无障碍阅读的目视确认。

**适用场景：** 学术会议 Poster 制作

**类型：** 独立 Skill

**Tags：** Review · Poster

**Repository：** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

<a id="10-thesis-and-formatting"></a>

## 10. 学位论文与论文排版

收录参考文献格式、中文 Word 和中文学位论文 LaTeX。需要相应的 API 或排版程序。学校和期刊模板以当年官方规定为准。

### [Qinyan Citation](https://github.com/LeonChaoX/qinyan-academic-skills/tree/HEAD/skills/%E6%B2%81%E8%A8%80%E5%AD%A6%E6%9C%AFskills/qinyan-citation)

先用沁言学术接口检索文献，再按 GB/T 7714、IEEE、APA、MLA、Chicago 或 Harvard 生成参考文献。技能说明按语种和学科在万方、Google Scholar、PubMed 和 arXiv 之间选择数据源。缺卷期、页码或 DOI 时必须保留省略，禁止编造。需要 QINYAN_API_KEY。适合中英文稿件的引用格式，不代替人工核对。中文检索优先万方，英文优先 Google Scholar，医学优先 PubMed，计算机优先 arXiv。

**适用场景：** 中文和英文论文作者

**类型：** 独立 Skill

**Tags：** Formatting · Citation

**Repository：** [LeonChaoX/qinyan-academic-skills](https://github.com/LeonChaoX/qinyan-academic-skills)

**License：** MIT（GitHub SPDX，2026-12-17）

### [DOCX Skill for Chinese Papers](https://github.com/gostyan/docx-skill-4-cn-paper/tree/HEAD/docx-editor-cn)

创建和修改中文学术 Word 文档，包括三线表和由公式文本插入的公式块，也能读取修订和批注。技能说明用脚本解包 DOCX、调用 pandoc，并可用 LibreOffice 做格式转换。文件头写明专有许可，而 2026-12-17 的仓库 SPDX 为 MIT，二者不一致，以 LICENSE.txt 为准。学校模板的分页和目录仍需实测。旧式 doc 需要先转换。三线表和公式是在解包后的 XML 中插入的。

**适用场景：** 中文毕业论文、开题报告和学术文档

**类型：** 独立 Skill

**Tags：** Formatting · DOCX

**Repository：** [gostyan/docx-skill-4-cn-paper](https://github.com/gostyan/docx-skill-4-cn-paper)

**License：** 仓库 GitHub SPDX 为 MIT（2026-12-17）。Skill 文件头写明 Proprietary，以 LICENSE.txt 为准。

### [LaTeX Thesis (Chinese)](https://github.com/bahayonghang/academic-writing-skills/tree/HEAD/academic-writing-skills/latex-thesis-zh)

处理已经存在的中文学位论文 LaTeX 工程：XeLaTeX 或 LuaLaTeX 编译诊断、GB/T 7714、公式断行、章节结构和盲审隐去个人信息。技能说明也包含学位论文评阅意见的台账和逐条回复，但不用于期刊审稿回复或答辩幻灯片。学校规范因校而异，说明中的例子不能当成统一模板。仓库 SPDX 无法识别。

**适用场景：** 中文硕博学位论文

**类型：** 独立 Skill

**Tags：** Formatting · LaTeX

**Repository：** [bahayonghang/academic-writing-skills](https://github.com/bahayonghang/academic-writing-skills)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION，无法识别具体许可证。

<a id="11-research-collections"></a>

## 11. 综合套件与索引

收录多技能套件、静态索引和每日发现榜。它们用于浏览成组资源。索引不能执行科研任务，仓库自称的数量也未经本页逐项验证。

### [awesome-research-skills（156 项索引）](https://github.com/neverbiasu/awesome-research-skills)

这是按科研阶段排列的资源索引，不是一个可执行技能。仓库首页写明当前收录一百五十八个目录，每条对应一个 SKILL.md，并记录许可证、最近提交和是否需要网络或凭证。索引自己的许可证是 CC0-1.0，不覆盖被列出的项目。首页还写明部分条目做过人工走查；本页没有重复那次审核。适合按阶段发现技能。

**适用场景：** 网站内容发现、持续同步

**类型：** 资源索引

**Tags：** Index · Research Skills

**Repository：** [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills)

**License：** CC0-1.0（GitHub SPDX，2026-12-17）。只覆盖该索引仓库，不覆盖被收录项目。

### [awesome-academic-skills（43 项目录）](https://github.com/cosen1024/awesome-academic-skills)

这是一份可机器读取的学术技能索引，不是单项技能。仓库说明当前保留四十三个高置信条目，按选题到审稿回复的十三个环节排列，并要求能定位到 SKILL.md 或套件入口。它写明核实指的是核对公开入口和安装说明，不是运行测试，也不构成质量保证。索引仓库为 MIT，不覆盖条目本身的许可证。

**适用场景：** 严选入库、补全验证字段

**类型：** 资源索引

**Tags：** Index · Academic Skills

**Repository：** [cosen1024/awesome-academic-skills](https://github.com/cosen1024/awesome-academic-skills)

**License：** MIT（GitHub SPDX，2026-12-17）。只覆盖该索引仓库，不覆盖被收录项目。

### [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

这是面向多学科的大型技能套件。仓库介绍显示约一百七十七项技能，并提到大量学科数据库和科学软件。假设生成、科学构思、实验设计、统计分析和会议海报已在前面按各自的技能文件单独介绍。其余子技能本次没有逐项打开，不能把仓库总数当成已经核验的能力。仓库许可证为 MIT，子目录可能另有声明。

**适用场景：** 理工医农多学科科研

**类型：** 多 Skill 套件

**Tags：** Suite · Scientific Skills

**Repository：** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License：** MIT（GitHub SPDX，2026-12-17）。这是仓库级许可，子技能未逐项复核。

### [academic-research-skills](https://github.com/Imbad0202/academic-research-skills)

仓库介绍把它写成从研究到发表的一套技能，包含论文结构、写作、审稿、回复和定稿等模式，并标有 DOI。许可证是 CC BY-NC 4.0：本次已读 LICENSE 正文，GitHub SPDX 仍为 NOASSERTION。非商业条款不允许把内容再打包分发。本页只放链接。安装方式和各模块是否适合某个学科，以原仓库为准。首页写明研究者保留决定权，安装方式也以原仓库的说明为准。

**适用场景：** 科研团队、论文写作与评审

**类型：** 多 Skill 套件

**Tags：** Suite · Writing and Review

**Repository：** [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills)

**License：** CC BY-NC 4.0。2026-12-17 已阅读 LICENSE 正文；GitHub SPDX 为 NOASSERTION。仅链接，不转载。

### [nature-skills](https://github.com/Yuan1z0825/nature-skills)

仓库介绍面向论文阅读、写作、润色、绘图、引用、评审和回复，首页徽章写明约二十四项技能，并单独强调润色和科研图。本次没有逐项打开这些技能，因此只转述仓库介绍，不把每一项写成已核对能力。仓库级许可证为 Apache-2.0。安装方式在原仓库中分客户端说明。首页徽章中的技能数量不是本页逐项打开后的核对结果。

**适用场景：** 高水平期刊作者、科研团队

**类型：** 多 Skill 套件

**Tags：** Suite · Writing and Review

**Repository：** [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)

**License：** Apache-2.0（仓库 LICENSE，2026-12-17）。子技能未逐项复核。

### [academic-researcher](https://github.com/SiluPanda/academic-researcher)

仓库入口是一份技能说明，覆盖会议或期刊论文、文献综述和学位论文，采用 IMRaD，引用以 IEEE 为主、APA 为辅，并可输出 LaTeX。技能说明禁止引用未核对题名、作者、出处和 DOI 的文献，并要求区分预印本和同行评审。本次看到的是这一份说明，没有把它拆成多项已分别运行的技能。仓库 SPDX 为 MIT。技能说明把来源日志和 BibTeX 写成引用的依据，禁止编造未定位的文献。

**适用场景：** 多类型研究人员

**类型：** 多 Skill 套件

**Tags：** Suite · Academic Writing

**Repository：** [SiluPanda/academic-researcher](https://github.com/SiluPanda/academic-researcher)

**License：** MIT（GitHub SPDX，2026-12-17）。这是仓库级许可，子技能未逐项复核。

### [academic-writer-skills](https://github.com/muhammad1438/academic-writer-skills)

仓库 README 列出二十七项写作技能，包括摘要、学术语言、论证、引文格式、语法、文献综述和与人工智能使用披露相关的条目，并写明可用于 Claude Code、Gemini CLI 和 Cursor。表中的数量是仓库自述，本次没有逐项打开。仓库 SPDX 为 MIT，只表示仓库级许可。适合英文论文写作的分工，不表示每一项都已测试。表格中出现摘要、论证、引文格式和语法等分工，本次只核对了这份清单。

**适用场景：** 论文写作与英文润色

**类型：** 多 Skill 套件

**Tags：** Suite · Academic Writing

**Repository：** [muhammad1438/academic-writer-skills](https://github.com/muhammad1438/academic-writer-skills)

**License：** MIT（GitHub SPDX，2026-12-17）。这是仓库级许可，子技能未逐项复核。

### [thesis-skills](https://github.com/xiaou61/thesis-skills)

面向已经有程序、数据库或接口证据的本科系统设计论文。技能说明要求从学校模板和项目事实写起，再生成章节、Visio 图和三线表，并用脚本检查最终 DOCX 的字数和结构。它不适用于没有这些材料时自由发挥。仓库未检测到许可证文件。各校字数和格式以当年模板为准。是否完成要以当前 DOCX 的脚本检查为准，不能沿用上一稿的结果。

**适用场景：** 本科/硕士毕业论文

**类型：** 多 Skill 套件

**Tags：** Suite · Thesis

**Repository：** [xiaou61/thesis-skills](https://github.com/xiaou61/thesis-skills)

**License：** 未确认。2026-12-17 未检测到许可证文件，不表示可以复制、修改或再分发。

### [academic-paper-skill / PaperCraft](https://github.com/kioiskio/academic-paper-skill)

技能说明列出七个模块，覆盖问题界定、系统检索、方法、IMRaD 写作、APA 7、IEEE 和 GB/T 7714、投稿信、逐点修改回复、学位论文结构和答辩演示。它同时提到英文 SCI 和中文学位论文，并设置完整性中止，禁止编造引文和数据。本次依据的是这份总说明，没有逐模块运行。仓库 SPDX 为 MIT。说明写明模块按需加载，并列出 Cursor、Claude Code 和 Codex 等客户端。缺少证据时会停止，而不是继续编造。

**适用场景：** 科研入门、硕博论文

**类型：** 多 Skill 套件

**Tags：** Suite · Academic Writing

**Repository：** [kioiskio/academic-paper-skill](https://github.com/kioiskio/academic-paper-skill)

**License：** MIT（GitHub SPDX，2026-12-17）。这是仓库级许可，子技能未逐项复核。

### [research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)

仓库自称有二百八十余项技能，范围从问题、文献、假设、实验和分析到写作、引用检查和同行评审，并提到人工智能、生物、化学、医学和物理。这个数字是仓库介绍中的计数，本次没有逐项审计，也不能当成质量证明。LICENSE 文件开头为 MIT，同日 GitHub SPDX 为 NOASSERTION。第三方子目录以原声明为准。仓库给出了安装命令，本页没有执行安装，也没有抽查具体技能入口。

**适用场景：** 跨学科科研、Agent 应用

**类型：** 多 Skill 套件

**Tags：** Suite · Research Skills

**Repository：** [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)

**License：** LICENSE 文件开头为 MIT（2026-12-17 已读）；同日 GitHub SPDX 为 NOASSERTION。

### [open-scholar-skill](https://github.com/joshzyj/open-scholar-skill)

仓库介绍面向社会科学期刊写作，从文献综合、研究问题到可投稿稿件，并包含定性编码和数据安全钩子。README 写明学术、教育和非商业研究可以使用，商业使用需要另行许可；GitHub SPDX 为 NOASSERTION。部分命令需要初始化钩子或凭证。本次没有逐项运行其中的技能。引用该项目时，其首页要求引用指定论文。首页同时要求使用者披露人工智能参与了哪些研究步骤。

**适用场景：** 系统综述、定性研究

**类型：** 多 Skill 套件

**Tags：** Suite · Review

**Repository：** [joshzyj/open-scholar-skill](https://github.com/joshzyj/open-scholar-skill)

**License：** 未确认。2026-12-17 GitHub SPDX 为 NOASSERTION。README 写明学术和非商业研究可用，商业使用需另行许可。

### [Research Paper Writing Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)

仓库说明目前提供一个论文写作技能包，材料主要整理自彭思达公开的研究笔记，并改写成可复用步骤。它覆盖摘要、引言、方法、实验和结论的起草或改写，以及段落逻辑、主张与证据是否对齐、投稿前的自审。这不是一组已经逐项核验的独立技能。仓库 SPDX 为 MIT。使用前应同时看原来源的说明。章节指南放在仓库的 references 目录，本页没有复制那些笔记。

**适用场景：** 英文论文作者

**类型：** 多 Skill 套件

**Tags：** Suite · Paper Writing

**Repository：** [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)

**License：** MIT（GitHub SPDX，2026-12-17）。这是仓库级许可，子技能未逐项复核。

### [claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer)

这是与 scientific-agent-skills 不同的仓库。首页把它介绍为研究和写作工具，可生成论文、报告、海报、基金申请和文献综述，并写到实时文献检索。这些能力来自仓库介绍，本次没有逐项核验检索或成稿质量。PyPI 包名为 scientific-writer。仓库 README 标为 MIT。它不包含前面已经单独列出的五个 K-Dense 技能。文献检索和成稿质量来自仓库介绍，本页没有另行验证。

**适用场景：** 科研论文作者

**类型：** 多 Skill 套件

**Tags：** Suite · Scientific Writing

**Repository：** [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer)

**License：** MIT（GitHub SPDX，2026-12-17）。这是仓库级许可，子技能未逐项复核。

### [awesome-academic-research-skills 动态排名](https://github.com/kael-odin/awesome-academic-research-skills)

这是每日更新的发现榜，不是可执行技能。仓库说明用技能和学术两组信号过滤 GitHub 仓库，按近期星标变化排名，并提供网页、JSON 和 CSV。页面徽章会写当日仓库数和最低星标，那些数字只用于发现。星标不是质量或学术可靠性的证据。索引仓库为 MIT，不覆盖上榜项目的许可证。

**适用场景：** 监控新项目和活跃度

**类型：** 资源索引

**Tags：** Index · Discovery

**Repository：** [kael-odin/awesome-academic-research-skills](https://github.com/kael-odin/awesome-academic-research-skills)

**License：** MIT（GitHub SPDX，2026-12-17）。只覆盖该索引仓库，不覆盖被收录项目。

### [awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills)

这是另一份按科研生命周期排列的双语索引，与 cosen1024 的同名目录不是同一个仓库。首页徽章写明技能数和分类数，并为条目标注许可证以及是否需要网络或钩子。CC0-1.0 只覆盖这份索引。徽章上的数量是该仓库的标注，本页没有复核每一条。适合按阶段浏览，不能把索引本身当成一项研究技能。

**适用场景：** 浏览另一份学术 Skills 目录

**类型：** 资源索引

**Tags：** Index · Academic Skills

**Repository：** [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills)

**License：** CC0-1.0（GitHub SPDX，2026-12-17）。只覆盖该索引仓库，不覆盖被收录项目。


<a id="how-to-choose"></a>

## 如何选择

- 文献检索：优先选择写明数据库、检索接口或具体信息源的项目，并确认是否需要登录或密钥。
- 文献综述：看它是否保留证据来源，以及能否比较研究，而不是只生成一段摘要。
- 数据分析：确认输入格式、依赖的软件和它实际使用的统计或实验方法。
- 学术写作：看它是否针对论文结构、学科或目标期刊，而不是一条通用写作指令。
- 论文格式：确认它是否支持目标期刊或学校的模板。当年官方规定优先于技能中的示例。

项目之间的能力和维护状态差别很大。安装前请阅读原始文档。

<a id="contribution"></a>

## 贡献

如果发现与科研、论文、研究分析或学术写作直接相关的 Skill，可以提交：

- 项目名称
- GitHub 地址
- 功能简介，并说明依据的是哪一份仓库文档
- 建议分类（本页 01–11 类）
- 许可证，以及它写在哪个文件里

请不要提交与学术研究无关的通用工具。索引请标明它是索引，不要把它写成可执行技能。

提交方式见 [CONTRIBUTING.md](CONTRIBUTING.md)。

<a id="license"></a>

## 许可与声明

收录项目的著作权归原作者和原仓库所有。功能、许可证、使用限制和维护状态以原始仓库为准。ScholarKit 不代表这些项目的官方团队。

没有写明许可证的项目，不能默认允许复制、修改或再分发。条目标注的 SPDX 来自 2026-12-17 的 GitHub API，只表示当时检测到的仓库级许可。Skill 文件头与仓库许可证不一致时，以页面中写明的冲突为准。`Imbad0202/academic-research-skills` 为 CC BY-NC 4.0，本仓库只放链接。本仓库根目录尚未选择许可证，详见 [LICENSING.md](LICENSING.md)。

本仓库中的 `skills/` 和 `prompts/` 是本地整理的流程说明和写作指令，不是上面列出的第三方项目。
