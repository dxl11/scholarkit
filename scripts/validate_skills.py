# -*- coding: utf-8 -*-
"""检查 ScholarKit Skill 的结构、路径和安装镜像。

不调用外部服务。路径检查只针对仓库内的 prompts、references、scripts、skills 和 docs。
"""

import hashlib
import re
import sys
from pathlib import Path

from scholarkit_errors import ScholarKitError

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SECTIONS = (
    "## 1. Purpose",
    "## 2. When to Use",
    "## 3. When Not to Use",
    "## 4. Required Inputs",
    "## 5. Workflow",
    "## 6. Execution Instructions",
    "## 7. Quality Control",
    "## 8. Output Format",
    "## 9. Limitations",
    "## 10. References",
)
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
PATH_RE = re.compile(
    r"(?<![\w./-])((?:prompts|references|scripts|skills|docs)/[A-Za-z0-9_./-]+\.(?:md|py))"
)
MIRRORS = (
    ROOT / ".agents" / "skills",
    ROOT / ".claude" / "skills",
    ROOT / ".cursor" / "skills",
)


def read_text(path):
    """按 UTF-8 读取文本。

    @param path 文件路径
    @return 文件内容
    @raises ScholarKitError 无法读取时
    """
    try:
        return Path(path).read_text(encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法读取 {0}".format(path), exc) from exc
    except UnicodeError as exc:
        raise ScholarKitError("文件不是 UTF-8：{0}".format(path), exc) from exc


def parse_frontmatter(text, path):
    """解析 SKILL.md 开头的 YAML 前置信息。

    只接受本仓库使用的单行 name 和双引号 description，避免把任意 YAML 当成已校验。

    @param text 文件全文
    @param path 用于报错的路径
    @return (name, description, body)
    @raises ScholarKitError 前置信息缺失或字段不合法时
    """
    if not text.startswith("---\n"):
        raise ScholarKitError("{0} 缺少前置信息".format(path))
    end = text.find("\n---\n", 4)
    if end < 0:
        raise ScholarKitError("{0} 的前置信息没有结束".format(path))
    header = text[4:end]
    body = text[end + 5 :]
    name = None
    description = None
    for line in header.splitlines():
        if line.startswith("name: "):
            name = line[6:].strip().strip('"')
        elif line.startswith('description: "'):
            if not line.endswith('"'):
                raise ScholarKitError("{0} 的 description 必须是一行双引号文本".format(path))
            description = line[len('description: "') : -1]
    if not name or not description:
        raise ScholarKitError("{0} 缺少 name 或 description".format(path))
    if not NAME_RE.match(name) or len(name) > 64:
        raise ScholarKitError("{0} 的 name 不符合小写连字符规范".format(path))
    if len(description) > 1024:
        raise ScholarKitError("{0} 的 description 超过 1024 字符".format(path))
    if description.startswith(("You ", "I ", "你", "我")):
        raise ScholarKitError("{0} 的 description 需要使用第三人称".format(path))
    return name, description, body


def skill_dirs():
    """列出规范目录中的 Skill。

    @return skills 目录下包含 SKILL.md 的子目录列表
    @raises ScholarKitError 目录缺失时
    """
    base = ROOT / "skills"
    if not base.is_dir():
        raise ScholarKitError("缺少 skills 目录")
    return sorted(path for path in base.iterdir() if (path / "SKILL.md").is_file())


def check_skill_file(path, expected_name):
    """检查单个 SKILL.md 的必要章节和仓库路径。

    @param path SKILL.md 路径
    @param expected_name 目录名，须与 name 一致
    @return 问题列表
    @raises ScholarKitError 文件无法读取或前置信息损坏时
    """
    text = read_text(path)
    issues = []
    name, description, body = parse_frontmatter(text, path)
    if name != expected_name:
        issues.append("{0}: name 为 {1}，目录为 {2}".format(path, name, expected_name))
    if len(text.splitlines()) > 500:
        issues.append("{0}: 超过 500 行".format(path))
    for section in REQUIRED_SECTIONS:
        if section not in body:
            issues.append("{0}: 缺少 {1}".format(path, section))
    if len(description) < 80:
        issues.append("{0}: description 过短，不足以说明调用条件".format(path))
    for section_name, needle in (
        ("输入", "## 4. Required Inputs"),
        ("流程", "## 5. Workflow"),
        ("输出", "## 8. Output Format"),
        ("质量", "## 7. Quality Control"),
    ):
        if needle not in body:
            issues.append("{0}: 缺少{1}章节".format(path, section_name))
    for match in PATH_RE.findall(text):
        if not (ROOT / match).exists():
            issues.append("{0}: 引用不存在 {1}".format(path, match))
    return issues


def file_hash(path):
    """计算文件 SHA-256。

    @param path 文件路径
    @return 十六进制摘要
    @raises ScholarKitError 无法读取时
    """
    try:
        return hashlib.sha256(Path(path).read_bytes()).hexdigest()
    except OSError as exc:
        raise ScholarKitError("无法计算摘要：{0}".format(path), exc) from exc


def check_mirrors(canonical):
    """确认三个 Agent 目录中的镜像与规范文本一致。

    @param canonical name 到规范 SKILL.md 的映射
    @return 问题列表
    @raises ScholarKitError 摘要无法计算时
    """
    issues = []
    for mirror_root in MIRRORS:
        if not mirror_root.is_dir():
            issues.append("缺少镜像目录 {0}".format(mirror_root.relative_to(ROOT)))
            continue
        for name, source in canonical.items():
            target = mirror_root / name / "SKILL.md"
            marker = mirror_root / name / ".scholarkit-managed"
            if not target.is_file():
                issues.append("镜像缺少 {0}".format(target.relative_to(ROOT)))
                continue
            if not marker.is_file():
                issues.append("镜像缺少管理标记 {0}".format(marker.relative_to(ROOT)))
            if file_hash(target) != file_hash(source):
                issues.append("镜像与规范不一致 {0}".format(target.relative_to(ROOT)))
    return issues


def validate(check_mirror=True):
    """执行全部 Skill 检查。

    @param check_mirror 是否同时检查 Agent 发现目录
    @return 问题列表
    @raises ScholarKitError 仓库结构无法读取时
    """
    issues = []
    names = []
    canonical = {}
    for directory in skill_dirs():
        names.append(directory.name)
        skill_file = directory / "SKILL.md"
        issues.extend(check_skill_file(skill_file, directory.name))
        canonical[directory.name] = skill_file
    if len(names) != len(set(names)):
        issues.append("存在重复 Skill 目录名")
    router = ROOT / "SKILL.md"
    issues.extend(check_skill_file(router, "scholarkit"))
    canonical["scholarkit"] = router
    if "scholarkit" in names:
        issues.append("skills/scholarkit 与根入口重复，请只保留根 SKILL.md")
    if check_mirror:
        issues.extend(check_mirrors(canonical))
    return issues


def main(argv=None):
    """命令行入口。

    @param argv 参数列表；支持 --skip-mirrors
    @return 0 表示通过，1 表示失败
    @raises 不向外抛出
    """
    check_mirror = "--skip-mirrors" not in (argv if argv is not None else sys.argv[1:])
    try:
        issues = validate(check_mirror)
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if issues:
        print("\n".join(issues))
        return 1
    print("OK skills={0}".format(len(skill_dirs()) + 1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
