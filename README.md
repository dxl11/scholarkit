<p align="center">
  <img src="assets/logo.svg" alt="ScholarKit" width="88" height="88" />
</p>

<h1 align="center">ScholarKit</h1>

<p align="center">Academic Research &amp; Writing Agent Skills Toolkit</p>

<p align="center">模块化科研与学术写作 Agent Skills 工具包</p>

<p align="center">
  ScholarKit 把科研任务拆成可调用的 Skills，并配有可复用的写作指令与工作流，用于选题、文献、研究设计、分析和论文修改。
</p>

<p align="center">
  <img alt="22 个阶段 Skill" src="https://img.shields.io/badge/skills-22%20stages-159B8D?style=flat-square" />
  <img alt="中文和英文" src="https://img.shields.io/badge/languages-zh%20%7C%20en-173B37?style=flat-square" />
  <a href="LICENSING.md"><img alt="尚未选择根许可证" src="https://img.shields.io/badge/license-not%20selected-6D7C77?style=flat-square" /></a>
</p>

<p align="center">
  <a href="#快速开始"><strong>快速开始</strong></a>
  &nbsp;·&nbsp;
  <a href="#科研能力">能力</a>
  &nbsp;·&nbsp;
  <a href="#使用示例">示例</a>
  &nbsp;·&nbsp;
  <a href="#浏览-skills">Skills</a>
  &nbsp;·&nbsp;
  <a href="README.en-US.md">English</a>
</p>

## ScholarKit 是什么

ScholarKit 让一项研究按阶段推进，而不是把所有工作塞进一条指令。Skill 负责判断任务、列出缺口并检查结果。Prompt 是某一步可复用的具体指令。References 记录方法和引用边界。Scripts 检查本地文件，例如 CSV、DOI 字符串、BibTeX 和 Markdown 标题。

路由器只调用与当前任务相称的 Skill。没有读过的文献不会被写成综述，没有统计输出也不会被写成结果。

它不会替你完成论文，不会登录付费数据库，也不会编造文献、统计、访谈或审批。

## 科研能力

### 研究构思

选题、问题、空白与假设。

先把方向收成做得完的题目，再写成与设计相称的问题。研究空白只根据你提供的文献来写。

[research-topic](skills/research-topic/SKILL.md) · [research-question](skills/research-question/SKILL.md) · [research-gap](skills/research-gap/SKILL.md)

### 文献研究

检索、阅读、证据与综述。

生成中英文检索方案，从你附上的论文提取证据矩阵，再写成主题综述或系统综述。命中数不会被编造。

[literature-search](skills/literature-search/SKILL.md) · [literature-reading](skills/literature-reading/SKILL.md) · [literature-review](skills/literature-review/SKILL.md) · [systematic-review](skills/systematic-review/SKILL.md)

### 研究方法

研究设计、实验、问卷与样本量输入。

选择设计、写实验方案，或起草问卷和访谈提纲。样本量在计算所需的数字齐备之前，只保留输入清单。

[research-design](skills/research-design/SKILL.md) · [experimental-design](skills/experimental-design/SKILL.md) · [questionnaire-design](skills/questionnaire-design/SKILL.md)

### 数据与图表

统计、定性分析与科研图。

检查 CSV，或解释你已经跑出的软件结果。编码只使用你提供的转录。图只依据这些结果来规定。

[statistical-analysis](skills/statistical-analysis/SKILL.md) · [qualitative-analysis](skills/qualitative-analysis/SKILL.md) · [research-visualization](skills/research-visualization/SKILL.md)

### 学术写作

学位论文、章节、润色、翻译与文本质量。

安排章节职责，起草一个部分，修改语言或翻译。文本质量工作会先诊断空泛论证，再决定是否改写。

[thesis-writing](skills/thesis-writing/SKILL.md) · [academic-writing](skills/academic-writing/SKILL.md) · [academic-editing](skills/academic-editing/SKILL.md) · [academic-translation](skills/academic-translation/SKILL.md) · [academic-text-quality](skills/academic-text-quality/SKILL.md)

### 审查与发表

引用、审查、回复与格式。

检查参考文献字段，审查逻辑和方法，回复真实的审稿意见，并按你提供的模板核对格式。

[citation-verification](skills/citation-verification/SKILL.md) · [manuscript-review](skills/manuscript-review/SKILL.md) · [response-to-reviewers](skills/response-to-reviewers/SKILL.md) · [latex-formatting](skills/latex-formatting/SKILL.md)

## 快速开始

下面两条命令需要 Python 3.6 或更高版本，并且只使用标准库。`scripts/self_check.py` 使用带 `capture_output` 的 `subprocess.run`，因此需要 Python 3.7 或更高版本。重新生成外部来源目录时才需要 `openpyxl` 和那份工作簿，安装本身不需要。

```bash
git clone https://github.com/dxl11/scholarkit.git
cd scholarkit
```

```bash
python scripts/sync_agent_skills.py
python scripts/validate_skills.py
```

`sync_agent_skills.py` 把 `skills/` 中的每个 Skill 复制到 `.cursor/skills`、`.claude/skills` 和 `.agents/skills`。这三个目录是相应 Agent 文档中的发现位置。克隆下来的仓库已经带有这些副本；修改 Skill 之后再运行一次。

`validate_skills.py` 检查前置信息、必要章节、文件链接，以及三份副本是否与规范文本一致。本仓库这次检查的结果是 `OK skills=23`，即 22 个阶段 Skill 加根目录路由器。这是文件检查，不能证明某个 Agent 进程已经加载了它们。

在 Agent 中打开本仓库，一次只提出一个阶段，并提供该阶段要求的材料。路由器是 [SKILL.md](SKILL.md)。

```text
我是教育学硕士，方向是课堂反馈。
我只有一学期和一份公开问卷，没有内部数据。
请使用 research-topic，给出不超过三个做得完的题目，
并标明新颖性尚未检索。
```

`python scripts/sync_agent_skills.py --user` 会额外复制到当前用户的个人 Skill 目录。仓库自检没有执行这条命令。

## 浏览 Skills

下面每个名称都是一个带独立流程的目录。打开文件可以看到输入、步骤和预期输出。

路由器 [SKILL.md](SKILL.md) 只选择最少的一组 Skill。缺少论文、数据或审稿意见时，它会停下来要你补充。

### 研究规划

[research-topic](skills/research-topic/SKILL.md) 按时间和材料比较做得完的题目。

[research-question](skills/research-question/SKILL.md) 写成一个主问题，以及设计能够支持的假设。

[research-gap](skills/research-gap/SKILL.md) 把空白系到你已经拥有的论文或笔记上。

[research-design](skills/research-design/SKILL.md) 选择设计，并写明它允许什么样的结论。

### 文献研究

[literature-search](skills/literature-search/SKILL.md) 写中英文检索方案，不直接查询数据库。

[literature-reading](skills/literature-reading/SKILL.md) 从你附上的论文建立证据矩阵。

[literature-review](skills/literature-review/SKILL.md) 把矩阵写成按主题组织的综述。

[systematic-review](skills/systematic-review/SKILL.md) 写方案，或记录你提供的 PRISMA 计数。

### 方法与数据

[experimental-design](skills/experimental-design/SKILL.md) 写因素、对照，以及样本量计算仍缺的输入。

[questionnaire-design](skills/questionnaire-design/SKILL.md) 起草题目或访谈提纲，不把新量表称为已验证。

[statistical-analysis](skills/statistical-analysis/SKILL.md) 检查 CSV，或解释你已经跑出的结果。

[qualitative-analysis](skills/qualitative-analysis/SKILL.md) 编码你提供的转录，不编造引语。

[research-visualization](skills/research-visualization/SKILL.md) 依据已有结果规定图或 Mermaid 流程。

### 学术写作

[thesis-writing](skills/thesis-writing/SKILL.md) 规定每一章的职责，不假设某一所学校的模板。

[academic-writing](skills/academic-writing/SKILL.md) 用你提供的材料起草一个章节。

### 学术修改与质量

[academic-editing](skills/academic-editing/SKILL.md) 修改语言，同时锁定数字、引用和结论。

[academic-translation](skills/academic-translation/SKILL.md) 在中文和英文之间翻译，不增加发现。

[academic-text-quality](skills/academic-text-quality/SKILL.md) 先诊断空泛文字，再按证据修改。

### 审查与格式

[citation-verification](skills/citation-verification/SKILL.md) 检查 DOI 语法和 BibTeX 字段。语法通过不等于文献真实存在。

[manuscript-review](skills/manuscript-review/SKILL.md) 审查论证、方法和一致性，不代替期刊决定。

[response-to-reviewers](skills/response-to-reviewers/SKILL.md) 回复你粘贴的意见。没做的工作保持未完成。

[latex-formatting](skills/latex-formatting/SKILL.md) 按你提供的模板检查结构。

## ScholarKit 如何工作

```mermaid
flowchart TD
  task[用户任务] --> router[ScholarKit 路由器]
  router --> skill[相关 Skill]
  skill --> support[指令、参考资料或脚本]
  support --> output[结构化结果]
```

一次任务不会调用全部 22 个 Skill。路由器先确定阶段；任务较长时，再规定上一步的输出如何成为下一步的输入。阅读产生的矩阵，才是综述可以使用的材料。分析产生的数字，才是结果章可以引用的数字。

论文、数据或审稿意见缺失时，Skill 列出缺口并等待，不用记忆把缺口补上。

下一节是研究阶段地图。这张图只说明 Agent 如何处理一次任务。

## 使用示例

### 1. 确定硕士论文选题

**情境。** 在宣称创新之前，先把题目收窄到做得完。

**输入。** 学位、方向、时间和你实际拥有的材料。

**Skill。** [research-topic](skills/research-topic/SKILL.md)

**示例指令。**

```text
我是教育学硕士，研究课堂反馈。
我有一学期和一份公开问卷。
请使用 research-topic，给出不超过三个可完成的题目，
并标明新颖性尚未检索。
```

**预期输出。** 比较表、最多三个推荐、需要缩小的题目，以及下一步 Skill。不会声称该题目在文献中无人做过。

### 2. 把多篇论文整理成证据矩阵

**情境。** 比较你已经拿到的一组论文。

**输入。** 论文或笔记。只有题名时，不能写成发现。

**Skill。** [literature-reading](skills/literature-reading/SKILL.md)。需要成文时，再使用 [literature-review](skills/literature-review/SKILL.md)。

**示例指令。**

```text
只阅读我附上的论文。
建立证据矩阵，字段包括目的、方法、数据、发现和限度。
不要添加我的文件里没有的论文或页码。
```

**预期输出。** 每篇已提供文献一行，冲突并排列出，并说明综述可以使用的材料边界。

### 3. 撰写系统综述方案

**情境。** 写研究方案，或记录一次已经执行的检索。

**输入。** 问题、你能访问的数据库。只有检索已经发生时才提供命中数。

**Skill。** [systematic-review](skills/systematic-review/SKILL.md)

**示例指令。**

```text
请为这个问题起草系统综述方案。
我还没有执行检索。
所有命中数留空，不要画一张已经完成的 PRISMA 流程图。
```

**预期输出。** 带纳入排除规则的方案，以及空白计数表。不会使用“综述已经完成”的口气。

### 4. 根据真实数据做统计分析

**情境。** 解释你自己跑出的数据或软件输出。

**输入。** CSV、数据字典，或完整的统计输出。只有研究问题不算结果。

**Skill。** [statistical-analysis](skills/statistical-analysis/SKILL.md)

**示例指令。**

```text
这是 CSV 和研究问题。
请用 scripts/inspect_csv.py 检查文件。
如果我没有粘贴软件输出，就停在分析计划。
不要编造估计值或 p 值。
```

**预期输出。** 数据检查，以及分析计划或从你提供的输出转写的结果段。

### 5. 撰写讨论章节

**情境。** 解释已经报告的发现。

**输入。** 结果、准备对话的文献，以及你接受的限度。

**Skill。** [academic-writing](skills/academic-writing/SKILL.md)

**示例指令。**

```text
请根据下面的结果和文献起草讨论。
不要加入这些材料里没有的发现、引用或机制。
```

**预期输出。** 讨论草稿、仍缺的证据，以及没有超出结果的句子。

### 6. 检查论文逻辑和研究方法

**情境。** 看稿件是否回答了自己的问题。

**输入。** 稿件。审查方法需要方法部分；核对一致性需要摘要、结果和结论。

**Skill。** [manuscript-review](skills/manuscript-review/SKILL.md)

**示例指令。**

```text
请审查这篇稿件的问题、设计、证据和一致性。
把致命问题与措辞问题分开。
不要给出录用或拒稿建议。
```

**预期输出。** 对论文的简短复述，以及指向稿件原文、按严重程度排列的意见。

<details>
<summary>另外两项任务</summary>

语言润色使用 [academic-editing](skills/academic-editing/SKILL.md)。段落空泛、换成别的题目也成立时，使用 [academic-text-quality](skills/academic-text-quality/SKILL.md)。回复审稿使用 [response-to-reviewers](skills/response-to-reviewers/SKILL.md)，并且必须有意见原文。没有完成的实验保持未完成。

</details>

## 完整科研流程

```mermaid
flowchart LR
  topic[研究选题] --> questions[研究问题]
  questions --> search[文献检索]
  search --> review[文献综述]
  review --> design[研究设计]
  design --> analysis[数据分析]
  analysis --> writing[学术写作]
  writing --> quality[质量审查]
  quality --> submission[投稿]
```

研究不必严格按这条线进行。从你当前所处的阶段开始。设计可以早于完整综述，修改也可以回到数据。路由器应跟随你的材料，而不是跟随这张图。

## 可复用指令库

Skill 按任务读取单条指令，不需要一次加载整项目录。

| 集合 | 仓库中的位置 | 用途 |
| --- | --- | --- |
| 10 套中英手册，20 个文件 | `prompts/01-topic-selection` 至 `prompts/09-final-review` | 按阶段使用的长篇写作手册 |
| 64 条写作指令 | `prompts/library/writing` | 从选题到投稿信的单步指令 |
| 41 条文本质量指令 | `prompts/library/aigc-quality` | 诊断、论证、作者表达和事实核对 |

索引是 [prompts/CATALOG.md](prompts/CATALOG.md)。原有手册仍在原来的路径。导入指令的正文没有删节。

<details>
<summary>手册路径</summary>

- [大学生论文选题](prompts/01-topic-selection/undergraduate-thesis-topic-selection/zh-CN.md)
- [选题可行性](prompts/01-topic-selection/topic-feasibility-evaluation/zh-CN.md)
- [开题报告](prompts/02-research-proposal/research-proposal-complete-handbook/zh-CN.md)
- [检索词](prompts/03-literature-search-reading/literature-search-keywords-zh-en/zh-CN.md)
- [批判性综述](prompts/04-literature-review/critical-review-and-hypothesis/zh-CN.md)
- [研究方法](prompts/05-research-methodology/research-methods-and-design/zh-CN.md)
- [结果呈现](prompts/06-data-analysis/results-presentation-and-analysis/zh-CN.md)
- [问题构建](prompts/07-academic-writing/research-positioning-problem-formulation/zh-CN.md)
- [讨论与结论](prompts/07-academic-writing/discussion-contribution-conclusion/zh-CN.md)
- [终稿检查](prompts/09-final-review/consistency-and-polishing/zh-CN.md)

每套手册旁边都有对应的 `en-US.md`。

</details>

## 学术文本质量

[academic-text-quality](skills/academic-text-quality/SKILL.md) 处理那种换成另一个题目也看不出来的文字。它检查空泛判断、薄弱论证、缺少的研究细节、堆砌的文献，以及偏离作者证据的表达。

顺序是固定的。先诊断段落，再解释问题，列出作者仍需补充的材料，提出段落级改法，只在已有证据处修改，最后核对数字和结论没有被挪动。

中文学术修改、英文学术表达、作者个人语气，以及涉及引用的修订，都遵守同一边界。这个 Skill 不预测、不压低检测分数，也不通过插入错误、随机打乱句子或替换同义词来制造不规则文本。书面边界见 [references/academic-writing/text-quality-boundaries.md](references/academic-writing/text-quality-boundaries.md)。

## 支持的 Agent

| Agent | 文件位置 | 文件检查 | 运行测试 |
| --- | --- | --- | --- |
| Cursor | `.cursor/skills/` | 副本与 `skills/` 一致，并符合 Cursor 文档中的项目布局 | 没有另开 Cursor 会话来证明自动加载 |
| Claude Code | `.claude/skills/` | 副本已写到文档中的项目路径 | 没有启动 Claude Code |
| Codex | `.agents/skills/` | 副本已写到文档中的项目路径 | 没有启动 Codex |

单独的 `skills/` 不是上述发现目录。修改后请运行同步脚本。更多说明见 [docs/architecture.md](docs/architecture.md)。

## 项目结构

```text
SKILL.md          路由器
skills/           每个阶段 Skill 一个目录
prompts/          手册和导入的指令
references/       方法笔记和来源记录
scripts/          本地文件检查与 Skill 同步
docs/             入门、学术诚信和架构说明
```

`scripts/inspect_csv.py`、`scripts/check_doi.py`、`scripts/check_bibtex.py` 和 `scripts/check_markdown_structure.py` 只读取本地文件。DOI 检查不会联系 Crossref。没有 Skill 会登录 CNKI、Web of Science、Scopus 或 PubMed，也没有 Skill 调用付费 API。

`scripts/build_source_catalog.py` 是例外。它用外部工作簿重新生成来源目录，需要 `openpyxl`，不属于日常使用。

## 参考资料与许可

`references/` 中的方法笔记指向 EQUATOR、PRISMA、ICMJE、APA、IEEE、STROBE 和 NIST 统计手册。它们是工作备忘，不是这些标准的副本。

仓库没有根目录 `LICENSE` 文件。[LICENSING.md](LICENSING.md) 记录了这一点，它本身不授予许可。

外部 Skill 候选只做索引，没有把上游正文放进本仓库。目录包含 69 条候选和 10 条索引。2026-12-17 核对过许可文件或 GitHub 许可字段的候选是 13 条，这些也没有复制。其中 `Imbad0202/academic-research-skills` 是 CC BY-NC 4.0，只保留链接。55 条尚未确认，或仓库中没有 LICENSE。这些许可都没有被改写成 ScholarKit 的许可。

完整记录：[references/skill-sources/catalog.md](references/skill-sources/catalog.md)。

## 学术诚信与隐私

- 不编造文献、统计、访谈引语或审批。
- 不把未完成的实验写成已经完成。
- 来源在进入投稿稿之前由作者本人核实。
- 遵守所在学校和期刊关于披露 AI 辅助的规定。
- 本仓库没有加入遥测。除非允许共享，否则不要把可识别转录、未发表数据或保密审稿材料粘贴到第三方模型。

更完整的说明见 [docs/academic-integrity.md](docs/academic-integrity.md)。

## 参与贡献

在 `skills/<name>/SKILL.md` 增加一个有真实流程的 Skill，然后运行同步和校验命令。不要代替维护者添加根目录许可证，也不要复制第三方 Skill 正文。

见 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 路线图与更新

以下为计划中的能力，上面的 Skill 并不提供：

- 对文献数据库的实时查询。
- K-Dense 中生物信息和化学等学科软件封装。
- 基金申请、简历、海报和付费论文下载。
- DOCX 二进制排版。
- 由维护者选定的仓库许可证。

变更记录见 [CHANGELOG.md](CHANGELOG.md)。

## 致谢

阶段 Skill 是为本仓库编写的。上游 Skill 正文、脚本和论文语料都没有复制。2026-12-17 核对了仓库布局和许可，包括 K-Dense、nature-skills、academic-researcher、academic-writer-skills、PaperCraft、academic-search、research-agent-skills、academic-writing-skill，以及 CC0 索引 awesome-research-skills。`academic-research-skills` 仍是非商业许可，没有再分发。`thesis-skills` 没有发现 LICENSE 文件。

原有 ScholarKit 手册仍然是写作底稿。完整外部记录见 [references/skill-sources/catalog.md](references/skill-sources/catalog.md)。
