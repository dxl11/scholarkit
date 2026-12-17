# Contributing Guide

[中文](CONTRIBUTING.md) · [English](CONTRIBUTING.en-US.md)

Thank you for contributing to **ScholarKit**. This repository accepts research skills, reusable prompts, and documentation. Add a skill under `skills/<name>/SKILL.md`, then run `python scripts/sync_agent_skills.py` and `python scripts/validate_skills.py`. Do not copy third-party skill text unless its license and attribution are confirmed.

## What you can contribute

1. **New academic-writing prompts** with a clear stage and use case  
2. **Improvements to existing prompts** (clearer variables, structure, constraints)  
3. **Documentation fixes** (README, Getting Started, guidelines, integrity)  
4. **Link and taxonomy maintenance**

## Submit a new prompt

### 1. Choose a category

Place the entry under the matching folder in `prompts/`:

| Directory | Stage |
| --- | --- |
| `01-topic-selection` | Topic selection |
| `02-research-proposal` | Research proposal |
| `03-literature-search-reading` | Literature search and reading |
| `04-literature-review` | Literature review |
| `05-research-methodology` | Research design and methods |
| `06-data-analysis` | Data analysis and results presentation |
| `07-academic-writing` | Academic writing |
| `08-revision-proofreading` | Revision and proofreading (reserved) |
| `09-final-review` | Final review |

If no category fits, open an Issue before creating a new top-level folder.

### 2. Naming and layout

```text
prompts/<category>/<entry-slug>/
  zh-CN.md
  en-US.md
```

- Use a short lowercase kebab-case `<entry-slug>`.  
- Provide **both** Chinese and English files.

### 3. Quality bar

Follow [docs/prompt-guidelines.en-US.md](docs/prompt-guidelines.en-US.md):

- State scenario and goal  
- Make role, task, steps, output, and constraints explicit  
- Use clear placeholders  
- Forbid fabricated literature, data, or interview quotes  
- Keep bilingual meaning aligned (not word-for-word translation)

Do not submit vague “write my thesis” one-liners.

### 4. Pre-submit checklist

- [ ] Markdown renders cleanly  
- [ ] Both `zh-CN.md` and `en-US.md` exist  
- [ ] No private data or unauthorized copyrighted material  
- [ ] You have read [docs/academic-integrity.md](docs/academic-integrity.md)  
- [ ] README links updated if you added a public entry  

### 5. Pull Request

1. Fork and branch.  
2. Add or edit files.  
3. Open a PR describing the use case, problem solved, and difference from existing prompts.

## Improve existing prompts

- Preserve the core use case.  
- Explain the motivation in the PR.  
- Update both languages together.

## What we will not accept

- Content that encourages academic misconduct  
- Low-structure prompts without a writing scenario  
- Marketing claims about nonexistent features, users, or benchmarks  
- One-language-only submissions without justification  

Questions? Open an Issue first.
