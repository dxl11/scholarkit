# Prompt Guidelines

[中文](prompt-guidelines.md) · [English](prompt-guidelines.en-US.md)

This document defines how ScholarKit prompts should be designed, written, and reviewed.

## Design principles

1. **Serve real thesis tasks** — each prompt maps to a clear writing stage and use case.  
2. **Be executable** — after placeholders are filled, the prompt should run as-is.  
3. **Evidence first** — forbid fabricated literature, data, and unverified claims.  
4. **Stay structured** — role, task, steps, output, and constraints should be separable.  
5. **Stay reusable** — prefer templates over one-off title lock-in (except example fields).  
6. **Stay bilingual** — Chinese and English express the same goals and constraints, not literal word swaps.

## Recommended structure

Mature prompts should usually include (without forcing a rigid template onto existing handbooks):

| Element | Purpose |
| --- | --- |
| Title | Prompt name |
| Description | One-line purpose |
| Use Cases | When to use it |
| Role | Role the AI should play |
| Context | Research background the user must provide |
| Task | Concrete work to perform |
| Requirements | Steps and execution rules |
| Output Format | Expected structure |
| Constraints | Limits, especially academic-integrity rules |
| Quality Criteria | Self-check / acceptance criteria |

Long existing handbooks may keep their native structure if the core use case remains intact.

## Placeholder conventions

- Use clear markers such as `[fill in]` or paste blocks.  
- Explain what each variable means; allow “to be determined” when unknown.  
- Do not push users to invent institutional rules, data access, or citations.

## Output conventions

- When asking for tables or outlines, specify required columns or levels.  
- When asking for sample paragraphs, mark where real literature must be added.  
- Distinguish plans/hypotheses from verified findings.

## Academic accuracy rules

Prompts should explicitly (or equivalently) require:

- No fabricated authors, papers, journals, DOIs, data, or interview quotes.  
- Mark missing information as “to be verified / to be supplemented.”  
- Do not convert correlation into proven causation.  
- Remind users to follow institutional and journal AI policies.

## Bilingual maintenance

- Ship `zh-CN.md` and `en-US.md` as a pair in the same entry folder.  
- Keep goals, constraints, and output requirements aligned.  
- When one language changes, review the other.

## Review checklist

Before merge:

- [ ] Clear scenario and goal  
- [ ] Explicit input variables  
- [ ] Concrete output structure  
- [ ] No encouragement of misconduct  
- [ ] No major contradictions or empty padding  
- [ ] Both languages present and aligned  
- [ ] Readable Markdown  
- [ ] README/docs links updated if needed  

See also [academic-integrity.md](academic-integrity.md).  
