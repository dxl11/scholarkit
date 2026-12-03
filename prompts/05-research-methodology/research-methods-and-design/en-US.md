# GPT Thesis Full-Process Prompts: Research Methods and Design (Prompts 6–9)

When using: copy the relevant prompt and replace `[fill in]` with real information; mark missing items as `[to be supplemented]`.

Source: GPT Thesis Full-Process Prompt Ultimate Edition

## Stage C: Research Methods and Design

### Prompt 6｜Research Methods Chapter Design

My research question is `[fill in]`, the research type is `[quantitative/qualitative/mixed methods]`, the intended methods are `[fill in]`, and the research object and data sources are `[fill in]`. Please design a complete Chapter 3 “Research Methods and Design” framework, stating what each section should cover and what evidence is needed.

1. **Research paradigm**: Explain the epistemological and methodological stance and its fit with the question/methods; avoid using paradigm labels as decoration.
2. **Research design**: Specify research type, unit of analysis, temporal dimension, comparative logic, and rationale for selection; explain why alternative designs are less suitable.
3. **Sample and data**: Define the population, sampling frame, sampling method, inclusion/exclusion criteria, sample size, and justification. Quantitative work should address power or precision; qualitative work should address information richness, heterogeneity, and saturation.
4. **Measurement and instruments**: Describe scales, questionnaires, interview guides, experimental equipment, or dataset sources, plus development process, reliability/validity, or quality control.
5. **Data collection procedures**: Write recruitment, implementation, recording, cleaning, and storage in chronological order to support replication.
6. **Data analysis**: Specify concrete steps, statistical tests or coding methods, software, and versions; do not invent versions.
7. **Ethics and transparency**: Address informed consent, privacy protection, data security, ethics approval, and material availability.

Finally check whether question—data type—design—analysis are aligned, and point out missing information.

---

### Prompt 7｜Algorithm or Model Technical Details

The model used or proposed in the study is `[fill in]`, the target task is `[fill in]`, and the input data and output results are `[fill in]`. The model’s actual structure, formulas, or code materials are as follows: `[paste]`. Based on this, write a reproducible technical methods chapter.

1. **Overall architecture**: Describe modules, data flow, inputs/outputs, and training and inference pipelines; provide a textual description of the architecture diagram.
2. **Component principles**: Explain each component used, mathematical definitions, key formulas, parameter meanings, and design rationale. Do not pad with generic network structures that the actual model does not include.
3. **Objective function and optimization**: Specify the loss function, optimizer, learning rate, batch size, regularization, stopping criteria, and key hyperparameters.
4. **Complexity and implementation**: State time/space complexity, computing environment, dependencies, software versions, hardware, and random seeds (if applicable).
5. **Pseudocode**: Provide clear training or inference pseudocode with variable names consistent with symbols in the text.
6. **Reproducibility check**: List parameters, data processing, and implementation details still missing for replication. Do not invent formulas, experimental parameters, or model performance.

---

### Prompt 8｜Experimental Design Rigor Review

My research hypothesis is `[fill in]`, the experimental design is `[fill in]`, and the independent variables, dependent variables, control variables, experimental and control groups, sample, and experimental procedures are respectively `[fill in]`. Please review to academic peer-reviewer standards:

1. **Internal validity**: Identify selection bias, confounding, history effects, maturation effects, testing effects, experimenter effects, and attrition bias; recommend applicable remedies such as randomization, blinding, controls, covariate adjustment, or sensitivity analysis.
2. **External validity**: Analyze whether the sample, context, time, and task represent the target population or application setting, and state the boundaries of generalizability.
3. **Construct validity**: Check whether variable operationalizations truly reflect theoretical constructs, and whether there is inadequate validity or common method bias.
4. **Statistical conclusion validity**: Check whether sample size, statistical power, model assumptions, multiple comparisons, and missing/outlier handling are reasonable.
5. **Improvement plan**: List items as “risk—possible impact—improvement method—statement when it cannot be eliminated.”

**Output**: review table + approximately 300-word methods defense paragraph. Do not exaggerate that the design has fully eliminated bias.

---

### Prompt 9｜Qualitative Research Quality Assurance

My qualitative research adopts `[case study/grounded theory/phenomenology/ethnography/other]`, the research object and data sources are `[fill in]`, and the analytic method is `[fill in]`. Please design a quality assurance plan consistent with that research tradition.

Discuss **credibility, transferability, dependability, and confirmability** separately, and for each propose 3–4 executable strategies aligned with this study.

Consider triangulation, member checking, thick description, audit trail, researcher reflexivity, coding process documentation, negative case analysis, peer debriefing, and cross-validation of data sources, but must explain applicability conditions and concrete practices.

Do not treat member checking, intercoder agreement, or data saturation as mandatory standard procedures for all qualitative research. Distinguish quality criteria across research traditions, and provide a methods description paragraph that can be written directly into the thesis.

---
