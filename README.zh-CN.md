<p align="center">
  <img src="assets/logo.svg" alt="ScholarKit" width="72" height="72" />
</p>

<h1 align="center">ScholarKit</h1>

<p align="center"><strong>开源的科研与学术写作 Agent Skills 工具包。</strong></p>

<p align="center">用可调度的科研 Skill、工作流和可复用指令，覆盖选题、文献、研究设计、数据分析、论文写作、学术修改和审稿回复。</p>

<p align="center">
  <a href="#安装">安装</a> ·
  <a href="#skill-目录">Skill 目录</a> ·
  <a href="#使用示例">示例</a> ·
  <a href="README.md">English</a> ·
  <a href="LICENSING.md">许可状态</a>
</p>

维护者尚未在根目录放置 `LICENSE`。再使用前请先阅读 [LICENSING.md](LICENSING.md)。

## 目录

1. [概述](#概述)
2. [为什么需要 ScholarKit](#为什么需要-scholarkit)
3. [功能](#功能)
4. [科研能力地图](#科研能力地图)
5. [Skill 目录](#skill-目录)
6. [架构](#架构)
7. [安装](#安装)
8. [支持的 Agent](#支持的-agent)
9. [开始使用](#开始使用)
10. [使用示例](#使用示例)
11. [科研工作流](#科研工作流)
12. [指令库](#指令库)
13. [学术文本质量](#学术文本质量)
14. [参考资料与来源](#参考资料与来源)
15. [外部依赖](#外部依赖)
16. [许可](#许可)
17. [学术诚信](#学术诚信)
18. [隐私与数据处理](#隐私与数据处理)
19. [贡献](#贡献)
20. [路线图](#路线图)
21. [变更记录](#变更记录)
22. [致谢](#致谢)

## 概述

ScholarKit 把科研任务交给少量 Skill。每个 Skill 写明输入、步骤、输出和质量检查。指令是可复用模板，参考资料记录方法和引用边界，脚本只检查本地文件。

它不会自动完成论文，不会登录付费数据库，也不会编造文献和结果。

## 为什么需要 ScholarKit

单独一条指令可以写段落，但不会判断现在处于哪一个研究阶段。把所有阶段塞进一个 SKILL.md，又会让阅读、分析和写作混在一次调用里。ScholarKit 把路由器、阶段 Skill 和指令分开。没有读过的文献，不会被写成综述。

## 功能

- 22 个阶段 Skill，加上路由器 `scholarkit`。
- 原有 10 套中英指令手册保留在原来的路径。
- 完整接入 64 条写作指令和 41 条文本质量指令。
- 本地 CSV、DOI、BibTeX 和 Markdown 检查，不需要 API 密钥。
- 69 条外部候选的来源目录，并写明不复制上游正文。

## 科研能力地图

| 科研阶段 | Skill | 主要能力 |
| --- | --- | --- |
| 选题 | `research-topic` | 比较做得完的题目 |
| 问题 | `research-question` | 主问题、子问题和假设 |
| 空白 | `research-gap` | 用来源支撑的缺口 |
| 文献 | `literature-search` | 中英文检索方案 |
| 文献 | `literature-reading` | 证据矩阵 |
| 文献 | `literature-review` | 按主题综合 |
| 文献 | `systematic-review` | 方案和用户提供的 PRISMA 计数 |
| 方法 | `research-design` | 设计与结论上限 |
| 实验 | `experimental-design` | 因素、对照和样本量输入 |
| 工具 | `questionnaire-design` | 问卷题目和访谈提纲 |
| 数据 | `statistical-analysis` | CSV 检查和已有统计输出 |
| 数据 | `qualitative-analysis` | 依据转录编码和提炼主题 |
| 图表 | `research-visualization` | 图的规格和 Mermaid |
| 写作 | `thesis-writing` | 章节职责 |
| 写作 | `academic-writing` | 用已有证据写一个章节 |
| 修改 | `academic-editing` | 锁定原意的语言修改 |
| 翻译 | `academic-translation` | 中英学术翻译 |
| 质量 | `academic-text-quality` | 先诊断再修改 |
| 审查 | `citation-verification` | DOI 语法和 BibTeX 字段 |
| 审查 | `manuscript-review` | 论证和方法审查 |
| 投稿 | `response-to-reviewers` | 依据真实意见逐条回复 |
| 格式 | `latex-formatting` | 按用户提供的模板检查结构 |

## Skill 目录

规范文件在 `skills/<name>/SKILL.md`。路由器是根目录 [SKILL.md](SKILL.md)。供 Agent 发现的副本在 `.cursor/skills`、`.claude/skills` 和 `.agents/skills`。

| Skill | 适合的任务 |
| --- | --- |
| [research-topic](skills/research-topic/SKILL.md) | 选择或收窄题目 |
| [research-question](skills/research-question/SKILL.md) | 写研究问题或假设 |
| [research-gap](skills/research-gap/SKILL.md) | 用已有论文说明缺口 |
| [literature-search](skills/literature-search/SKILL.md) | 制定检索策略 |
| [literature-reading](skills/literature-reading/SKILL.md) | 阅读用户提供的论文 |
| [literature-review](skills/literature-review/SKILL.md) | 根据矩阵写综述 |
| [systematic-review](skills/systematic-review/SKILL.md) | 设计或记录系统综述 |
| [research-design](skills/research-design/SKILL.md) | 选择研究设计 |
| [experimental-design](skills/experimental-design/SKILL.md) | 写实验方案 |
| [questionnaire-design](skills/questionnaire-design/SKILL.md) | 写题目或访谈提纲 |
| [statistical-analysis](skills/statistical-analysis/SKILL.md) | 检查数据或解释输出 |
| [qualitative-analysis](skills/qualitative-analysis/SKILL.md) | 编码转录 |
| [research-visualization](skills/research-visualization/SKILL.md) | 规划图 |
| [thesis-writing](skills/thesis-writing/SKILL.md) | 安排学位论文章节 |
| [academic-writing](skills/academic-writing/SKILL.md) | 起草一个章节 |
| [academic-editing](skills/academic-editing/SKILL.md) | 修改语言 |
| [academic-translation](skills/academic-translation/SKILL.md) | 学术翻译 |
| [academic-text-quality](skills/academic-text-quality/SKILL.md) | 处理空泛论证 |
| [citation-verification](skills/citation-verification/SKILL.md) | 审计参考文献 |
| [manuscript-review](skills/manuscript-review/SKILL.md) | 审查逻辑和方法 |
| [response-to-reviewers](skills/response-to-reviewers/SKILL.md) | 回复审稿意见 |
| [latex-formatting](skills/latex-formatting/SKILL.md) | 按模板检查格式 |

## 架构

```mermaid
flowchart TD
  task[科研任务] --> router[scholarkit 路由器]
  router --> skill[一个阶段 Skill]
  skill --> prompt[被点名的指令]
  skill --> reference[参考资料]
  skill --> script[本地脚本]
```

`skills/` 是规范来源。Cursor、Claude Code 和 Codex 不会把这个目录本身当作已安装 Skill。同步脚本会复制到这三个产品写明的发现目录。说明见 [docs/architecture.md](docs/architecture.md)。

## 安装

发现用的副本已经在仓库里。修改 Skill 之后重新生成：

```bash
python scripts/sync_agent_skills.py
python scripts/validate_skills.py
```

`validate_skills.py` 检查前置信息、必要章节、仓库内路径和镜像是否一致。本次在工作区运行后的结果是 `OK skills=23`，即 22 个阶段 Skill 加路由器。

`python scripts/sync_agent_skills.py --user` 会写入当前用户的个人 Skill 目录。项目自检没有执行这一步。

需要 Python 3。脚本使用标准库。只有从外部工作簿重新生成候选目录时，`scripts/build_source_catalog.py` 才需要 `openpyxl`。

## 支持的 Agent

| Agent | 本仓库使用的项目路径 | 已做的检查 |
| --- | --- | --- |
| Cursor | `.cursor/skills/<name>/SKILL.md` | 文件与规范 Skill 一致，并符合 Cursor 文档中的项目 Skill 布局。 |
| Claude Code | `.claude/skills/<name>/SKILL.md` | 已写到文档中的项目路径。没有启动 Claude Code。 |
| Codex | `.agents/skills/<name>/SKILL.md` | 已写到文档中的项目路径。没有启动 Codex。 |

只放在 `skills/` 里的文件不会出现在上述三个发现路径中。请使用同步脚本，不要假设嵌套目录已经被安装。

## 开始使用

一次只提出一个阶段，并提供该阶段要求的材料。例如：

```text
我是教育学硕士，方向是课堂反馈，只有一学期和公开问卷。
请使用 research-topic，给我不超过三个做得完的题目，并标出新颖性尚未检索。
```

先看比较表，再决定是否进入下一个 Skill。

## 使用示例

1. **硕士选题。** 使用 `research-topic`，提供学位、方向、时间和材料。不要要求它证明题目无人做过。
2. **阅读文献并建立综述矩阵。** 对实际附上的论文使用 `literature-reading`，再把矩阵交给 `literature-review`。
3. **系统综述方案。** 使用 `systematic-review`，并说明检索是否已经执行。没有计数就保持空白。
4. **实验数据。** 对 CSV 或软件输出使用 `statistical-analysis`。没有输出时，它只写分析计划。
5. **讨论章节。** 使用 `academic-writing`，并提供结果和要对谈的文献。它不创造发现。
6. **逻辑和方法检查。** 对稿件使用 `manuscript-review`。致命问题与措辞问题分开。
7. **中文学术表达。** 语言问题用 `academic-editing`。段落空泛、换成任何题目都成立时，用 `academic-text-quality`。
8. **审稿回复。** 粘贴真实意见后使用 `response-to-reviewers`。没做的实验保持未完成。

## 科研工作流

```mermaid
flowchart LR
  topic[选题] --> question[问题]
  question --> search[检索]
  search --> read[阅读]
  read --> review[综述或系统综述]
  review --> design[设计]
  design --> data[分析]
  data --> draft[章节草稿]
  draft --> quality[修改或质量检查]
  quality --> submit[审查与回复]
```

停在第一个缺失的输入上。没有矩阵就不要写综述，没有统计输出就不要写结果数字。

## 指令库

| 组别 | 文件数 | 位置 |
| --- | --- | --- |
| 原有手册 | 20 | `prompts/01-topic-selection` 至 `prompts/09-final-review` 的中英文件 |
| 写作指令 | 64 | `prompts/library/writing/P001.md` 至 `P064.md` |
| 文本质量 | 41 | `prompts/library/aigc-quality/` |

索引是 [prompts/CATALOG.md](prompts/CATALOG.md)。原有手册没有移动，也没有删节。导入指令的正文与来源 JSON 一致，没有缩短。

## 学术文本质量

`academic-text-quality` 先诊断模板化表达，再要求作者补充研究材料，只在已有证据处修改，并核对数字和结论没有被改掉。

它不预测、不压低检测分数，也不插入错误或随机替换词语。边界写在 [references/academic-writing/text-quality-boundaries.md](references/academic-writing/text-quality-boundaries.md)。

## 参考资料与来源

`references/` 中的笔记链接到 EQUATOR、PRISMA、ICMJE、APA、IEEE、STROBE 和 NIST 统计手册。这些笔记是工作备忘，不是标准全文。

外部项目记在 [references/skill-sources/catalog.md](references/skill-sources/catalog.md)。来源工作簿有 69 条候选和 10 条索引。2026-12-17 核对过许可文件或 GitHub 许可字段的是 13 条，这些也没有复制。1 条是 CC BY-NC 4.0。55 条仍待确认，或仓库中没有 LICENSE。

## 外部依赖

没有 Skill 调用付费 API。文献检索只准备检索式，不会登录 CNKI、Web of Science、Scopus 或 PubMed。DOI 检查只看语法。重新生成来源目录时，需要外部工作簿和 `openpyxl`。

## 许可

根目录没有 `LICENSE`。[LICENSING.md](LICENSING.md) 说明这一状态。第三方许可仍属于原项目。

## 学术诚信

作者对来源、数据和使用披露负责。请阅读 [docs/academic-integrity.md](docs/academic-integrity.md)。Skill 不得编造文献、统计、访谈或审批。

## 隐私与数据处理

Skill 在你自己的 Agent 会话中运行。本仓库没有加入遥测。除非允许共享，否则不要把可识别转录、未发表数据或保密审稿材料粘贴到第三方模型。

## 贡献

见 [CONTRIBUTING.md](CONTRIBUTING.md)。新 Skill 需要可执行的流程，而不是一个标题。提交前运行同步和校验脚本。不要代替维护者添加根目录许可证。

## 路线图

下列能力没有实现，上文也没有把它们写成已有功能：

- 对文献数据库的实时查询。
- K-Dense 中的生物信息、化学等实验室软件封装。
- 基金申请、简历、海报和付费论文下载。
- DOCX 二进制排版。
- 已经选定的仓库许可证。

## 变更记录

见 [CHANGELOG.md](CHANGELOG.md)。

## 致谢

阶段 Skill 是为本仓库编写的。2026-12-17 只核对了下列仓库的目录布局和许可，没有导入它们的 Skill 正文：

- [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)，MIT，177 个 Skill 目录，未纳入。
- [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills)，CC BY-NC 4.0，仅链接。
- [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)，Apache-2.0。
- [SiluPanda/academic-researcher](https://github.com/SiluPanda/academic-researcher)，MIT。
- [muhammad1438/academic-writer-skills](https://github.com/muhammad1438/academic-writer-skills)，MIT。
- [kioiskio/academic-paper-skill](https://github.com/kioiskio/academic-paper-skill)，MIT。
- [xiaou61/thesis-skills](https://github.com/xiaou61/thesis-skills)，未发现 LICENSE。
- [ustc-ai4science/academic-search](https://github.com/ustc-ai4science/academic-search)，MIT，未接入为检索后端。
- [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)，LICENSE 文件为 MIT。
- [felixschrimpff/academic-writing-skill](https://github.com/felixschrimpff/academic-writing-skill)，仓库 MIT；论文语料未复制。
- [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills)，索引仓库为 CC0-1.0。

原有 ScholarKit 指令手册仍然是项目的写作底稿。
