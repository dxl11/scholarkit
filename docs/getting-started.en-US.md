# Getting Started

[中文](getting-started.md) · [English](getting-started.en-US.md)

Welcome to **ScholarKit**, a research-skill toolkit that still includes the original writing prompts.

## What ScholarKit does

The `scholarkit` router selects one or more skills under `skills/` for topic selection, search, reading, design, analysis, writing, and review. Prompts can still be copied on their own.

Skills stop when literature or data is missing. See [Architecture](architecture.md).

It does **not** auto-write your thesis, guarantee publication, or replace your scholarly judgment.

## Find a prompt

1. Open [prompts/CATALOG.md](../prompts/CATALOG.md). The README is the directory of third-party research skills.  
2. Original handbooks remain under the numbered `prompts/` folders as `zh-CN.md` and `en-US.md`.  
3. The imported 64 and 41 prompts are in `prompts/library/`.

Directory overview:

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

## Copy and use

1. Open the Markdown file.  
2. Copy the full prompt (role, steps, output format, constraints).  
3. Replace placeholders such as `[fill in]`.  
4. Add research context: major, title, literature, data access, institutional rules.  
5. Send the completed prompt to your AI model.  
6. Human-review and revise the output.

## Provide research context

More specific context yields more usable output. At minimum, consider:

- Discipline and degree stage  
- Research question or candidate title  
- Paper type and preferred methods  
- Available literature / data / cases  
- Timeline, length, and school templates  
- Institutional AI-use rules (if any)

If something is unknown, write “to be determined”—do not invent conditions.

## Work stage by stage

Use prompts that match your current bottleneck instead of pasting everything at once. A typical path:

Topic → Proposal → Search → Review → Methods → Results wording → Discussion/conclusion → Final check

The full-process set (Prompts 1–20) can be followed in order; quantitative, qualitative, and algorithm tracks follow the branching notes inside those files.

## Verify outputs

- Can authors, titles, years, and DOIs be verified?  
- Do numbers come from materials you provided?  
- Do claims stay within the evidence?  
- Do methods match the research questions?  
- Does the draft meet institutional templates and academic norms?

If not, revise the prompt or add real materials—do not accept the first draft as final.

## FAQ

**Must I use the English prompts?**  
No. Official prompts ship in both languages with aligned intent.

**May I edit prompts?**  
Yes. Adapt them to your field. Keep core constraints (no fabricated sources/data; mark uncertainty).

**Can I submit AI output as coursework?**  
Not without human review, source verification, and compliance with school/journal rules.

**What if my stage is missing?**  
Open an Issue or contribute via [CONTRIBUTING.en-US.md](../CONTRIBUTING.en-US.md).

## Next

- [Prompt Guidelines](prompt-guidelines.en-US.md)  
- [Academic Integrity](academic-integrity.md)  
- Back to the [English README](../README.en-US.md). Writing prompts are listed in [prompts/CATALOG.md](../prompts/CATALOG.md).  
