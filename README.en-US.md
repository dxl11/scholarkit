<p align="center">
  <img src="assets/logo.svg" alt="ScholarKit" width="88" height="88" />
</p>

<h1 align="center">ScholarKit</h1>

<p align="center">Academic Research &amp; Writing Agent Skills Toolkit</p>

<p align="center">模块化科研与学术写作 Agent Skills 工具包</p>

<p align="center">
  A modular collection of research skills, reusable prompts, and structured workflows for the full study cycle, from topic selection and literature work to analysis, writing, and review.
</p>

<p align="center">
  <img alt="22 stage skills" src="https://img.shields.io/badge/skills-22%20stages-159B8D?style=flat-square" />
  <img alt="Chinese and English" src="https://img.shields.io/badge/languages-zh%20%7C%20en-173B37?style=flat-square" />
  <a href="LICENSING.md"><img alt="No root license selected" src="https://img.shields.io/badge/license-not%20selected-6D7C77?style=flat-square" /></a>
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a>
  &nbsp;·&nbsp;
  <a href="#research-capabilities">Capabilities</a>
  &nbsp;·&nbsp;
  <a href="#see-scholarkit-in-action">Examples</a>
  &nbsp;·&nbsp;
  <a href="#explore-skills">Skills</a>
  &nbsp;·&nbsp;
  <a href="README.md">中文</a>
</p>

## What is ScholarKit?

ScholarKit helps a researcher move through a study without asking one prompt to do every job. A skill plans the task, names the missing materials, and checks the result. A prompt is a reusable instruction for one writing or analysis step. References record method and citation boundaries. Scripts check local files such as CSV, DOI strings, BibTeX, and Markdown headings.

The router reads the request and calls only the skills that fit. A literature review is not asked to invent the papers it should have read. A results section is not written until you supply the output.

It does not finish a thesis for you, log into paywalled databases, or fabricate citations, statistics, interviews, or approvals.

## Research Capabilities

### Research Discovery

选题、问题、空白与假设。

Narrow a field into a topic you can finish, then write a question whose claim matches the design. A gap is stated only from sources you provide.

[research-topic](skills/research-topic/SKILL.md) · [research-question](skills/research-question/SKILL.md) · [research-gap](skills/research-gap/SKILL.md)

### Literature Intelligence

文献检索、阅读、证据与综述。

Build a bilingual search protocol, extract an evidence matrix from papers you attach, and write a thematic or systematic review without invented hit counts.

[literature-search](skills/literature-search/SKILL.md) · [literature-reading](skills/literature-reading/SKILL.md) · [literature-review](skills/literature-review/SKILL.md) · [systematic-review](skills/systematic-review/SKILL.md)

### Research Methodology

研究设计、实验、问卷与样本量输入。

Choose a design, specify an experiment, or draft a questionnaire and interview guide. Sample size stays an input list until you provide the numbers a calculation needs.

[research-design](skills/research-design/SKILL.md) · [experimental-design](skills/experimental-design/SKILL.md) · [questionnaire-design](skills/questionnaire-design/SKILL.md)

### Data and Visualization

统计、定性分析与科研图。

Inspect a CSV or interpret software output you already ran. Code transcripts you supply. Specify a figure only from those results.

[statistical-analysis](skills/statistical-analysis/SKILL.md) · [qualitative-analysis](skills/qualitative-analysis/SKILL.md) · [research-visualization](skills/research-visualization/SKILL.md)

### Academic Writing

学位论文、章节、润色、翻译与文本质量。

Plan chapter jobs, draft one section, edit language, or translate. Text-quality work diagnoses vague argument before it rewrites.

[thesis-writing](skills/thesis-writing/SKILL.md) · [academic-writing](skills/academic-writing/SKILL.md) · [academic-editing](skills/academic-editing/SKILL.md) · [academic-translation](skills/academic-translation/SKILL.md) · [academic-text-quality](skills/academic-text-quality/SKILL.md)

### Review and Publication

引用、审查、回复与格式。

Audit reference fields, review logic and methods, answer real reviewer comments, and check format against a template you supply.

[citation-verification](skills/citation-verification/SKILL.md) · [manuscript-review](skills/manuscript-review/SKILL.md) · [response-to-reviewers](skills/response-to-reviewers/SKILL.md) · [latex-formatting](skills/latex-formatting/SKILL.md)

## Quick Start

Python 3.6 or newer is enough for the two commands below. They use the standard library. `scripts/self_check.py` needs Python 3.7 or newer because it calls `subprocess.run` with `capture_output`. Regenerating the external catalog also needs `openpyxl` and the source workbook. Install does not need either.

```bash
git clone https://github.com/dxl11/scholarkit.git
cd scholarkit
```

```bash
python scripts/sync_agent_skills.py
python scripts/validate_skills.py
```

`sync_agent_skills.py` copies each skill from `skills/` into `.cursor/skills`, `.claude/skills`, and `.agents/skills`. Those are the folders the agents document. A clone already contains the copies; run the command again after you edit a skill.

`validate_skills.py` checks front matter, required sections, file links, and whether the three copies match. In this repository the check reported `OK skills=23`: 22 stage skills plus the root router. That is a file check, not proof that an agent process loaded them.

Open the repository in your agent and ask for one stage. The router is [SKILL.md](SKILL.md). Give it the materials that stage requires.

```text
I am a master's student in education. My field is classroom feedback.
I have one semester and a public questionnaire, and no private dataset.
Use research-topic. Give me at most three topics I can finish,
and mark novelty as not yet searched.
```

`python scripts/sync_agent_skills.py --user` also copies skills into your home directories. That command was not part of the repository self-check.

## Explore Skills

Each skill below is one folder with its own workflow. Open the file for inputs, steps, and the output to expect.

The router, [SKILL.md](SKILL.md), chooses the smallest set and stops when a required source or dataset is missing.

### Research Planning

[research-topic](skills/research-topic/SKILL.md) compares topics against your time and materials.

[research-question](skills/research-question/SKILL.md) writes one main question and only the hypothesis the design can support.

[research-gap](skills/research-gap/SKILL.md) ties a gap to papers or notes you already have.

[research-design](skills/research-design/SKILL.md) selects a design and states the claims it allows.

### Literature Research

[literature-search](skills/literature-search/SKILL.md) writes a bilingual search protocol. It does not query databases.

[literature-reading](skills/literature-reading/SKILL.md) builds an evidence matrix from the papers you attach.

[literature-review](skills/literature-review/SKILL.md) turns that matrix into a thematic review.

[systematic-review](skills/systematic-review/SKILL.md) plans a review or records PRISMA counts you supply.

### Methods and Data

[experimental-design](skills/experimental-design/SKILL.md) specifies factors, controls, and missing sample-size inputs.

[questionnaire-design](skills/questionnaire-design/SKILL.md) drafts items or an interview guide without calling a new scale validated.

[statistical-analysis](skills/statistical-analysis/SKILL.md) inspects a CSV or interprets output you ran.

[qualitative-analysis](skills/qualitative-analysis/SKILL.md) codes transcripts you provide and does not invent quotations.

[research-visualization](skills/research-visualization/SKILL.md) specifies a figure or Mermaid flow from existing results.

### Academic Writing

[thesis-writing](skills/thesis-writing/SKILL.md) assigns each chapter a job. It does not assume a university template.

[academic-writing](skills/academic-writing/SKILL.md) drafts one section from materials you provide.

### Academic Editing and Quality

[academic-editing](skills/academic-editing/SKILL.md) edits language while locking numbers, citations, and conclusions.

[academic-translation](skills/academic-translation/SKILL.md) translates between Chinese and English without adding findings.

[academic-text-quality](skills/academic-text-quality/SKILL.md) diagnoses vague prose before revising from evidence.

### Review and Formatting

[citation-verification](skills/citation-verification/SKILL.md) checks DOI syntax and BibTeX fields. Syntax is not proof that a paper exists.

[manuscript-review](skills/manuscript-review/SKILL.md) reviews argument, methods, and consistency. It is not a journal decision.

[response-to-reviewers](skills/response-to-reviewers/SKILL.md) answers the comments you paste. Unfinished work stays unfinished.

[latex-formatting](skills/latex-formatting/SKILL.md) checks structure against a template you supply.

## How ScholarKit Works

```mermaid
flowchart TD
  task[User task] --> router[ScholarKit router]
  router --> skill[Relevant skill]
  skill --> support[Prompts, references, or scripts]
  support --> output[Structured output]
```

One request does not call all 22 skills. The router picks the stage and, for a longer job, orders the handoff. Reading produces the matrix that a review is allowed to use. Analysis produces the numbers a results section is allowed to cite.

If a paper, dataset, or reviewer comment is missing, the skill lists that gap and waits. It does not fill the gap from memory.

The research path in the next section is a map of study stages. This diagram is only the agent mechanism.

## See ScholarKit in Action

### 1. Choose a master's topic

**Scenario.** Narrow a thesis topic before any claim of novelty.

**Input.** Degree, field, time, and the materials you actually have.

**Skill.** [research-topic](skills/research-topic/SKILL.md)

**Example prompt.**

```text
I am a master's student in education, studying classroom feedback.
I have one semester and a public questionnaire.
Use research-topic. Offer at most three feasible topics
and mark novelty as not yet searched.
```

**Expected output.** A comparison table, up to three recommendations, topics to narrow, and the next skill. No claim that the topic is unused in the literature.

### 2. Read papers into an evidence matrix

**Scenario.** Compare a set of papers you already hold.

**Input.** The papers or notes. A title alone is not a finding.

**Skill.** [literature-reading](skills/literature-reading/SKILL.md), then [literature-review](skills/literature-review/SKILL.md) if you want prose.

**Example prompt.**

```text
Read only the papers I attach.
Build an evidence matrix with purpose, method, data, findings, and limits.
Do not add papers or page numbers that are not in my files.
```

**Expected output.** One row per supplied paper, conflicts listed side by side, and a boundary note for the review skill.

### 3. Plan a systematic review

**Scenario.** Write the protocol, or record a search you have already run.

**Input.** The question, databases you can access, and counts only if the search happened.

**Skill.** [systematic-review](skills/systematic-review/SKILL.md)

**Example prompt.**

```text
Draft a systematic-review protocol for this question.
I have not run the search.
Leave every hit count blank and do not draw a completed PRISMA flow.
```

**Expected output.** A protocol with eligibility rules and an empty count table. Completed-review language is not used.

### 4. Analyze real results

**Scenario.** Interpret data or software output you ran.

**Input.** A CSV, a data dictionary, or the full statistical output. A question alone is not a result.

**Skill.** [statistical-analysis](skills/statistical-analysis/SKILL.md)

**Example prompt.**

```text
Here is the CSV and the question.
Inspect the file with scripts/inspect_csv.py.
If I have not pasted software output, stop at an analysis plan.
Do not invent estimates or p-values.
```

**Expected output.** A data check and either an analysis plan or a results paragraph transcribed from the output you supplied.

### 5. Draft a discussion

**Scenario.** Explain findings you already reported.

**Input.** The results, the papers you want to compare, and the limits you accept.

**Skill.** [academic-writing](skills/academic-writing/SKILL.md)

**Example prompt.**

```text
Draft the discussion from the results and papers below.
Do not add findings, citations, or mechanisms that are not in these materials.
```

**Expected output.** A discussion draft, a list of missing evidence, and sentences that stay within the results.

### 6. Review logic and methods

**Scenario.** Check whether the manuscript answers its question.

**Input.** The draft. Method review needs the methods section. A consistency check needs the abstract, results, and conclusion.

**Skill.** [manuscript-review](skills/manuscript-review/SKILL.md)

**Example prompt.**

```text
Review this draft for question, design, evidence, and consistency.
Separate fatal issues from wording.
Do not recommend acceptance or rejection.
```

**Expected output.** A short restatement of the paper and a severity-ranked list tied to passages in the draft.

<details>
<summary>Two further tasks</summary>

Language polishing uses [academic-editing](skills/academic-editing/SKILL.md). Vague, interchangeable paragraphs use [academic-text-quality](skills/academic-text-quality/SKILL.md). A reply to reviewers uses [response-to-reviewers](skills/response-to-reviewers/SKILL.md) and needs the original comments. Experiments you have not run remain unfinished.

</details>

## Complete Research Workflow

```mermaid
flowchart LR
  topic[Research topic] --> questions[Research questions]
  questions --> search[Literature search]
  search --> review[Literature review]
  review --> design[Research design]
  design --> analysis[Data analysis]
  analysis --> writing[Academic writing]
  writing --> quality[Quality review]
  quality --> submission[Submission]
```

Studies are not required to follow this line. Start at the stage you are actually in. A design can precede the full review, and a revision can return to the data. The router should follow your materials, not the diagram.

## Reusable Prompt Library

Skills call individual prompts. The catalog does not need to be loaded all at once.

| Collection | What is in the repository | Use it for |
| --- | --- | --- |
| 10 bilingual handbooks, 20 files | `prompts/01-topic-selection` through `prompts/09-final-review` | Stage-long writing manuals, in Chinese and English |
| 64 writing prompts | `prompts/library/writing` | One structured step, from topic to cover letter |
| 41 text-quality prompts | `prompts/library/aigc-quality` | Diagnosis, argument, voice, and factual checks |

The index is [prompts/CATALOG.md](prompts/CATALOG.md). Handbook files were kept at their original paths. Imported prompt bodies were not shortened.

<details>
<summary>Handbook paths</summary>

- [Undergraduate topic selection](prompts/01-topic-selection/undergraduate-thesis-topic-selection/en-US.md)
- [Topic feasibility](prompts/01-topic-selection/topic-feasibility-evaluation/en-US.md)
- [Research proposal](prompts/02-research-proposal/research-proposal-complete-handbook/en-US.md)
- [Search keywords](prompts/03-literature-search-reading/literature-search-keywords-zh-en/en-US.md)
- [Critical review](prompts/04-literature-review/critical-review-and-hypothesis/en-US.md)
- [Research methods](prompts/05-research-methodology/research-methods-and-design/en-US.md)
- [Results presentation](prompts/06-data-analysis/results-presentation-and-analysis/en-US.md)
- [Problem formulation](prompts/07-academic-writing/research-positioning-problem-formulation/en-US.md)
- [Discussion and conclusion](prompts/07-academic-writing/discussion-contribution-conclusion/en-US.md)
- [Final review](prompts/09-final-review/consistency-and-polishing/en-US.md)

Each handbook also has a `zh-CN.md` beside the English file.

</details>

## Academic Text Quality

[academic-text-quality](skills/academic-text-quality/SKILL.md) is for prose that could be moved to another topic without anyone noticing. It looks for empty claims, weak argument, missing study detail, stacked citations, and wording that drifts from the author's evidence.

The order is fixed. Diagnose the passage, explain the problem, list what the author still needs to supply, propose paragraph-level changes, revise only where evidence exists, then check that numbers and conclusions did not move.

The same boundary covers Chinese academic editing, English academic English, authorial voice, and citation-sensitive revision. The skill does not predict or lower detector scores. It does not insert errors, shuffle sentences at random, or swap synonyms to manufacture irregularity. The written limit is [references/academic-writing/text-quality-boundaries.md](references/academic-writing/text-quality-boundaries.md).

## Supported Agents

| Agent | Where the files are | File check | Runtime test |
| --- | --- | --- | --- |
| Cursor | `.cursor/skills/` | Copies match `skills/` and fit Cursor's documented project layout | No separate Cursor session was launched to prove automatic loading |
| Claude Code | `.claude/skills/` | Copies were written to the documented project path | Claude Code was not launched |
| Codex | `.agents/skills/` | Copies were written to the documented project path | Codex was not launched |

`skills/` alone is not one of those discovery folders. Use the sync script after edits. More detail is in [docs/architecture.md](docs/architecture.md).

## Architecture

```text
SKILL.md          Router
skills/           One folder per stage skill
prompts/          Handbooks and imported prompts
references/       Method notes and source records
scripts/          Local file checks and skill sync
docs/             Getting started, integrity, architecture
```

`scripts/inspect_csv.py`, `scripts/check_doi.py`, `scripts/check_bibtex.py`, and `scripts/check_markdown_structure.py` read local files only. DOI checking does not contact Crossref. No skill logs into CNKI, Web of Science, Scopus, or PubMed, and none calls a paid API.

`scripts/build_source_catalog.py` is the exception: it rebuilds the source catalog from an external workbook and needs `openpyxl`. It is not part of normal use.

## References and Licensing

Method notes in `references/` point to EQUATOR, PRISMA, ICMJE, APA, IEEE, STROBE, and the NIST statistics handbook. They are working aids, not copies of those standards.

The repository has no root `LICENSE` file. [LICENSING.md](LICENSING.md) records that fact and does not grant a license.

External skill candidates are indexed, not vendored. The catalog has 69 candidate rows and 10 index rows. Thirteen candidate rows had a license file or GitHub license field checked on 2026-12-17 and were still not copied. One row, `Imbad0202/academic-research-skills`, is CC BY-NC 4.0 and is link-only. Fifty-five rows are unconfirmed or have no LICENSE file. None of those licenses were rewritten as a ScholarKit license.

Full records: [references/skill-sources/catalog.md](references/skill-sources/catalog.md).

## Academic Integrity and Privacy

- Do not invent references, statistics, interview quotations, or approvals.
- Do not describe an unfinished experiment as finished.
- You verify sources before they enter a submitted manuscript.
- Follow your institution's and the journal's rules for disclosing AI assistance.
- This repository adds no telemetry. Do not paste identifiable transcripts, unpublished data, or confidential reviews into a third-party model unless that sharing is allowed.

The longer statement is [docs/academic-integrity.md](docs/academic-integrity.md).

## Contributing

Add a skill under `skills/<name>/SKILL.md` with a real workflow, then run the sync and validation commands. Do not add a root license file on the maintainer's behalf, and do not copy third-party skill text.

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap and Changelog

Planned, and not available in the skills above:

- Live queries to bibliographic databases.
- Domain laboratory wrappers such as the bioinformatics and chemistry skills in K-Dense.
- Grant writing, CVs, posters, and paywalled-paper downloaders.
- Binary DOCX pagination.
- A license chosen by the maintainer.

Changes are recorded in [CHANGELOG.md](CHANGELOG.md).

## Acknowledgements

The stage skills were written for this repository. Upstream skill text, scripts, and paper corpora were not copied. Checks on 2026-12-17 covered repository layout and licenses, including K-Dense, nature-skills, academic-researcher, academic-writer-skills, PaperCraft, academic-search, research-agent-skills, academic-writing-skill, and the CC0 index awesome-research-skills. `academic-research-skills` remains non-commercial and is not redistributed. `thesis-skills` had no LICENSE file.

The original ScholarKit handbooks are still the writing core. The full external record is [references/skill-sources/catalog.md](references/skill-sources/catalog.md).
