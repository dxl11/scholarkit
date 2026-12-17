# 架构

ScholarKit 有三层。Agent 真正加载的是第三层里每个独立目录中的 `SKILL.md`，不是仓库根下任意一个文件夹。

## 三层

1. 根目录 `SKILL.md` 是路由器，安装后的名称是 `scholarkit`。它只决定阶段、缺口和 Skill 顺序。
2. `skills/<name>/SKILL.md` 是规范 Skill。每个目录都可以单独复制到 Agent 的 skills 目录。
3. `prompts/`、`references/` 和 `scripts/` 是被 Skill 点名后才读取的指令、资料和本地检查工具。

## 为什么还有三份镜像

Cursor 的项目 Skill 位于 `.cursor/skills/<name>/SKILL.md`。Claude Code 位于 `.claude/skills/<name>/SKILL.md`。Codex 从 `.agents/skills/<name>/SKILL.md` 发现 Skill。仓库里的 `skills/` 不会被这三个位置自动代替。

`python scripts/sync_agent_skills.py` 把规范文件复制到上述三处，并写入 `.scholarkit-managed`。没有该标记的同名目录不会被覆盖。

本次只确认了文件被写到这些路径，并与规范文件一致。没有在本机启动 Claude Code 或 Codex 做运行时加载测试。Cursor 的发现规则以当前环境中的 Skill 作者说明为准：项目 Skill 是一个含 `SKILL.md` 的目录。

## 任务怎么交接

路由器先写缺口。缺口会阻断后续 Skill 时，不继续调用。例如没有论文就不能写研究现状，没有统计输出就不能写结果数字。

上一步的表、检索式或诊断清单是下一步的输入。不把全部 Skill 放进同一次任务。

## English summary

The root `SKILL.md` routes tasks. Each directory in `skills/` is the canonical skill. The sync script copies them into `.cursor/skills`, `.claude/skills`, and `.agents/skills`, which are the locations those agents document. Prompts and references stay in the repository and are read only when a skill names them.
