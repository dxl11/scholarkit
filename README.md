<p align="center">
  <img src="assets/logo.svg" alt="ScholarKit" width="72" height="72" />
</p>

<h1 align="center">ScholarKit</h1>

<p align="center"><strong>An open-source academic research and writing agent-skills toolkit.</strong></p>

<p align="center">Modular research skills, workflows, and reusable prompts for the path from topic selection and literature work to design, analysis, writing, editing, and review.</p>

<p align="center">
  <a href="#installation">Installation</a> ·
  <a href="#skill-catalog">Skill catalog</a> ·
  <a href="#usage-examples">Examples</a> ·
  <a href="README.zh-CN.md">中文</a> ·
  <a href="LICENSING.md">License status</a>
</p>

The maintainer has not added a root `LICENSE`. See [LICENSING.md](LICENSING.md) before reusing this repository.

## Contents

1. [Overview](#overview)
2. [Why ScholarKit](#why-scholarkit)
3. [Features](#features)
4. [Research capability map](#research-capability-map)
5. [Skill catalog](#skill-catalog)
6. [Architecture](#architecture)
7. [Installation](#installation)
8. [Supported agents](#supported-agents)
9. [Getting started](#getting-started)
10. [Usage examples](#usage-examples)
11. [Research workflows](#research-workflows)
12. [Prompt library](#prompt-library)
13. [Academic text quality](#academic-text-quality)
14. [References and sources](#references-and-sources)
15. [External dependencies](#external-dependencies)
16. [Licensing](#licensing)
17. [Academic integrity](#academic-integrity)
18. [Privacy and data handling](#privacy-and-data-handling)
19. [Contributing](#contributing)
20. [Roadmap](#roadmap)
21. [Changelog](#changelog)
22. [Acknowledgements](#acknowledgements)

## Overview

ScholarKit routes a research task to a small set of skills. Each skill states its inputs, steps, output, and checks. Prompts remain reusable templates. References record method and citation boundaries. Scripts check local files.

It does not write a thesis by itself, query paywalled databases, or invent citations and results.

## Why ScholarKit

A single prompt can draft a paragraph and still skip the decision of which research stage is active. A single oversized skill hides that decision inside one file. ScholarKit keeps the router, the stage skill, and the prompt separate, so a literature review is not asked to invent the papers it should have read.

## Features

- Twenty-two stage skills plus the `scholarkit` router.
- The original ten bilingual prompt handbooks, left at their existing paths.
- Sixty-four writing prompts and forty-one text-quality prompts, imported in full.
- Local CSV, DOI, BibTeX, and Markdown checks. No API key is required.
- A source catalog for 69 external candidates, with explicit non-copying rules.

## Research capability map

| Research stage | Skill | Main capabilities |
| --- | --- | --- |
| Topic discovery | `research-topic` | Feasible topic comparison |
| Question | `research-question` | Main question, subquestions, hypotheses |
| Gap | `research-gap` | Gap claims tied to supplied sources |
| Literature | `literature-search` | Bilingual search protocol |
| Literature | `literature-reading` | Evidence matrix |
| Literature | `literature-review` | Thematic synthesis |
| Literature | `systematic-review` | Protocol and user-supplied PRISMA counts |
| Methodology | `research-design` | Design and claim limits |
| Experiment | `experimental-design` | Factors, controls, sample-size inputs |
| Instrument | `questionnaire-design` | Items and interview guides |
| Data | `statistical-analysis` | CSV inspection and supplied output |
| Data | `qualitative-analysis` | Coding and themes from supplied text |
| Figure | `research-visualization` | Figure specs and Mermaid |
| Writing | `thesis-writing` | Chapter responsibilities |
| Writing | `academic-writing` | One section from supplied evidence |
| Editing | `academic-editing` | Meaning-locked language edits |
| Translation | `academic-translation` | Chinese-English academic translation |
| Quality | `academic-text-quality` | Diagnosis before revision |
| Review | `citation-verification` | DOI syntax and BibTeX fields |
| Review | `manuscript-review` | Argument and methods review |
| Submission | `response-to-reviewers` | Point-by-point replies from real comments |
| Format | `latex-formatting` | Structure checks against a supplied template |

## Skill catalog

Canonical files live in `skills/<name>/SKILL.md`. The router is the root [SKILL.md](SKILL.md). Discovery copies live in `.cursor/skills`, `.claude/skills`, and `.agents/skills`.

| Skill | Use when the task is |
| --- | --- |
| [research-topic](skills/research-topic/SKILL.md) | Choosing or narrowing a topic |
| [research-question](skills/research-question/SKILL.md) | Writing a question or hypothesis |
| [research-gap](skills/research-gap/SKILL.md) | Defending a gap with papers already in hand |
| [literature-search](skills/literature-search/SKILL.md) | Building a search strategy |
| [literature-reading](skills/literature-reading/SKILL.md) | Reading supplied papers |
| [literature-review](skills/literature-review/SKILL.md) | Writing a review from a matrix |
| [systematic-review](skills/systematic-review/SKILL.md) | Planning or recording a systematic review |
| [research-design](skills/research-design/SKILL.md) | Selecting a design |
| [experimental-design](skills/experimental-design/SKILL.md) | Specifying an experiment |
| [questionnaire-design](skills/questionnaire-design/SKILL.md) | Drafting items or an interview guide |
| [statistical-analysis](skills/statistical-analysis/SKILL.md) | Inspecting data or interpreting output |
| [qualitative-analysis](skills/qualitative-analysis/SKILL.md) | Coding transcripts |
| [research-visualization](skills/research-visualization/SKILL.md) | Planning a figure |
| [thesis-writing](skills/thesis-writing/SKILL.md) | Planning thesis chapters |
| [academic-writing](skills/academic-writing/SKILL.md) | Drafting one section |
| [academic-editing](skills/academic-editing/SKILL.md) | Editing language |
| [academic-translation](skills/academic-translation/SKILL.md) | Translating academic prose |
| [academic-text-quality](skills/academic-text-quality/SKILL.md) | Repairing vague argument |
| [citation-verification](skills/citation-verification/SKILL.md) | Auditing references |
| [manuscript-review](skills/manuscript-review/SKILL.md) | Reviewing logic and methods |
| [response-to-reviewers](skills/response-to-reviewers/SKILL.md) | Answering reviewer comments |
| [latex-formatting](skills/latex-formatting/SKILL.md) | Checking format against a template |

## Architecture

```mermaid
flowchart TD
  task[Research task] --> router[scholarkit router]
  router --> skill[One stage skill]
  skill --> prompt[Named prompt]
  skill --> reference[Reference note]
  skill --> script[Local script]
```

`skills/` is the source of truth. Cursor, Claude Code, and Codex do not treat that folder as an installed skill directory. The sync script copies each skill into the directories those products document. Details are in [docs/architecture.md](docs/architecture.md).

## Installation

The discovery copies are already in this repository. After you edit a skill, regenerate them:

```bash
python scripts/sync_agent_skills.py
python scripts/validate_skills.py
```

`validate_skills.py` checks front matter, required sections, repository paths, and mirror equality. In this workspace it reported `OK skills=23` after sync: 22 stage skills and the router.

To install into the current user directories as well, run `python scripts/sync_agent_skills.py --user`. That writes under the home directory and was not part of the project self-check.

Python 3 is enough. The scripts use the standard library, except `scripts/build_source_catalog.py`, which needs `openpyxl` only when regenerating the candidate catalog from the external workbook.

## Supported agents

| Agent | Project path used here | What was checked |
| --- | --- | --- |
| Cursor | `.cursor/skills/<name>/SKILL.md` | Files match the canonical skills. This matches Cursor's documented project-skill layout. |
| Claude Code | `.claude/skills/<name>/SKILL.md` | Files were written to the documented project path. Claude Code was not launched. |
| Codex | `.agents/skills/<name>/SKILL.md` | Files were written to the documented project path. Codex was not launched. |

A skill placed only in `skills/` will not be discovered by those three paths. Use the sync script rather than assuming a nested folder is installed.

## Getting started

Ask for one stage and provide the materials that stage names. Example:

```text
我是教育学硕士，方向是课堂反馈，只有一学期和公开问卷。
请使用 research-topic，给我不超过三个做得完的题目，并标出新颖性尚未检索。
```

Then read the comparison table before opening another skill.

## Usage examples

1. **Master's topic.** Use `research-topic` with degree, field, time, and materials. Do not ask it to prove the topic is new.
2. **Reading set and review matrix.** Use `literature-reading` on the papers you actually attach. Pass that matrix to `literature-review`.
3. **Systematic review protocol.** Use `systematic-review` and say whether you have run the search. Counts stay blank until you supply them.
4. **Experimental data.** Run `statistical-analysis` on the CSV or software output. It writes an analysis plan when the output is absent.
5. **Discussion section.** Use `academic-writing` with the results and the papers you want to compare. It does not create findings.
6. **Logic and methods check.** Use `manuscript-review` on the draft. Fatal issues are separated from wording.
7. **Chinese academic editing.** Use `academic-editing` for language, or `academic-text-quality` when the paragraph could fit any topic.
8. **Reviewer response.** Paste the real comments and use `response-to-reviewers`. Unfinished experiments stay unfinished.

## Research workflows

```mermaid
flowchart LR
  topic[Topic] --> question[Question]
  question --> search[Search]
  search --> read[Reading]
  read --> review[Review or systematic review]
  review --> design[Design]
  design --> data[Analysis]
  data --> draft[Section draft]
  draft --> quality[Edit or quality check]
  quality --> submit[Review and response]
```

Stop at the first missing input. A review cannot precede the matrix, and a results section cannot precede the output.

## Prompt library

| Group | Files | Role |
| --- | --- | --- |
| Original handbooks | 20 | Stage manuals in `prompts/01-topic-selection` through `prompts/09-final-review`, Chinese and English |
| Writing library | 64 | `prompts/library/writing/P001.md` through `P064.md` |
| Text quality | 41 | `prompts/library/aigc-quality/` |

The index is [prompts/CATALOG.md](prompts/CATALOG.md). Original handbooks were not moved or shortened. Imported prompt bodies were copied from the source JSON without deletion.

## Academic text quality

`academic-text-quality` diagnoses templated prose before it rewrites. It asks for the missing study details, revises only where evidence exists, and checks that numbers and conclusions did not change.

It does not predict or lower detector scores, and it does not insert errors or random wording. The boundary is [references/academic-writing/text-quality-boundaries.md](references/academic-writing/text-quality-boundaries.md).

## References and sources

Method notes live in `references/`. They link to EQUATOR, PRISMA, ICMJE, APA, IEEE, STROBE, and the NIST statistics handbook. They are working aids, not copies of those standards.

External projects are listed in [references/skill-sources/catalog.md](references/skill-sources/catalog.md): 69 candidate rows and 10 index rows from the source workbook. Thirteen rows had a license file or GitHub license field checked on 2026-12-17 and were still not copied. One row is CC BY-NC 4.0. Fifty-five rows remain unconfirmed or have no LICENSE file.

## External dependencies

No skill calls a paid API. Literature search prepares queries; it does not log into CNKI, Web of Science, Scopus, or PubMed. DOI checking is syntactic. Regenerating the source catalog needs the external workbook and `openpyxl`.

## Licensing

There is no root `LICENSE`. [LICENSING.md](LICENSING.md) explains that omission. Third-party licenses stay with their projects.

## Academic integrity

Authors remain responsible for sources, data, and disclosure. Read [docs/academic-integrity.md](docs/academic-integrity.md). Skills must not fabricate references, statistics, interviews, or approvals.

## Privacy and data handling

Skills run inside your own agent session. This repository does not add telemetry. Do not paste identifiable transcripts, unpublished data, or reviewer-confidential files into a third-party model unless that sharing is allowed.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). New skills need a real workflow, not a title. Run the sync and validation scripts before a pull request. Do not add a root license file on the maintainer's behalf.

## Roadmap

Not implemented, and not described above as available:

- Live queries to bibliographic databases.
- Domain laboratory skills such as the bioinformatics and chemistry wrappers in K-Dense.
- Grant writing, CVs, posters, and paywalled-paper downloaders.
- Binary DOCX pagination.
- A chosen repository license.

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## Acknowledgements

The stage skills were written for this repository after inspecting repository layout and licenses, not by importing upstream skill text. Layout and license checks on 2026-12-17 included:

- [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills), MIT, 177 skill directories, not vendored.
- [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills), CC BY-NC 4.0, link only.
- [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills), Apache-2.0.
- [SiluPanda/academic-researcher](https://github.com/SiluPanda/academic-researcher), MIT.
- [muhammad1438/academic-writer-skills](https://github.com/muhammad1438/academic-writer-skills), MIT.
- [kioiskio/academic-paper-skill](https://github.com/kioiskio/academic-paper-skill), MIT.
- [xiaou61/thesis-skills](https://github.com/xiaou61/thesis-skills), no LICENSE file found.
- [ustc-ai4science/academic-search](https://github.com/ustc-ai4science/academic-search), MIT, not wired in as a search backend.
- [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills), MIT text in its LICENSE file.
- [felixschrimpff/academic-writing-skill](https://github.com/felixschrimpff/academic-writing-skill), MIT repository license; its paper corpus was not copied.
- [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills), CC0-1.0 for the index only.

The original ScholarKit prompt handbooks remain the writing core of the project.
