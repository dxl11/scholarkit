# 第三方科研 Skill 的使用边界

ScholarKit 的 Skill 文本、指令和工作流由本仓库编写。候选清单里的 GitHub 项目只作为能力版图和许可审查对象。

## 允许的做法

- 记录仓库地址、作者公开的许可和目录规模。
- 按许可状态决定能否进一步研究其实现。
- 用自己的步骤覆盖同一类科研任务，例如选题、检索、综述、设计和审稿。

## 禁止的做法

- 复制上游 `SKILL.md`、提示词、脚本或论文语料。
- 把 CC BY-NC 4.0 的 `Imbad0202/academic-research-skills` 放进本仓库。该仓库 LICENSE 已核对为署名—非商业。
- 把没有 LICENSE 的 `xiaou61/thesis-skills` 视为可以再分发。
- 修改根目录许可证。本仓库目前没有 LICENSE 文件，维护者尚未选择开源许可证。
- 用某一学科软件包的目录名声称 ScholarKit 已经提供该能力。K-Dense 的 177 个目录里，大部分是生物信息、化学和实验室工具，当前版本没有实现。

## 文件

- [catalog.md](catalog.md)：69 条候选和 10 条索引，外加本次核对的许可。
- 候选表原件不在本仓库中。重新生成目录时运行 `python scripts/build_source_catalog.py`，并提供那份 xlsx。

## 本次实际查看了什么

2026-12-17 查看了任务指定仓库的根目录、GitHub 许可字段，以及许可识别不稳定时的 LICENSE 开头。对 PaperCraft、academic-search、academic-researcher、academic-writing-skill 和 thesis-skills，只提取了标题来判断它们是单文件 Skill 还是套件，没有把正文写入本仓库。

由此确认的结构差异是：有的项目用一个很长的根 `SKILL.md` 覆盖全文写作，有的把能力拆到 `skills/<name>/`。ScholarKit 采用拆分，并把根 `SKILL.md` 只作为路由器。Agent 不会自动扫描仓库里任意的 `skills/`，所以安装脚本会把每个 Skill 镜像到 `.cursor/skills`、`.claude/skills` 和 `.agents/skills`。
