# 科研 Skill 候选来源

数据来自 `ailwb_GitHub_科研Skills候选库.xlsx` 的全部有效工作表。下表不表示这些项目已经并入 ScholarKit。

统一边界：本次没有把任何第三方 Skill 目录、提示词、脚本或论文语料复制进本仓库。根目录没有 LICENSE 文件，不能把外部许可改写成 ScholarKit 的新许可。

## 本次直接核对的仓库

核对日期：2026-12-17。方法是 GitHub API 的 license 字段，以及对 NOASSERTION 或任务指定仓库读取 LICENSE 文件开头。另外查看了仓库根目录条目；对 5 个单文件 Skill 只提取了标题行，没有保存正文。

| 仓库 | 核对结果 |
| --- | --- |
| `K-Dense-AI/scientific-agent-skills` | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 |
| `Imbad0202/academic-research-skills` | CC BY-NC 4.0（已读 LICENSE 首段；API SPDX 为 NOASSERTION）。禁止纳入再分发。 |
| `Yuan1z0825/nature-skills` | Apache-2.0（已读 LICENSE）。子目录未逐一复核附加声明。 |
| `SiluPanda/academic-researcher` | MIT（GitHub API SPDX）。 |
| `muhammad1438/academic-writer-skills` | MIT（GitHub API SPDX）。 |
| `kioiskio/academic-paper-skill` | MIT（GitHub API SPDX）。 |
| `xiaou61/thesis-skills` | 未发现 LICENSE 文件（API license 为空）。待确认，仅外链。 |
| `ustc-ai4science/academic-search` | MIT（GitHub API SPDX）。不在候选表 69 条内，是本次任务追加核对的仓库。 |
| `KalarisLabs/research-agent-skills` | MIT（已读 LICENSE 许可段；API SPDX 为 NOASSERTION）。 |
| `felixschrimpff/academic-writing-skill` | 仓库 MIT（GitHub API SPDX）。其中论文语料的版权独立，未复制语料。 |
| `neverbiasu/awesome-research-skills` | CC0-1.0（GitHub API SPDX）。只适用于索引仓库，不适用于被索引项目。 |

## 候选清单（69）

| ID | 类型 | 阶段 | 名称 | 仓库 | 候选表许可 | 本次核对 | 集成方式 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S001 | 单项Skill | 研究构思 | Hypothesis Generation | `K-Dense-AI/scientific-agent-skills` | MIT | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S002 | 单项Skill | 研究构思 | Scientific Brainstorming | `K-Dense-AI/scientific-agent-skills` | MIT | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S003 | 单项Skill | 研究构思 | Archora: Hypothesis | `richard-kim-79/archora-skills` | 仓库许可未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「仓库许可未核实」，本次未复核 LICENSE，待确认。 |
| S004 | 单项Skill | 研究构思 | Research Gap Finder | `chtc66/academic-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S005 | 单项Skill | 研究构思 | Literature Weakness Scanner | `flonat/flonat-research` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S006 | 单项Skill | 研究构思 | Brainstorming Research Ideas | `Orchestra-Research/AI-Research-SKILLs` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S007 | 单项Skill | 研究构思 | Claude Scholar: Research Ideation | `Galaxy-Dawn/claude-scholar` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S008 | 单项Skill | 文献检索 | bioRxiv Database Search | `OpenLAIR/dr-claw` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S009 | 单项Skill | 文献检索 | CCF Literature Monitor | `mikubaka88/CCFA-Skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S010 | 套件/Skill | 文献检索 | CNKI Skills | `cookjohn/cnki-skills` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S011 | 单项Skill | 文献综述 | Critical Integrative Review | `ozzyzhou99/critical-integrative-review-skill` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S012 | 单项Skill | 文献阅读 | Paper Analyzer | `zsyggg/paper-craft-skills` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S013 | 单项Skill | 文献综述 | Paper2Scroll | `khuang9104/paper2scroll` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S014 | 单项Skill | 专利与技术调研 | Patent Research | `borghei/Claude-Skills` | 仓库许可未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「仓库许可未核实」，本次未复核 LICENSE，待确认。 |
| S015 | 单项Skill | 引用与参考文献 | Qinyan Citation | `LeonChaoX/qinyan-academic-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S016 | 单项Skill | 系统综述 | SLR PRISMA | `keemanxp/slr-prisma` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S017 | 单项Skill | 文献综述 | Surveying Literature | `chgagne/claude-skills-research` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S018 | 单项Skill | 文献管理 | Wenxian | `njzjz/wenxian` | LGPL-3.0 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「LGPL-3.0」，本次未复核 LICENSE，待确认。 |
| S019 | 单项Skill | 研究设计 | Clinical Trial Protocol | `anthropics/healthcare` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S020 | 单项Skill | 研究设计 | Conjoint Experiment Designer | `scdenney/open-science-skills` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S021 | 单项Skill | 研究设计 | Experimental Design | `K-Dense-AI/scientific-agent-skills` | MIT | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S022 | 单项Skill | 数据管理 | Dataset Codebook Generator | `Aperivue/medsci-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S023 | 单项Skill | 数据管理 | Dataset Discovery | `OpenLAIR/dr-claw` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S024 | 单项Skill | 数据管理 | PhD Skills: Dataset Curation | `fcakyon/phd-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S025 | 单项Skill | 数据质量 | Data Leakage Audit | `isshikiayane/research-workflow-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S026 | 单项Skill | 实验管理 | Experiment Log Summarizer | `chtc66/academic-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S027 | 单项Skill | 实验复现 | PhD Skills: Compare | `fcakyon/phd-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S028 | 单项Skill | 实验复现 | PhD Skills: Debug | `fcakyon/phd-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S029 | 单项Skill | 实验复现 | PhD Skills: Reproduce | `fcakyon/phd-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S030 | 单项Skill | 实验复现 | Prepare Artifacts | `ShaishavMaisuria/research-paper-lifecycle-skills` | Apache-2.0 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「Apache-2.0」，本次未复核 LICENSE，待确认。 |
| S031 | 单项Skill | 统计分析 | Guided Statistical Analysis | `K-Dense-AI/scientific-agent-skills` | MIT | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S032 | 单项Skill | 统计分析 | Medical Statistical Analysis | `Aperivue/medsci-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S033 | 单项Skill | 统计分析 | Complex Survey Analysis (Python) | `DAAF-Contribution-Community/daaf` | LGPL-3.0 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「LGPL-3.0」，本次未复核 LICENSE，待确认。 |
| S034 | 单项Skill | 统计分析 | Complex Survey Analysis (R) | `DAAF-Contribution-Community/daaf` | LGPL-3.0 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「LGPL-3.0」，本次未复核 LICENSE，待确认。 |
| S035 | 单项Skill | 统计分析 | Fixest | `DAAF-Contribution-Community/daaf` | LGPL-3.0 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「LGPL-3.0」，本次未复核 LICENSE，待确认。 |
| S036 | 单项Skill | 理论与方法 | Lean 4 Theorem Proving | `cameronfreer/lean4-skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S037 | 单项Skill | 图表与可视化 | Academic Figure Drawing (TikZ) | `nanoAgentTeam/research-claw` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S038 | 单项Skill | 图表与可视化 | Biomedical Mechanism Figures | `yiyanli123/biorender-mechanism-figures-skill` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S039 | 单项Skill | 图表与可视化 | CCF-Figure | `Deepshare-Official/CCF-Figure` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S040 | 单项Skill | 图表与可视化 | Draw.io Diagrams | `Agents365-ai/drawio-skill` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S041 | 单项Skill | 图表与可视化 | Draw.io Reconstruction | `HKUSTDial/Supervisor-Skills` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S042 | 单项Skill | 图表与可视化 | Mermaid Diagram Generator | `wanshuiyin/Auto-claude-code-research-in-sleep` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S043 | 单项Skill | 图表与可视化 | OpenTikZ | `opentikz/opentikz` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S044 | 单项Skill | 图表与可视化 | PaperBanana | `dwzhu-pku/PaperBanana` | Apache-2.0（与 Skill 声明不同） | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「Apache-2.0（与 Skill 声明不同）」，本次未复核 LICENSE，待确认。 |
| S045 | 单项Skill | 图表与可视化 | Scientific Illustration Guide | `wentorai/research-plugins` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S046 | 单项Skill | 图表与可视化 | Figures4Papers | `ChenLiu-1996/figures4papers` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S047 | 单项Skill | 论文撰写 | CCF Paper Writer | `mikubaka88/CCFA-Skills` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S048 | 单项Skill | 引用核验 | claimcite | `wasabihu/claimcite` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S049 | 单项Skill | 投稿准备 | Conference Poster Builder | `K-Dense-AI/scientific-agent-skills` | MIT | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S050 | 单项Skill | 论文排版 | DOCX Skill for Chinese Papers | `gostyan/docx-skill-4-cn-paper` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S051 | 单项Skill | 论文写作 | Econ Writing Skill | `hanlulong/econ-writing-skill` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S052 | 单项Skill | 项目申报 | Grant Proposal Skill | `borghei/Claude-Skills` | 仓库许可未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「仓库许可未核实」，本次未复核 LICENSE，待确认。 |
| S053 | 单项Skill | 期刊适配 | Journal Adapt Writing Skill | `wantongc/journal-adapt-writing-skill` | MIT | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT」，本次未复核 LICENSE，待确认。 |
| S054 | 单项Skill | 论文排版 | LaTeX Thesis (Chinese) | `bahayonghang/academic-writing-skills` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S055 | 目录/集合 | 科研全流程 | awesome-research-skills（156 项索引） | `neverbiasu/awesome-research-skills` | CC0（索引仓库） | CC0-1.0（GitHub API SPDX）。只适用于索引仓库，不适用于被索引项目。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S056 | 目录/集合 | 科研全流程 | awesome-academic-skills（43 项目录） | `cosen1024/awesome-academic-skills` | MIT（目录仓库） | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「MIT（目录仓库）」，本次未复核 LICENSE，待确认。 |
| S057 | 套件 | 科研全流程 | scientific-agent-skills | `K-Dense-AI/scientific-agent-skills` | MIT | MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S058 | 套件 | 论文撰写与审稿 | academic-research-skills | `Imbad0202/academic-research-skills` | CC BY-NC 4.0 | CC BY-NC 4.0（已读 LICENSE 首段；API SPDX 为 NOASSERTION）。禁止纳入再分发。 | 仅外链。非商业许可，不复制、不改写进可再分发目录。 |
| S059 | 套件 | Nature 风格写作 | nature-skills | `Yuan1z0825/nature-skills` | 逐项核实 | Apache-2.0（已读 LICENSE）。子目录未逐一复核附加声明。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S060 | 套件 | 学术写作 | academic-researcher | `SiluPanda/academic-researcher` | MIT | MIT（GitHub API SPDX）。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S061 | 套件 | 学术写作 | academic-writer-skills | `muhammad1438/academic-writer-skills` | 未核实 | MIT（GitHub API SPDX）。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S062 | 套件 | 学位论文 | thesis-skills | `xiaou61/thesis-skills` | 未核实 | 未发现 LICENSE 文件（API license 为空）。待确认，仅外链。 | 仅外链。未发现 LICENSE，待确认，不复制。 |
| S063 | 套件 | 科研写作 | academic-paper-skill / PaperCraft | `kioiskio/academic-paper-skill` | MIT（README 标注） | MIT（GitHub API SPDX）。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S064 | 套件 | 综合科研 Agent | research-agent-skills | `KalarisLabs/research-agent-skills` | 未核实 | MIT（已读 LICENSE 许可段；API SPDX 为 NOASSERTION）。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S065 | 单项Skill | 学术语言 | academic-writing-skill（509 篇论文语料） | `felixschrimpff/academic-writing-skill` | 未核实 | 仓库 MIT（GitHub API SPDX）。其中论文语料的版权独立，未复制语料。 | 不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。 |
| S066 | 套件 | 系统综述与阅读 | open-scholar-skill | `joshzyj/open-scholar-skill` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S067 | 套件 | 科研论文写作 | Research Paper Writing Skills | `Master-cai/Research-Paper-Writing-Skills` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S068 | 套件 | 学术写作 | claude-scientific-writer | `K-Dense-AI/claude-scientific-writer` | 未核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「未核实」，本次未复核 LICENSE，待确认。 |
| S069 | 索引/榜单 | 科研全流程 | awesome-academic-research-skills 动态排名 | `kael-odin/awesome-academic-research-skills` | 该列表自身许可需核实 | 沿用候选表，本次未打开该仓库 LICENSE | 仅外链。候选表记载为「该列表自身许可需核实」，本次未复核 LICENSE，待确认。 |

## 资源索引

| ID | 名称 | 链接 | 许可说明 | 使用建议 |
| --- | --- | --- | --- | --- |
| I001 | awesome-research-skills | https://github.com/neverbiasu/awesome-research-skills | CC0（仅目录仓库）；条目各自许可不同 | 作为发现入口和自动更新源；入库前检查每项 SKILL.md 与许可证。 |
| I002 | awesome-academic-skills | https://github.com/cosen1024/awesome-academic-skills | MIT（仅目录仓库） | 作为优先审查的高置信度候选清单；检查每个上游仓库许可。 |
| I003 | awesome-academic-research-skills | https://github.com/kael-odin/awesome-academic-research-skills | 需核实 | 只作为线索，不以 Stars 直接判定质量。 |
| I004 | scientific-agent-skills | https://github.com/K-Dense-AI/scientific-agent-skills | 仓库 MIT；子 Skill 可能有单独许可声明或冲突 | 逐项读取子目录 Skill frontmatter 和许可；已有许可冲突样例。 |
| I005 | research-agent-skills | https://github.com/KalarisLabs/research-agent-skills | 需核实 | 适合发现候选，不宜按仓库自述数量直接全部上架。 |
| I006 | O0000/awesome-academic-skills | https://github.com/O0000-code/awesome-academic-skills | 每个上游项目单独检查 | 适合扩展垂直学科分类；留意 no license、归档仓库、外部 Hook/MCP。 |
| I007 | GitHub 搜索与 topic | https://github.com/topics/agent-skills | 各仓库独立 | 每周/每月抓取候选后进入人工审核队列。 |
| I008 | 网站现有仓库（截图） | https://github.com/kioiskio/academic-paper-skill | 逐项目检查 | 优先补全安装方式、Skill 目录、依赖、许可证和仓库更新时间。 |
| I009 | awesome-research-skills 原始 CSV | https://raw.githubusercontent.com/neverbiasu/awesome-research-skills/main/index.csv | CSV 本身沿用索引仓库许可；收录项目许可仍需逐项核实。 | 技术上可定期抓取 CSV 并与本网站记录做 diff；发布前人工复核许可、依赖和安全性。 |
| I010 | awesome-research-skills 原始 JSON | https://raw.githubusercontent.com/neverbiasu/awesome-research-skills/main/index.json | 同上：索引许可不等于条目许可。 | 建议先在 staging 环境同步，变更通过审核后才更新前台。 |

## 未实现的上游能力

K-Dense 仓库根目录下有 177 个 Skill 目录，其中多数是生物信息、化学、实验室或特定 Python 库的封装。nature-skills 含有下载、转 PPT、专利和岩石力学等专用目录。这些都不在 ScholarKit 当前 Skill 中，也不能把目录名写成已经具备的功能。
