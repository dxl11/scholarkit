<p align="center">
  <img src="assets/logo.svg" alt="ScholarKit" width="88" height="88" />
</p>

<h1 align="center">ScholarKit</h1>

<p align="center">Academic Research Skills Collection</p>

<p align="center">
  A curated collection of GitHub-based Skills for academic research, scientific writing, literature discovery, research methodology, data analysis, and scholarly publishing.
</p>

<p align="center">
  70 Catalog Entries
  &nbsp;·&nbsp;
  11 Research Categories
  &nbsp;·&nbsp;
  Bilingual Documentation
  &nbsp;·&nbsp;
  <a href="LICENSING.md">Root License Not Yet Selected</a>
</p>

<p align="center">
  <a href="#about"><strong>About</strong></a>
  &nbsp;·&nbsp;
  <a href="#categories"><strong>Categories</strong></a>
  &nbsp;·&nbsp;
  <a href="#collection"><strong>Collection</strong></a>
  &nbsp;·&nbsp;
  <a href="#contribution"><strong>Contribution</strong></a>
  &nbsp;·&nbsp;
  <a href="#license"><strong>License</strong></a>
  &nbsp;·&nbsp;
  <a href="README.zh-CN.md">中文</a>
</p>

<a id="about"></a>

## About ScholarKit

ScholarKit collects, organizes, and presents GitHub skills for academic research and scholarly writing.

Those projects sit in separate repositories. Graduate students, researchers, and developers need a way to see which one fits topic selection, search, review, design, analysis, writing, or submission.

This repository sorts them by research task and links to the original project. Behavior, install steps, dependencies, and license terms come from that project. ScholarKit does not run the skills and does not speak for their authors.

The catalog shows 70 entries: 69 original candidate records plus 1 additional index. Indexes and multi-skill suites are not single skills that perform one research task. Field notes are in [references/skill-sources/catalog.md](references/skill-sources/catalog.md).

<a id="categories"></a>

## Categories

| | Category | Entries |
| --- | --- | ---: |
| 01 | [Research Discovery](#01-research-discovery) | 7 |
| 02 | [Literature Search](#02-literature-search) | 5 |
| 03 | [Literature Review](#03-literature-review) | 5 |
| 04 | [Research Methodology](#04-research-methodology) | 5 |
| 05 | [Data Analysis](#05-data-analysis) | 14 |
| 06 | [Scientific Visualization](#06-scientific-visualization) | 10 |
| 07 | [Academic Writing](#07-academic-writing) | 3 |
| 08 | [Academic Editing](#08-academic-editing) | 1 |
| 09 | [Paper Review](#09-paper-review) | 2 |
| 10 | [Thesis and Formatting](#10-thesis-and-formatting) | 3 |
| 11 | [Research Collections](#11-research-collections) | 15 |

Section 11 has 15 entries: 14 suites or indexes from the 69 records, plus [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills) from the index sheet.

<a id="collection"></a>

## Collection

Different skills in one repository are listed separately. Similar names in different repositories are kept separate. The notes follow the skill file or repository home page read on 2026-12-17. They do not add databases, platforms, or star counts that those files do not state.

<a id="01-research-discovery"></a>

## 01. Research Discovery

Skills that turn an observation into hypotheses, look for gaps, and shape a topic. They belong before a project is fixed. The output is a proposal, not a finding.

### [Hypothesis Generation](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/hypothesis-generation)

Turns an observation into a testable plan: candidate hypotheses, rival explanations, causal or associational claims, discriminating predictions, measurements, and a preregistration-ready analysis. The skill file says a hypothesis is a proposal, not a finding, fact, or recommendation. Bundled scripts use the local Python standard library only, with no network and no credentials. Use it before an experiment, when a preliminary observation still needs a transparent test.

**Use:** STEM researchers turning an observation into a test plan

**Type:** Individual skill

**Tags:** Research · Hypothesis

**Repository:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Scientific Brainstorming](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/scientific-brainstorming)

Separates early direction-finding into independent idea generation, explicit assumptions, adversarial review, and a decision log. The skill file keeps ideation, evidence assessment, and hypothesis testing apart, and states that brainstorming cannot validate a hypothesis. The core workflow does not need a network; optional scripts stay on the local standard library. Use it when a topic is still open and several directions need comparison.

**Use:** Labs and teams comparing early research directions

**Type:** Individual skill

**Tags:** Research · Ideation

**Repository:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Archora: Hypothesis](https://github.com/richard-kim-79/archora-skills/tree/HEAD/skills/hypothesis)

Reads the notes and documents the user supplies, extracts themes, and produces four to six falsifiable hypotheses with high, medium, or low confidence based on evidence in that material. The skill file asks for specific, refutable claims that trace back to the supplied content rather than general knowledge. No license file was detected; a MIT line in the skill front matter is not a repository license. Use it when existing notes need structured hypotheses.

**Use:** Ideation from notes the researcher already has

**Type:** Individual skill

**Tags:** Research · Hypothesis

**Repository:** [richard-kim-79/archora-skills](https://github.com/richard-kim-79/archora-skills)

**License:** Not confirmed. No license file was detected on 2026-12-17. A MIT claim in the skill front matter is not a repository license.

### [Research Gap Finder](https://github.com/chtc66/academic-skills/tree/HEAD/research-gap-finder)

Given a topic, a set of papers, or an early idea, it maps existing coverage, method lines, bottlenecks, and controversies, then suggests possible gaps and small entry questions. The skill file distinguishes a real gap from incomplete reading, and it downgrades the result to an unverified lead when the papers are few. Use it while narrowing a thesis topic. A search miss is not novelty.

**Use:** Thesis topics and gap framing before a review

**Type:** Individual skill

**Tags:** Research · Gap

**Repository:** [chtc66/academic-skills](https://github.com/chtc66/academic-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Literature Weakness Scanner](https://github.com/flonat/flonat-research/tree/HEAD/skills/weakness-scanner)

Scans a literature set for recurring weak arguments, unsupported assumptions, and findings contradicted elsewhere. The skill file expects a bibliography, a paper directory, or roughly ten to twenty papers, and it reviews other people's work rather than peer-reviewing the user's manuscript. Contradiction checks may call an external search tool. Use it before writing a contribution statement.

**Use:** Stress-testing a set of papers before a contribution claim

**Type:** Individual skill

**Tags:** Research · Literature

**Repository:** [flonat/flonat-research](https://github.com/flonat/flonat-research)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Brainstorming Research Ideas](https://github.com/Orchestra-Research/AI-Research-SKILLs/tree/HEAD/21-research-ideation/brainstorming-research-ideas)

Uses ten complementary ideation frames, including problem-first and solution-first starting points, to move from a vague interest to a defensible direction. The skill file says not to use it once the question is already defined, or when the need is experimental design or a literature review. It does not prove that an idea is novel. Use it for a new topic, a pivot, or a lab brainstorm. Each frame targets a different mode of thinking and can be used alone or together.

**Use:** Starting or pivoting a research direction

**Type:** Individual skill

**Tags:** Research · Ideation

**Repository:** [Orchestra-Research/AI-Research-SKILLs](https://github.com/Orchestra-Research/AI-Research-SKILLs)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Claude Scholar: Research Ideation](https://github.com/Galaxy-Dawn/claude-scholar/tree/HEAD/skills/research-ideation)

Turns a vague idea into a traceable research contract: question, hypothesis, evidence needs, falsification criteria, method choice, and the next action. The skill file includes 5W1H brainstorming and says web search can consult sources such as arXiv and Google Scholar. That is a startup workflow, not a completed search. Use it at the beginning of a doctoral project; search depends on the host environment. It does not include a database client; search depends on the host environment.

**Use:** Early project planning, including doctoral topics

**Type:** Individual skill

**Tags:** Research · Planning

**Repository:** [Galaxy-Dawn/claude-scholar](https://github.com/Galaxy-Dawn/claude-scholar)

**License:** MIT (GitHub SPDX, 2026-12-17)

<a id="02-literature-search"></a>

## 02. Literature Search

Search skills whose files name a real source: preprints, conference feeds, CNKI, patents, or paper identifiers. Patent search is not journal search. Check access and APIs first.

### [bioRxiv Database Search](https://github.com/OpenLAIR/dr-claw/tree/HEAD/skills/biorxiv-database)

Searches bioRxiv preprints in Python. The skill file supports keyword, author, date, and subject-category queries, returns JSON with titles, abstracts, DOIs, and citation fields, and can download PDFs. Keywords default to the title and abstract. Results are preprints and should be distinguished from the published version. Use it to track recent life-science preprints. It can also follow one author across a date range.

**Use:** Life scientists searching bioRxiv

**Type:** Individual skill

**Tags:** Literature · bioRxiv

**Repository:** [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

### [CCF Literature Monitor](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-literature-monitor)

Watches arXiv, OpenReview, conference and journal feeds, labs, and named competitors for new work that overlaps a current idea. The skill file asks for dated evidence and for what changed since the last scan, and it labels overlap as relax, research, or follow-up. It is not the broader related-work searcher in the same repository. Coverage can change. Use it for a recurring computer-science watch.

**Use:** Computer-science researchers monitoring new papers

**Type:** Individual skill

**Tags:** Literature · arXiv

**Repository:** [mikubaka88/CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [CNKI Skills](https://github.com/cookjohn/cnki-skills/tree/HEAD/skills/cnki-search)

Opens the CNKI search page through Chrome DevTools and, for Chinese or English keywords, returns the result count plus title, link, author, journal, and date. The skill file includes a check for whether a captcha is actually visible. It depends on the user's own lawful access and must not bypass CNKI controls. No license file was detected. Use it only with an authorized CNKI session. To open one hit, the skill file says to use the result link directly.

**Use:** Chinese-literature search where the user already has CNKI access

**Type:** Skill inside a suite

**Tags:** Literature · CNKI

**Repository:** [cookjohn/cnki-skills](https://github.com/cookjohn/cnki-skills)

**License:** Not confirmed. No license file was detected on 2026-12-17. That does not permit copying, modification, or redistribution.

### [Patent Research](https://github.com/borghei/Claude-Skills/tree/HEAD/research/patent)

Helps plan a prior-art search, maps a supplied patent list by owner, class, and year, and checks an invention against patentability criteria. Freedom-to-operate can also be discussed. The skill file expects an invention description, CPC or IPC classes, and target jurisdictions. This is not journal search and not a patent attorney's opinion. The front matter says MIT plus Commons Clause; the repository SPDX remains unidentified.

**Use:** Prior-art search and IP landscaping, not journal search

**Type:** Individual skill

**Tags:** Search · Patent

**Repository:** [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17. The skill front matter says MIT plus Commons Clause, which is not a repository license.

### [Wenxian](https://github.com/njzjz/wenxian/tree/HEAD/skill)

Converts a DOI, PMID, arXiv ID, or paper title into BibTeX, plain text, or Markdown references. The skill file says it queries those identifiers and needs Python 3.10 or newer, with uv recommended. It builds citation entries, not a literature review. The license is LGPL-3.0, and redistribution duties follow that text. Titles with spaces need quoting, as the tool describes. It does not judge whether a paper supports a claim.

**Use:** Building BibTeX and other citation entries

**Type:** Individual skill

**Tags:** Search · BibTeX

**Repository:** [njzjz/wenxian](https://github.com/njzjz/wenxian)

**License:** LGPL-3.0 (GitHub SPDX, 2026-12-17). Redistribution duties follow the license text.

<a id="03-literature-review"></a>

## 03. Literature Review

Close reading, comparison across papers, and PRISMA review writing, after papers are in hand. The systematic-review entry does not pool statistics or replace a finished search.

### [Critical Integrative Review](https://github.com/ozzyzhou99/critical-integrative-review-skill/tree/HEAD/write-critical-literature-review)

Designs a critical integrative review around one question: compare traditions, keep a claim-source ledger, a synthesis matrix, and a gap ledger, and develop bounded propositions. The skill file forbids treating a stack of abstracts as a review, and it forbids the word systematic unless a search protocol exists. A seed reading list is not representative evidence. Use it to plan or restructure a conceptual or methodological review.

**Use:** Theory-building and thesis literature reviews

**Type:** Individual skill

**Tags:** Review · Synthesis

**Repository:** [ozzyzhou99/critical-integrative-review-skill](https://github.com/ozzyzhou99/critical-integrative-review-skill)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Paper Analyzer](https://github.com/zsyggg/paper-craft-skills/tree/HEAD/skills/paper-analyzer)

Turns a paper into a shareable HTML essay. The skill file requires six steps: obtain the full text, look for public code, analyze the method, choose a style, write the page, and review it. The academic style asks for rendered formulas and cited figures. Code and formulas still need checking against the source. No license file was detected. Use it for a close reading of one paper, not as an independent verification of the claims. The academic style sets its own minimum for formulas and figure citations.

**Use:** Close reading of a single paper

**Type:** Individual skill

**Tags:** Review · Reading

**Repository:** [zsyggg/paper-craft-skills](https://github.com/zsyggg/paper-craft-skills)

**License:** Not confirmed. No license file was detected on 2026-12-17. That does not permit copying, modification, or redistribution.

### [Paper2Scroll](https://github.com/khuang9104/paper2scroll/tree/HEAD/skills/paper2scroll)

Makes one standalone vertical figure per PDF, plus a claim-evidence table; several sources also get one to five synthesis figures. The skill file puts accuracy ahead of compression and appearance, and the language is configurable, including a bilingual default. The figures aid reading; claims still need to be checked against the source. Use it to compare papers or explain them in a seminar. Different versions of the same study each get a figure, with the relationship labeled.

**Use:** Visual comparison across paper PDFs

**Type:** Individual skill

**Tags:** Review · Comparison

**Repository:** [khuang9104/paper2scroll](https://github.com/khuang9104/paper2scroll)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [SLR PRISMA](https://github.com/keemanxp/slr-prisma)

Walks a systematic review through the 27-item PRISMA 2020 checklist, including inclusion rules, how to write a search strategy, study selection, risk of bias, and narrative synthesis. The skill file produces a journal-style Word manuscript, an annotated flow diagram, and APA 7th references. It does not pool statistics for a meta-analysis, and it does not replace a search that has already been run. The checklist is for drafting section by section. It does not mean a database search has been executed.

**Use:** Writing or auditing a PRISMA systematic review

**Type:** Individual skill

**Tags:** Review · PRISMA

**Repository:** [keemanxp/slr-prisma](https://github.com/keemanxp/slr-prisma)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

### [Surveying Literature](https://github.com/chgagne/claude-skills-research/tree/HEAD/surveying-literature)

Starts from a draft and looks for related work it missed. The skill file builds a small set of precise queries around a method, system, or author, uses web search, and treats a citation-graph script as optional. It says an empty result does not mean the literature is empty, and the search is opt-in rather than a built-in database. Use it before a novelty claim, not as a systematic review.

**Use:** Checking what a related-work section missed

**Type:** Individual skill

**Tags:** Review · Related Work

**Repository:** [chgagne/claude-skills-research](https://github.com/chgagne/claude-skills-research)

**License:** MIT (GitHub SPDX, 2026-12-17)

<a id="04-research-methodology"></a>

## 04. Research Methodology

Experiment design, conjoint studies, clinical protocols, grant structure, and Lean 4 proof. The fields differ. A protocol draft does not replace ethics or regulatory review.

### [Clinical Trial Protocol](https://github.com/anthropics/healthcare/tree/HEAD/plugins/healthcare/skills/clinical-trial-protocol)

Drafts a clinical-trial protocol for a drug or medical device. The skill file also describes looking up similar trials, regulatory guidance, and published protocols. The workflow is modular. No license file was detected. It is a writing aid and does not replace ethics review, regulatory review, or the sponsor's responsibility. Use it when clinicians need a protocol draft. Similar-trial lookup and the protocol text are separate steps that can be resumed.

**Use:** Drafting a drug or device trial protocol

**Type:** Individual skill

**Tags:** Methods · Clinical Protocol

**Repository:** [anthropics/healthcare](https://github.com/anthropics/healthcare)

**License:** Not confirmed. No license file was detected on 2026-12-17. That does not permit copying, modification, or redistribution.

### [Conjoint Experiment Designer](https://github.com/scdenney/open-science-skills/tree/HEAD/plugin/skills/conjoint-design)

Designs a conjoint or factorial-vignette experiment: attribute structure, randomization limits, effective sample size, forced choice or rating, and estimands such as AMCE, marginal means, and AMIE. The skill file says a conjoint is the wrong tool for a single treatment or for attributes that cannot be randomized independently. The SPDX license is unidentified. Use it while designing a marketing, social, or policy survey, not to analyze an export.

**Use:** Designing conjoint and vignette experiments

**Type:** Individual skill

**Tags:** Methods · Survey Experiment

**Repository:** [scdenney/open-science-skills](https://github.com/scdenney/open-science-skills)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

### [Experimental Design](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/experimental-design)

Chooses the study structure before data collection: randomization, blocking, factorial or fractional-factorial layouts, response surfaces, crossover, repeated measures, cluster randomization, and sequential designs. The skill file sends sample-size calculation to another skill and keeps analysis of existing data separate. Design matrices need Python with numpy, pandas, and pydoe. It does not replace ethics approval. Use it while planning an experiment in science, engineering, or medicine.

**Use:** Planning assignment and controls before data collection

**Type:** Individual skill

**Tags:** Methods · Experiment

**Repository:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Lean 4 Theorem Proving](https://github.com/cameronfreer/lean4-skills/tree/HEAD/plugins/lean4/skills/lean4)

Edits Lean 4 proofs, debugs build errors, searches mathlib for lemmas, checks sorries and axioms, and looks for counterexamples. The skill file says not to use it for Coq, Isabelle, or other provers. It depends on a local Lean and mathlib installation and is not a general mathematics-writing tool. Use it for formal proof in mathematics or theoretical computer science. It searches mathlib for an existing lemma before writing a new proof. A build with no sorry is what the skill treats as an accepted proof.

**Use:** Lean 4 and mathlib formalization

**Type:** Individual skill

**Tags:** Methods · Formal Proof

**Repository:** [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Grant Proposal Skill](https://github.com/borghei/Claude-Skills/tree/HEAD/research/grants)

Checks whether a funder and a specific call are worth an application, then reviews proposal structure, narrative, budget, and common pre-submission failures. The skill file names government, foundation, and SBIR-style calls as examples, but it requires the user's actual solicitation. The front matter says MIT plus Commons Clause; the repository SPDX is unidentified. Use it to structure an application. The current official call still governs. Page limits, review criteria, and the budget have to follow the user's solicitation, not a fixed template.

**Use:** Grant fit, structure, and budget before submission

**Type:** Individual skill

**Tags:** Methods · Grant

**Repository:** [borghei/Claude-Skills](https://github.com/borghei/Claude-Skills)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17. The skill front matter says MIT plus Commons Clause, which is not a repository license.

<a id="05-data-analysis"></a>

## 05. Data Analysis

Data dictionaries, dataset search, experiment logs, leakage checks, and statistical or econometric analysis. Most entries are tied to one language or method.

### [Dataset Codebook Generator](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/generate-codebook)

Builds a data dictionary for a table. The skill file accepts CSV, Excel, Parquet, Stata, and SAS, profiles each variable's type, levels, range, and missingness with a local pandas script, and writes Markdown plus JSON. Coded values whose meaning is not in the file are marked unknown rather than guessed. Data stays local. Use it as the first step in quantitative or medical data management. It can write Markdown only or JSON only, and it can cap how many category levels are expanded.

**Use:** Documenting variables in a tabular dataset

**Type:** Individual skill

**Tags:** Data · Codebook

**Repository:** [Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Dataset Discovery](https://github.com/OpenLAIR/dr-claw/tree/HEAD/skills/dataset-discovery)

Searches Hugging Face, OpenML, GitHub, and paper sources for datasets that fit a task, then deduplicates them and lists source, size, license, and link. The skill file allows filters for modality and scale. A hit is not permission to train or publish; dataset licenses, personal data, and scope still need their own check. The SPDX license is unidentified. Use it when a machine-learning project needs data. After deduplication and ranking it returns at most thirty rows by default, including downloads and tags.

**Use:** Finding machine-learning datasets

**Type:** Individual skill

**Tags:** Data · Datasets

**Repository:** [OpenLAIR/dr-claw](https://github.com/OpenLAIR/dr-claw)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

### [PhD Skills: Dataset Curation](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/dataset-curation)

Before training, it inspects class distribution, label co-occurrence, source diversity, and fairness, and discusses whether stratified sampling or reweighting is feasible. The skill file targets machine-learning data, not the quality of a social survey. It does not rewrite a paper's conclusions. Use it to find class imbalance and spurious correlations. It separates an imbalance that reflects the world from one that could make predictions unfair.

**Use:** Bias and fairness checks on an ML dataset

**Type:** Individual skill

**Tags:** Data · Machine Learning

**Repository:** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Data Leakage Audit](https://github.com/isshikiayane/research-workflow-skills/tree/HEAD/data-leakage-audit)

Checks whether a machine-learning pipeline keeps its evaluation boundary: identifier overlap across train, validation, and test, temporal or spatial leakage, target leakage, duplicates, and preprocessing that is only legal after the split. The skill file says to read split manifests and feature code first. Finding no obvious problem is not a certificate of no leakage. Use it before an experiment and after a pipeline change.

**Use:** Auditing train-test and feature leakage

**Type:** Individual skill

**Tags:** Data · Leakage

**Repository:** [isshikiayane/research-workflow-skills](https://github.com/isshikiayane/research-workflow-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Experiment Log Summarizer](https://github.com/chtc66/academic-skills/tree/HEAD/experiment-log-summarizer)

Turns training logs, evaluation results, hyperparameter changes, and notes into a Chinese experiment record: goal, changes, numeric results, causes explicitly marked as inference, the current best configuration, and a weekly abstract. The skill file forbids filling in missing runs and treating one fluctuation as a stable result. Use it for a lab recap. When a configuration was repeated, it prefers the stable trend over one swing.

**Use:** Summarizing ML logs in Chinese

**Type:** Individual skill

**Tags:** Data · Experiment Log

**Repository:** [chtc66/academic-skills](https://github.com/chtc66/academic-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [PhD Skills: Compare](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/compare)

Compares training runs only after aligning them to the same step or epoch, and it separates proxy metrics from the downstream target. The skill file detects Weights & Biases, Neptune, MLflow, TensorBoard, or local result files. Comparing an in-progress run with a baseline's final score is treated as an error. The tracker may need its own key. Use it for ablations and model selection. It can also draft an experiment report, and it blocks comparing an in-progress epoch with a baseline's final score.

**Use:** Same-epoch comparison of ML runs

**Type:** Individual skill

**Tags:** Data · Comparison

**Repository:** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [PhD Skills: Debug](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/debug)

When a machine-learning run fails, it first checks the process, system log, GPU, disk, and checkpoints, then states a cause as a hypothesis and tests it with a small run. The skill file rejects guessing a cause and editing code first. This is engineering diagnosis, not prose editing. Use it for divergence, out-of-memory failures, or a hung process. Process state, GPU memory, and disk space are evidence to collect before any cause is stated.

**Use:** Diagnosing a failed training run

**Type:** Individual skill

**Tags:** Data · Debugging

**Repository:** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [PhD Skills: Reproduce](https://github.com/fcakyon/phd-skills/tree/HEAD/plugin/skills/reproduce)

Starts from an arXiv or proceedings link and reproduces a machine-learning paper: fetch the paper, look for official code, list missing training scripts and hyperparameters, and, when data are private, say which similar public dataset was substituted. The skill file splits the work into stages and asks for a measurable gap versus the paper's number. The report has to state the environment and what did not match.

**Use:** Reproducing an ML paper from a public link

**Type:** Individual skill

**Tags:** Data · Reproduction

**Repository:** [fcakyon/phd-skills](https://github.com/fcakyon/phd-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Prepare Artifacts](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills/tree/HEAD/skills/prepare-artifacts)

Packages code and data as a submittable reproducibility artifact: an artifact README, dependencies and run steps, an anonymized repository for double-blind review, and archive notes for Zenodo and Software Heritage. The skill file checks the package against badge categories, while saying the current year's rules must be re-read. It does not run the experiments or submit them. Use it for artifact tracks at systems, programming-languages, and machine-learning venues.

**Use:** Packaging code for artifact evaluation

**Type:** Individual skill

**Tags:** Data · Artifacts

**Repository:** [ShaishavMaisuria/research-paper-lifecycle-skills](https://github.com/ShaishavMaisuria/research-paper-lifecycle-skills)

**License:** Apache-2.0 (GitHub SPDX, 2026-12-17)

### [Guided Statistical Analysis](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/statistical-analysis)

Selects a test for a stated research question and checks assumptions. It covers t-tests, ANOVA, chi-square, correlation, regression, nonparametric tests, and Bayesian analysis, with effect sizes, power, and an APA-style results draft. The skill file says a numeric screen cannot certify the assumptions. The researcher still confirms the variables and the design. Running it needs a scientific Python environment.

**Use:** Choosing and reporting a statistical test

**Type:** Individual skill

**Tags:** Data · Statistics

**Repository:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Medical Statistical Analysis](https://github.com/Aperivue/medsci-skills/tree/HEAD/skills/analyze-stats)

Generates reproducible Python or R for medical analysis and publication tables or figures. The skill file covers baseline tables, diagnostic accuracy, agreement, regression, survival, propensity scores, weighting, and repeated measures. Pooling studies and sample-size calculation belong to other skills. Confirm that identifiable health data are absent before opening a file. Sample-size calculation and pooling across studies are outside this skill.

**Use:** Medical and clinical statistics on de-identified data

**Type:** Individual skill

**Tags:** Data · Medical Statistics

**Repository:** [Aperivue/medsci-skills](https://github.com/Aperivue/medsci-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Complex Survey Analysis (Python)](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/svy)

Analyzes complex survey samples with the Python package svy. The skill file requires strata, PSUs, and weights, and it covers Taylor linearization, balanced repeated replication, jackknife, and bootstrap, plus survey-weighted GLMs and domain estimates. It states that ordinary weighted least squares is not a substitute for the sample design. Named examples include public surveys such as NHANES. The license is LGPL-3.0. If the work is in R, use the survey skill in the same repository.

**Use:** Design-based analysis of complex surveys in Python

**Type:** Individual skill

**Tags:** Data · Survey

**Repository:** [DAAF-Contribution-Community/daaf](https://github.com/DAAF-Contribution-Community/daaf)

**License:** LGPL-3.0 (GitHub SPDX, 2026-12-17). Redistribution duties follow the license text.

### [Complex Survey Analysis (R)](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/survey-r)

Does the same class of complex-survey analysis in R with the survey package: svydesign specifies the design, then means, totals, proportions, and survey-weighted regression can be estimated, including replicate weights. The skill file says that lm with weights is not survey inference. It is the R counterpart of svy in the same repository; the difference is the language and the function names. Do not use it without design weights. The license is LGPL-3.0. Descriptive estimates include quantiles, and regression can cover ordinal outcomes and Cox models.

**Use:** Design-based analysis of complex surveys in R

**Type:** Individual skill

**Tags:** Data · Survey

**Repository:** [DAAF-Contribution-Community/daaf](https://github.com/DAAF-Contribution-Community/daaf)

**License:** LGPL-3.0 (GitHub SPDX, 2026-12-17). Redistribution duties follow the license text.

### [Fixest](https://github.com/DAAF-Contribution-Community/daaf/tree/HEAD/.claude/skills/fixest)

Estimates high-dimensional fixed effects in R with fixest, including feols, Poisson and GLM variants, instrumental variables, two-way fixed effects, and Sun-Abraham difference-in-differences. Standard errors can be clustered, heteroskedasticity-robust, or spatial, and etable builds the table. The skill file sends panel random effects to plm and points Python users to pyfixest. Use it for econometric regression; it does not establish the identification argument. The license is LGPL-3.0.

**Use:** Fixed effects, IV, and difference-in-differences in R

**Type:** Individual skill

**Tags:** Data · Econometrics

**Repository:** [DAAF-Contribution-Community/daaf](https://github.com/DAAF-Contribution-Community/daaf)

**License:** LGPL-3.0 (GitHub SPDX, 2026-12-17). Redistribution duties follow the license text.

<a id="06-scientific-visualization"></a>

## 06. Scientific Visualization

TikZ, Draw.io, Mermaid, biomedical schematics, and statistical charts. Most deliver editable source or need a local compiler. Planning a figure is not a finished publication graphic.

### [Academic Figure Drawing (TikZ)](https://github.com/nanoAgentTeam/research-claw/tree/HEAD/config/.skills/figure-drawing)

Writes each paper figure as its own TikZ file, compiles it to PDF or PNG, and inserts it with an include-graphics command. The skill file forbids placing a TikZ environment directly in a section. The figure type, such as a taxonomy, architecture, flow, or chart, is chosen first, and a crowded figure is split. A local LaTeX install is required. A successful compile does not mean the science matches the text. The skill file says to split a figure with too many nodes and to check it visually before insertion.

**Use:** Standalone TikZ figures for LaTeX papers

**Type:** Individual skill

**Tags:** Visualization · TikZ

**Repository:** [nanoAgentTeam/research-claw](https://github.com/nanoAgentTeam/research-claw)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Biomedical Mechanism Figures](https://github.com/yiyanli123/biorender-mechanism-figures-skill/tree/HEAD/biorender-mechanism-figures)

Plans pathway diagrams, signaling mechanisms, and graphical abstracts as readable schematics. The default delivery is an editable SVG assembled from icons, not a flat bitmap. The skill file allows an image-generation prompt only when the user asks for one. The mechanism in the figure still needs a domain check. No license file was detected, and third-party icons remain under their own terms.

**Use:** Biomedical pathway figures and graphical abstracts

**Type:** Individual skill

**Tags:** Visualization · Biomedical

**Repository:** [yiyanli123/biorender-mechanism-figures-skill](https://github.com/yiyanli123/biorender-mechanism-figures-skill)

**License:** Not confirmed. No license file was detected on 2026-12-17. That does not permit copying, modification, or redistribution.

### [CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure)

First identifies a computer-science paper's study type, problem, and method, then chooses a flow, architecture, comparison matrix, ablation matrix, or taxonomy. The skill file forbids a generic input-model-output layout unless the paper actually has that structure. It needs a title, abstract, or method passage as input. The diagram's logic still has to match the text. Use it to plan figures for AI and computer-science papers.

**Use:** Choosing a figure structure for a CS paper

**Type:** Individual skill

**Tags:** Visualization · Figures

**Repository:** [Deepshare-Official/CCF-Figure](https://github.com/Deepshare-Official/CCF-Figure)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Draw.io Diagrams](https://github.com/Agents365-ai/drawio-skill/tree/HEAD/skills/drawio-skill)

Produces an editable draw.io file rather than only a flat image. The skill file covers architecture, UML, ER, sequence, BPMN, network, and swimlane diagrams, and it can start from code, SQL, or an API description. The core flow needs Python 3; PNG, SVG, or PDF export needs a local draw.io install. Use it for a paper's method or system diagram, and check labels and edges after export. Graphviz is only an optional layout aid. Image export is what needs draw.io.

**Use:** Editable architecture and UML diagrams

**Type:** Individual skill

**Tags:** Visualization · Draw.io

**Repository:** [Agents365-ai/drawio-skill](https://github.com/Agents365-ai/drawio-skill)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Draw.io Reconstruction](https://github.com/HKUSTDial/Supervisor-Skills/tree/HEAD/others/drawio-reconstruction)

Rebuilds an existing flow, architecture, slide, or interface image as a draw.io file. The skill file puts visual fidelity ahead of a rough semantic match: text and structure use native elements, simple icons use SVG, and complex parts keep a cropped transparent PNG. A file that opens is not a finished reconstruction. Copyright in the reference image still needs its own check. The SPDX license is unidentified.

**Use:** Rebuilding a reference image as an editable diagram

**Type:** Individual skill

**Tags:** Visualization · Draw.io

**Repository:** [HKUSTDial/Supervisor-Skills](https://github.com/HKUSTDial/Supervisor-Skills)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

### [Mermaid Diagram Generator](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep/tree/HEAD/skills/mermaid-diagram)

Generates Mermaid code from a description and checks the syntax, writing files under figures. The skill file lists flows, sequences, classes, states, ER diagrams, and Gantt charts among the types. Mathematical notation has to follow Mermaid's math rules. Renderers can differ. Use it for a research flow or an interaction, not as a substitute for a precisely typeset publication figure. The skill file also includes state diagrams and warns that renderers can disagree.

**Use:** Mermaid flows, sequences, and ER diagrams

**Type:** Individual skill

**Tags:** Visualization · Mermaid

**Repository:** [wanshuiyin/Auto-claude-code-research-in-sleep](https://github.com/wanshuiyin/Auto-claude-code-research-in-sleep)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [OpenTikZ](https://github.com/opentikz/opentikz/tree/HEAD/skills/using-opentikz)

Searches the OpenTikZ icon library and editable templates for neural nets, encoders, training pipelines, system blocks, and flowcharts, then copies one into the user's LaTeX project to edit and compile. The skill file says not to modify the library unless the user is contributing to that repository. A local compile is still required. The SPDX license is unidentified. Use it when a paper figure needs editable TikZ source.

**Use:** Copying and editing a TikZ template

**Type:** Individual skill

**Tags:** Visualization · TikZ

**Repository:** [opentikz/opentikz](https://github.com/opentikz/opentikz)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

### [PaperBanana](https://github.com/dwzhu-pku/PaperBanana/tree/HEAD/skill)

Builds a method or pipeline figure from a method section and a caption. The skill file describes retrieve, plan, style, visualize, and critique steps, writes a PNG, and can set the aspect ratio and the number of critique rounds. It needs an OpenRouter or Google API key. The skill front matter says MIT-0, while the repository SPDX is Apache-2.0; those notices disagree. The image still has to be checked against the method text. The default canvas is wide, the critique can repeat for several rounds, and the file is a PNG.

**Use:** Method figures that call an image API

**Type:** Individual skill

**Tags:** Visualization · Method Figure

**Repository:** [dwzhu-pku/PaperBanana](https://github.com/dwzhu-pku/PaperBanana)

**License:** Apache-2.0 (GitHub SPDX, 2026-12-17). The candidate sheet records a MIT-0 skill notice that conflicts with the repository license.

### [Scientific Illustration Guide](https://github.com/wentorai/research-plugins/tree/HEAD/skills/tools/diagram/scientific-illustration-guide)

Guides graphical abstracts, research flows, and system architectures, with both a programmatic path and a design-tool path. The skill file's example uses Python to place components and arrows. It supplies composition and steps, not a finished publication figure. The scientific relationships still need the author's check. Use it to settle the reading order before drawing. The example draws ordinary components and databases as different shapes and exports a PDF.

**Use:** Planning a schematic or graphical abstract

**Type:** Individual skill

**Tags:** Visualization · Illustration

**Repository:** [wentorai/research-plugins](https://github.com/wentorai/research-plugins)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Figures4Papers](https://github.com/ChenLiu-1996/figures4papers/tree/HEAD/scientific-figure-making)

Uses Matplotlib for paper, slide, and report figures: bars, trends, scatters, heatmaps, and multi-panel layouts, exported to PDF, SVG, or high resolution in that repository's fonts and palette. The skill file excludes interactive web charts, exploratory-only plots, and Illustrator-first infographics. Keep the plotting code and the data source. The SPDX license is unidentified. It is not for 3D plots, maps, or infographics whose main tool is a design application.

**Use:** Publication Matplotlib figures

**Type:** Individual skill

**Tags:** Visualization · Matplotlib

**Repository:** [ChenLiu-1996/figures4papers](https://github.com/ChenLiu-1996/figures4papers)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

<a id="07-academic-writing"></a>

## 07. Academic Writing

Writing skills aimed at CCF conferences, economics papers, and a target journal's style. They constrain argument and evidence. They do not take responsibility for the result.

### [CCF Paper Writer](https://github.com/mikubaka88/CCFA-Skills/tree/HEAD/ccf-paper-writer)

Drafts, revises, and compresses CCF conference prose, and can adapt it for slides. The skill file requires keeping the supplied problem, mechanism, setting, measurements, citation keys, and conclusion unless a change to the research is authorized. Review comments and rebuttals belong to other skills in the same repository. The conference template follows that year's official guide. Use it for the prose of a computer-science conference paper.

**Use:** Drafting and revising CCF conference papers

**Type:** Individual skill

**Tags:** Writing · Conference Paper

**Repository:** [mikubaka88/CCFA-Skills](https://github.com/mikubaka88/CCFA-Skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Econ Writing Skill](https://github.com/hanlulong/econ-writing-skill/tree/HEAD/skills/econ-write)

Rewrites economics papers using a set of economics writing guides. It covers applied empirical, theory, structural, and mixed papers, including abstracts, introductions, results, and literature reviews. The skill file says to preserve the author's meaning and contribution, and it writes for economics PhD readers outside the subfield. It also mentions LaTeX and referee responses, but the rules come from economics and are not a general writing standard.

**Use:** Economics papers, not general academic style

**Type:** Individual skill

**Tags:** Writing · Economics

**Repository:** [hanlulong/econ-writing-skill](https://github.com/hanlulong/econ-writing-skill)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Journal Adapt Writing Skill](https://github.com/wantongc/journal-adapt-writing-skill/tree/HEAD/skill)

Observes writing habits in a target journal or field corpus, then revises the manuscript section by section. The skill file has two phases, building a temporary style and applying it, and it forbids new facts, data, or citations and any change to equations, numbers, or citation keys. Corpus papers must not be paraphrased into new claims. Use it to adjust expression before submission, not to change the result.

**Use:** Section-level revision toward a target journal

**Type:** Individual skill

**Tags:** Writing · Journal

**Repository:** [wantongc/journal-adapt-writing-skill](https://github.com/wantongc/journal-adapt-writing-skill)

**License:** MIT (GitHub SPDX, 2026-12-17)

<a id="08-academic-editing"></a>

## 08. Academic Editing

This category currently has one English style skill based on a public-paper corpus. Chinese polishing and reviewer responses stay with the suites, without invented entries.

### [academic-writing-skill（509 篇论文语料）](https://github.com/felixschrimpff/academic-writing-skill)

Revises a report, paper section, thesis chapter, or technical report toward habits measured on 509 open-access articles, so the prose is closer to a published paper than to an assistant draft. The skill file infers one of six field families from the material and then loads the matching rules. The corpus is not in ScholarKit, and its copyright is separate. This page does not describe the skill as a way to evade text detectors. The repository license is MIT.

**Use:** English scientific prose based on a measured corpus

**Type:** Individual skill

**Tags:** Editing · Academic Style

**Repository:** [felixschrimpff/academic-writing-skill](https://github.com/felixschrimpff/academic-writing-skill)

**License:** MIT (GitHub SPDX, 2026-12-17). Copyright in the paper corpus is separate, and the corpus is not included here.

<a id="09-paper-review"></a>

## 09. Paper Review

Citation checking and conference-poster production. A valid citation does not prove the interpretation. A poster is submission material, not peer review or a rebuttal.

### [claimcite](https://github.com/wasabihu/claimcite/tree/HEAD/skills/claimcite)

Checks DOIs, PMIDs, and arXiv IDs in a draft, whether a citation matches the adjacent title and year, retraction status, and bibliography entries that are not linked. The skill file offers a command-line tool that does not need an API key, with an optional MCP server. It can find missing or retracted items. It cannot prove that the author's reading of a source is right. Use it to audit citations before submission. It can also flag bibliography entries at the end of a draft that have no identifier.

**Use:** Citation, identifier, and retraction checks

**Type:** Individual skill

**Tags:** Review · Citation

**Repository:** [wasabihu/claimcite](https://github.com/wasabihu/claimcite)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [Conference Poster Builder](https://github.com/K-Dense-AI/scientific-agent-skills/tree/HEAD/skills/pptx-posters)

Builds a one-slide, macro-free PowerPoint poster from local content and assets the author has already approved, and it checks size, print, accessibility, and asset provenance. The skill file takes a local JSON manifest, with no image service and no network. It stops rather than guesses when authors, funding, figure licenses, or the conference size are missing. The result is a poster file, not a peer review. Local checks do not replace the author's visual check of printing and accessibility.

**Use:** Editable conference posters in PowerPoint

**Type:** Individual skill

**Tags:** Review · Poster

**Repository:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

<a id="10-thesis-and-formatting"></a>

## 10. Thesis and Formatting

Reference formatting, Chinese Word files, and Chinese theses in LaTeX. They need the stated API or typesetting program. School and journal templates follow the current official rules.

### [Qinyan Citation](https://github.com/LeonChaoX/qinyan-academic-skills/tree/HEAD/skills/%E6%B2%81%E8%A8%80%E5%AD%A6%E6%9C%AFskills/qinyan-citation)

Searches through the Qinyan academic API, then formats references in GB/T 7714, IEEE, APA, MLA, Chicago, or Harvard. The skill file chooses Wanfang, Google Scholar, PubMed, or arXiv according to language and field. Missing volume, issue, pages, or DOI must stay blank; they must not be invented. It needs QINYAN_API_KEY. Use it to format citations in a Chinese or English manuscript, then check them by hand. Chinese queries prefer Wanfang, English queries Google Scholar, medical queries PubMed, and computing queries arXiv.

**Use:** Formatted references that require an API key

**Type:** Individual skill

**Tags:** Formatting · Citation

**Repository:** [LeonChaoX/qinyan-academic-skills](https://github.com/LeonChaoX/qinyan-academic-skills)

**License:** MIT (GitHub SPDX, 2026-12-17)

### [DOCX Skill for Chinese Papers](https://github.com/gostyan/docx-skill-4-cn-paper/tree/HEAD/docx-editor-cn)

Creates and edits Chinese academic Word files, including three-line tables and equation blocks inserted from formula text, and it can read tracked changes and comments. The skill file unpacks the DOCX, calls pandoc, and can use LibreOffice for conversion. The front matter says the license is proprietary, while the repository SPDX on 2026-12-17 was MIT; those notices disagree, and LICENSE.txt governs. Pagination and the table of contents still need a test in the school template. Legacy doc files have to be converted first. Three-line tables and equations are inserted into the unpacked XML.

**Use:** Chinese DOCX files, three-line tables, and equations

**Type:** Individual skill

**Tags:** Formatting · DOCX

**Repository:** [gostyan/docx-skill-4-cn-paper](https://github.com/gostyan/docx-skill-4-cn-paper)

**License:** Repository SPDX was MIT on 2026-12-17. The skill front matter says Proprietary. LICENSE.txt governs.

### [LaTeX Thesis (Chinese)](https://github.com/bahayonghang/academic-writing-skills/tree/HEAD/academic-writing-skills/latex-thesis-zh)

Works on an existing Chinese thesis in LaTeX: XeLaTeX or LuaLaTeX build errors, GB/T 7714, broken equations, chapter structure, and removal of personal data for blind review. The skill file also covers a ledger and point-by-point replies to thesis examiner reports. It does not cover journal rebuttals or defense slides. School rules differ, and examples in the skill are not a universal template. The SPDX license is unidentified.

**Use:** Chinese master's and doctoral theses already in LaTeX

**Type:** Individual skill

**Tags:** Formatting · LaTeX

**Repository:** [bahayonghang/academic-writing-skills](https://github.com/bahayonghang/academic-writing-skills)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17, so the license could not be identified.

<a id="11-research-collections"></a>

## 11. Research Collections

Multi-skill suites, static indexes, and a daily discovery ranking. They help browsing. An index does not run a research task, and a repository's own count was not audited here.

### [awesome-research-skills（156 项索引）](https://github.com/neverbiasu/awesome-research-skills)

This is a stage-by-stage index, not a skill that runs a research task. The repository home page currently says it lists 158 directories, each one SKILL.md, and records the license, the latest commit, and whether network access or credentials are required. CC0-1.0 covers the index only, not the listed projects. The page also says some entries were walked through by hand; this catalog does not repeat that audit. Use it to discover skills by stage.

**Use:** Discovering research skills from a checked index

**Type:** Resource index

**Tags:** Index · Research Skills

**Repository:** [neverbiasu/awesome-research-skills](https://github.com/neverbiasu/awesome-research-skills)

**License:** CC0-1.0 (GitHub SPDX, 2026-12-17). This covers the index repository only, not the projects it lists.

### [awesome-academic-skills（43 项目录）](https://github.com/cosen1024/awesome-academic-skills)

This is a machine-readable index of academic skills, not one skill. The repository says it currently keeps 43 high-confidence entries across 13 stages from topic selection to reviewer response, and that each entry must point to a SKILL.md or a suite. It says verification means checking the public entry and install notes, not running the skill, and it is not a quality guarantee. MIT covers the index repository, not the listed projects.

**Use:** A smaller index with a checkable skill entry

**Type:** Resource index

**Tags:** Index · Academic Skills

**Repository:** [cosen1024/awesome-academic-skills](https://github.com/cosen1024/awesome-academic-skills)

**License:** MIT (GitHub SPDX, 2026-12-17). This covers the index repository only, not the projects it lists.

### [scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

This is a large multi-discipline suite. The repository introduction shows about 177 skills and mentions many subject databases and scientific software packages. Hypothesis generation, scientific brainstorming, experimental design, statistical analysis, and the conference poster are described above from their own skill files. The other skills were not opened one by one, so the headline count is not a verified capability list. The repository license is MIT; a subdirectory may differ.

**Use:** A large scientific suite; only five skills are described above

**Type:** Multi-skill suite

**Tags:** Suite · Scientific Skills

**Repository:** [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills)

**License:** MIT (GitHub SPDX, 2026-12-17). Repository-level license; child skills were not each rechecked.

### [academic-research-skills](https://github.com/Imbad0202/academic-research-skills)

The repository presents a suite from research through publication, with modes for paper structure, writing, review, response, and the final manuscript, and it displays a DOI. The license is CC BY-NC 4.0: the LICENSE text was read, while GitHub SPDX remains NOASSERTION. The non-commercial term does not allow repackaging the content. This page only links to it. Install steps and whether a module fits a field follow the upstream repository. The home page says the researcher keeps the decisions, and install steps follow that repository.

**Use:** A non-commercial suite for writing and review

**Type:** Multi-skill suite

**Tags:** Suite · Writing and Review

**Repository:** [Imbad0202/academic-research-skills](https://github.com/Imbad0202/academic-research-skills)

**License:** CC BY-NC 4.0. The LICENSE text was read on 2026-12-17; GitHub SPDX is NOASSERTION. Linked only, not redistributed.

### [nature-skills](https://github.com/Yuan1z0825/nature-skills)

The repository introduction covers reading, writing, polishing, figures, citation, review, and response letters. Its badge says about twenty-four skills and highlights polishing and scientific figures. Those skills were not opened one by one, so this note repeats the repository introduction and does not treat each skill as checked. The repository license is Apache-2.0. Client-specific install steps are in the upstream repository. The skill count on the home-page badge is not a count this page verified skill by skill.

**Use:** A suite whose child skills were not each rechecked

**Type:** Multi-skill suite

**Tags:** Suite · Writing and Review

**Repository:** [Yuan1z0825/nature-skills](https://github.com/Yuan1z0825/nature-skills)

**License:** Apache-2.0 at repository level (LICENSE, 2026-12-17). Child skills were not each rechecked.

### [academic-researcher](https://github.com/SiluPanda/academic-researcher)

The repository entry is one skill file covering conference or journal papers, literature reviews, and theses, using IMRaD, IEEE citations first and APA second, with LaTeX output. The file forbids citing a paper whose title, authors, venue, and DOI were not checked, and it requires preprints to be distinguished from peer-reviewed work. This page saw that one file and does not split it into separately executed skills. The repository SPDX is MIT. The skill file makes a source log and BibTeX the basis for citations and forbids sources that were not located.

**Use:** Papers, reviews, and theses from one skill file

**Type:** Multi-skill suite

**Tags:** Suite · Academic Writing

**Repository:** [SiluPanda/academic-researcher](https://github.com/SiluPanda/academic-researcher)

**License:** MIT (GitHub SPDX, 2026-12-17). Repository-level license; child skills were not each rechecked.

### [academic-writer-skills](https://github.com/muhammad1438/academic-writer-skills)

The repository README lists twenty-seven writing skills, including abstracts, academic language, argument, citation format, grammar, literature review, and AI-use disclosure, and it names Claude Code, Gemini CLI, and Cursor. That count is the repository's own list; the skills were not opened one by one. The SPDX license is MIT at repository level. Use it as a map of English writing tasks, not as evidence that each skill was tested. The table names roles such as abstracts, argument, citation format, and grammar. This page checked that list, not each file.

**Use:** A 27-skill writing suite listed by its README

**Type:** Multi-skill suite

**Tags:** Suite · Academic Writing

**Repository:** [muhammad1438/academic-writer-skills](https://github.com/muhammad1438/academic-writer-skills)

**License:** MIT (GitHub SPDX, 2026-12-17). Repository-level license; child skills were not each rechecked.

### [thesis-skills](https://github.com/xiaou61/thesis-skills)

Targets an undergraduate system-design thesis that already has a program, database, or API evidence. The skill file starts from the school template and the project facts, then drafts chapters, Visio figures, and three-line tables, and a script checks the final DOCX for length and structure. It is not for free writing without those materials. No license file was detected. Length and format follow that year's school template. Completion depends on the script check of the current DOCX, not on an earlier draft.

**Use:** Undergraduate system-design theses with project evidence

**Type:** Multi-skill suite

**Tags:** Suite · Thesis

**Repository:** [xiaou61/thesis-skills](https://github.com/xiaou61/thesis-skills)

**License:** Not confirmed. No license file was detected on 2026-12-17. That does not permit copying, modification, or redistribution.

### [academic-paper-skill / PaperCraft](https://github.com/kioiskio/academic-paper-skill)

The skill file lists seven modules: question framing, systematic search, methods, IMRaD writing, APA 7, IEEE and GB/T 7714, cover letters, point-by-point revision, dissertation structure, and defense slides. It names both English SCI papers and Chinese theses, and it sets an integrity stop against fabricated citations or data. This note follows that overview and does not claim each module was run. The repository SPDX is MIT. The file says modules load only when needed, and it names clients such as Cursor, Claude Code, and Codex. It stops when evidence is missing rather than inventing it.

**Use:** A multi-module paper workflow described in one skill file

**Type:** Multi-skill suite

**Tags:** Suite · Academic Writing

**Repository:** [kioiskio/academic-paper-skill](https://github.com/kioiskio/academic-paper-skill)

**License:** MIT (GitHub SPDX, 2026-12-17). Repository-level license; child skills were not each rechecked.

### [research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)

The repository describes itself as more than 280 skills, from questions, literature, hypotheses, experiments, and analysis through writing, citation checks, and peer review, and it names AI, biology, chemistry, medicine, and physics. That number is the introduction's count. It was not audited item by item and is not evidence of quality. The LICENSE file begins with MIT, while GitHub SPDX on the same day is NOASSERTION. Third-party subdirectories follow their own notices. The repository shows an install command. This page did not run it or sample individual skill entries.

**Use:** A self-described suite of 280-plus skills, not audited here

**Type:** Multi-skill suite

**Tags:** Suite · Research Skills

**Repository:** [KalarisLabs/research-agent-skills](https://github.com/KalarisLabs/research-agent-skills)

**License:** The LICENSE file begins with MIT (read on 2026-12-17). GitHub SPDX on the same day is NOASSERTION.

### [open-scholar-skill](https://github.com/joshzyj/open-scholar-skill)

The repository introduction aims at social-science journal writing, from literature synthesis and the research question to a submittable manuscript, including qualitative coding and a data-safety hook. The README says academic, educational, and non-commercial research use is allowed, and that commercial use needs separate permission; GitHub SPDX is NOASSERTION. Some commands need an init hook or credentials. The individual skills were not run for this page. The home page asks users to cite a named paper. The home page also asks users to disclose which research steps involved the tool.

**Use:** A social-science suite with a non-commercial use notice

**Type:** Multi-skill suite

**Tags:** Suite · Review

**Repository:** [joshzyj/open-scholar-skill](https://github.com/joshzyj/open-scholar-skill)

**License:** Not confirmed. GitHub SPDX was NOASSERTION on 2026-12-17. The README allows academic and non-commercial research and says commercial use needs separate permission.

### [Research Paper Writing Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)

The repository currently offers one writing package, organized from Peng Sida's public research notes into reusable steps. It covers drafting or rewriting the abstract, introduction, method, experiments, and conclusion, plus paragraph logic, claim-evidence alignment, and a pre-submission self-review. It is not a set of separately audited skills. The repository SPDX is MIT. Read the credited source notes as well. Section guides live in the repository's references directory. This page did not copy those notes.

**Use:** Paper-section writing adapted from public notes

**Type:** Multi-skill suite

**Tags:** Suite · Paper Writing

**Repository:** [Master-cai/Research-Paper-Writing-Skills](https://github.com/Master-cai/Research-Paper-Writing-Skills)

**License:** MIT (GitHub SPDX, 2026-12-17). Repository-level license; child skills were not each rechecked.

### [claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer)

This is a different repository from scientific-agent-skills. The home page presents it as a research and writing tool that can generate papers, reports, posters, grant proposals, and literature reviews, and it mentions real-time literature search. Those capabilities are the repository's description; search quality and finished documents were not checked item by item. The PyPI package is scientific-writer. The README marks the license as MIT. It does not include the five K-Dense skills listed separately above. Literature search and document quality are claims in the repository introduction. This page did not verify them separately.

**Use:** A separate K-Dense writing package

**Type:** Multi-skill suite

**Tags:** Suite · Scientific Writing

**Repository:** [K-Dense-AI/claude-scientific-writer](https://github.com/K-Dense-AI/claude-scientific-writer)

**License:** MIT (GitHub SPDX, 2026-12-17). Repository-level license; child skills were not each rechecked.

### [awesome-academic-research-skills 动态排名](https://github.com/kael-odin/awesome-academic-research-skills)

This is a daily discovery ranking, not a skill that performs research. The repository says it filters GitHub projects with both a skill signal and an academic signal, ranks them by recent star changes, and publishes a web page, JSON, and CSV. Badges show that day's repository count and a minimum star count; those numbers are for discovery. Stars are not evidence of quality or scholarly reliability. MIT covers the index only, not the ranked projects.

**Use:** Watching newly active repositories, not judging quality

**Type:** Resource index

**Tags:** Index · Discovery

**Repository:** [kael-odin/awesome-academic-research-skills](https://github.com/kael-odin/awesome-academic-research-skills)

**License:** MIT (GitHub SPDX, 2026-12-17). This covers the index repository only, not the projects it lists.

### [awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills)

This is another bilingual index arranged by the research lifecycle. It is not the same repository as cosen1024/awesome-academic-skills. The home-page badges state a skill count and a category count, and entries note a license and whether network access or hooks are required. CC0-1.0 covers this index only. The badge counts are that repository's labels; this page did not recheck every entry. Use it to browse by stage. The index itself is not a research skill.

**Use:** Browsing a second academic-skills index

**Type:** Resource index

**Tags:** Index · Academic Skills

**Repository:** [O0000-code/awesome-academic-skills](https://github.com/O0000-code/awesome-academic-skills)

**License:** CC0-1.0 (GitHub SPDX, 2026-12-17). This covers the index repository only, not the projects it lists.


<a id="how-to-choose"></a>

## How to Choose a Skill

- Literature search: prefer a project that names a database, a search API, or a concrete source, and check whether login or a key is required.
- Literature review: look for source tracking and comparison across studies, not only a generated abstract.
- Data analysis: confirm the input format, the real dependencies, and the statistical or experimental method.
- Academic writing: see whether the skill is built for a paper structure, a discipline, or a target journal.
- Formatting: confirm support for the journal or university template you need. Current official rules win over an example in the skill.

Quality and maintenance differ. Read the upstream documentation before installing anything.

<a id="contribution"></a>

## Contribution

To suggest a skill that is directly about research, papers, analysis, or academic writing, include:

- Project name
- GitHub URL
- A short description, with the upstream document it comes from
- A category from sections 01–11
- The license, and the file that states it

General-purpose tools that are not about research do not belong here. Mark an index as an index. Do not describe it as a skill that performs a task.

See [CONTRIBUTING.en-US.md](CONTRIBUTING.en-US.md).

<a id="license"></a>

## License and Disclaimer

Third-party work listed here remains with its authors and repositories. Function, license, limits, and maintenance follow the upstream project. ScholarKit does not represent those teams.

A missing license is not permission to copy, modify, or redistribute. SPDX labels come from the GitHub API on 2026-12-17 and describe the repository license detected that day. Where a skill front matter conflicts with the repository license, the entry states the conflict. `Imbad0202/academic-research-skills` is CC BY-NC 4.0 and is linked only. This repository has not chosen a root license. See [LICENSING.md](LICENSING.md).

The local notes in `skills/` and the writing prompts in `prompts/` are not the third-party projects above.
