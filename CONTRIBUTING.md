# 贡献指南

[中文](CONTRIBUTING.md) · [English](CONTRIBUTING.en-US.md)

感谢你为 **ScholarKit** 做贡献。本仓库收录科研 Skill、可复用指令和配套文档。新增 Skill 时修改 `skills/<name>/SKILL.md`，然后运行 `python scripts/sync_agent_skills.py` 与 `python scripts/validate_skills.py`。不要把未授权的第三方 Skill 原文复制进来。

## 可以贡献什么

1. **新的论文写作指令**（明确阶段与场景）  
2. **优化已有指令**（更清晰的变量、输出结构、约束）  
3. **文档修正**（README、Getting Started、规范与诚信说明）  
4. **链接与分类维护**

## 如何提交新指令

### 1. 选择分类

把条目放在 `prompts/` 下对应阶段目录中：

| 目录 | 阶段 |
| --- | --- |
| `01-topic-selection` | 选题 |
| `02-research-proposal` | 开题 / 研究计划 |
| `03-literature-search-reading` | 文献检索与阅读 |
| `04-literature-review` | 文献综述 |
| `05-research-methodology` | 研究设计与方法 |
| `06-data-analysis` | 数据分析与结果呈现 |
| `07-academic-writing` | 正文写作 |
| `08-revision-proofreading` | 修改与润色（预留） |
| `09-final-review` | 终稿检查 |

若现有分类都不合适，先开 Issue 讨论，不要随意新建顶层目录。

### 2. 命名与文件结构

```text
prompts/<category>/<entry-slug>/
  zh-CN.md
  en-US.md
```

- `<entry-slug>` 使用小写英文短横线，简洁描述用途。  
- **必须**同时提供中文与英文版本。

### 3. 指令质量要求

请对照 [docs/prompt-guidelines.md](docs/prompt-guidelines.md)：

- 说明适用场景与目标  
- 明确角色、任务、步骤、输出结构与约束  
- 占位变量清晰  
- 禁止诱导伪造文献、数据或访谈内容  
- 中英语义对齐（非机械翻译）

不要只提交一句模糊的「帮我写论文」类对话。

### 4. 提交前自检

- [ ] Markdown 排版正常  
- [ ] `zh-CN.md` 与 `en-US.md` 齐全  
- [ ] 无隐私数据与未授权版权内容  
- [ ] 已阅读 [docs/academic-integrity.md](docs/academic-integrity.md)  
- [ ] 如新增对外入口，已更新 README 链接  

### 5. Pull Request

1. Fork 本仓库并创建分支。  
2. 添加或修改文件。  
3. 发起 PR，说明：适用场景、解决的问题、与现有指令的差异。  

## 如何优化已有指令

- 保持核心用途不变。  
- 在 PR 中说明改动动机（例如：补约束、澄清变量、修正歧义）。  
- 同步更新中英文。  

## 不被接受的贡献

- 鼓励学术不端或规避规范的内容  
- 无场景、无结构的低质量提示词  
- 编造「已有指令 / 用户量 / 测评结果」等宣传性内容  
- 破坏双语对应关系的单侧提交（无说明的例外）  

有疑问请先通过 Issue 与维护者沟通。
