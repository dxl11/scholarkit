# -*- coding: utf-8 -*-
"""把规范 Skill 复制到 Cursor、Claude Code 和 Codex 会扫描的目录。

仓库内的规范位置是根目录 SKILL.md 和 skills/<name>/SKILL.md。
这三个产品不会把任意的 skills/ 目录当作已安装 Skill，因此需要显式镜像：

- .cursor/skills/<name>/SKILL.md
- .claude/skills/<name>/SKILL.md
- .agents/skills/<name>/SKILL.md

镜像目录只替换带有 .scholarkit-managed 标记的文件夹，避免覆盖用户自己放入的同名 Skill。
"""

import argparse
import filecmp
import shutil
import sys
from pathlib import Path

from scholarkit_errors import ScholarKitError

ROOT = Path(__file__).resolve().parents[1]
MARKER = ".scholarkit-managed"
PROJECT_MIRRORS = (
    ROOT / ".cursor" / "skills",
    ROOT / ".claude" / "skills",
    ROOT / ".agents" / "skills",
)


def canonical_skills():
    """收集需要安装的 Skill 名称和规范目录。

    @return 名称到源目录的字典；scholarkit 指向临时逻辑上的根入口
    @raises ScholarKitError 缺少根入口或子 Skill 时
    """
    router = ROOT / "SKILL.md"
    if not router.is_file():
        raise ScholarKitError("缺少根目录 SKILL.md")
    base = ROOT / "skills"
    if not base.is_dir():
        raise ScholarKitError("缺少 skills 目录")
    found = {}
    for directory in sorted(path for path in base.iterdir() if path.is_dir()):
        if (directory / "SKILL.md").is_file():
            found[directory.name] = directory
    if not found:
        raise ScholarKitError("skills 目录中没有 SKILL.md")
    if "scholarkit" in found:
        raise ScholarKitError("请使用根目录 SKILL.md 作为 scholarkit，不要再放一份在 skills/ 下")
    return found


def _prepare_destination(destination):
    """清空或创建由 ScholarKit 管理的目标目录。

    @param destination 目标 Skill 目录
    @return None
    @raises ScholarKitError 目标已存在但不是本工具创建时
    """
    if destination.exists():
        marker = destination / MARKER
        if not marker.is_file():
            raise ScholarKitError(
                "目标已存在且不是 ScholarKit 镜像，已停止：{0}".format(destination)
            )
        shutil.rmtree(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)


def install_skill(source_dir, destination_root, name):
    """复制一个 Skill 目录。

    @param source_dir 含 SKILL.md 的规范目录
    @param destination_root Agent 的 skills 根目录
    @param name Skill 目录名
    @return 目标目录
    @raises ScholarKitError 复制失败或目标冲突时
    """
    destination = destination_root / name
    try:
        _prepare_destination(destination)
        shutil.copytree(source_dir, destination)
        (destination / MARKER).write_text("scholarkit\n", encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法安装 {0}".format(name), exc) from exc
    return destination


def install_router(destination_root):
    """把根入口安装为名为 scholarkit 的 Skill。

    @param destination_root Agent 的 skills 根目录
    @return 目标目录
    @raises ScholarKitError 复制失败时
    """
    destination = destination_root / "scholarkit"
    try:
        _prepare_destination(destination)
        destination.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / "SKILL.md", destination / "SKILL.md")
        (destination / MARKER).write_text("scholarkit\n", encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法安装根入口", exc) from exc
    return destination


def remove_stale(destination_root, names):
    """删除镜像中已经不再存在的 ScholarKit Skill。

    @param destination_root Agent 的 skills 根目录
    @param names 当前应保留的 Skill 名称集合
    @return 删除的目录名列表
    @raises ScholarKitError 无法删除时
    """
    removed = []
    if not destination_root.exists():
        return removed
    for path in destination_root.iterdir():
        if not path.is_dir() or path.name in names:
            continue
        if not (path / MARKER).is_file():
            continue
        try:
            shutil.rmtree(path)
        except OSError as exc:
            raise ScholarKitError("无法删除过期镜像 {0}".format(path), exc) from exc
        removed.append(path.name)
    return removed


def sync_to(destination_root, skills):
    """把全部规范 Skill 同步到一个 skills 根目录。

    @param destination_root 目标 skills 目录
    @param skills canonical_skills 的返回值
    @return 已安装名称元组
    @raises ScholarKitError 安装失败时
    """
    destination_root.mkdir(parents=True, exist_ok=True)
    names = set(skills)
    names.add("scholarkit")
    for name, source in skills.items():
        install_skill(source, destination_root, name)
    install_router(destination_root)
    remove_stale(destination_root, names)
    return tuple(sorted(names))


def mirrors_match(destination_root, skills):
    """比较目标镜像是否与规范文件一致。

    @param destination_root 目标 skills 目录
    @param skills 规范 Skill 映射
    @return True 表示一致
    @raises 不抛出；由调用方决定如何报告
    """
    router_target = destination_root / "scholarkit" / "SKILL.md"
    if not router_target.is_file():
        return False
    if not filecmp.cmp(ROOT / "SKILL.md", router_target, shallow=False):
        return False
    for name, source in skills.items():
        target = destination_root / name / "SKILL.md"
        source_file = source / "SKILL.md"
        if not target.is_file() or not filecmp.cmp(source_file, target, shallow=False):
            return False
    return True


def main(argv=None):
    """命令行入口。

    @param argv 参数列表
    @return 0 表示成功，1 表示失败
    @raises 不向外抛出
    """
    parser = argparse.ArgumentParser(description="同步 ScholarKit Skill 到 Agent 发现目录")
    parser.add_argument("--dest", help="额外复制到该目录下的 skills 子目录，用于测试")
    parser.add_argument("--user", action="store_true", help="同时安装到当前用户的三个个人 Skill 目录")
    parser.add_argument("--check", action="store_true", help="只检查项目镜像，不写入")
    args = parser.parse_args(argv)
    try:
        skills = canonical_skills()
        if args.check:
            mismatched = [
                str(path.relative_to(ROOT))
                for path in PROJECT_MIRRORS
                if not mirrors_match(path, skills)
            ]
            if mismatched:
                raise ScholarKitError("镜像不是最新：{0}".format(", ".join(mismatched)))
            print("OK check")
            return 0
        for mirror in PROJECT_MIRRORS:
            installed = sync_to(mirror, skills)
        if args.dest:
            sync_to(Path(args.dest) / "skills", skills)
        if args.user:
            home = Path.home()
            for folder in (
                home / ".cursor" / "skills",
                home / ".claude" / "skills",
                home / ".agents" / "skills",
            ):
                sync_to(folder, skills)
        print("OK installed={0} mirrors={1}".format(len(installed), len(PROJECT_MIRRORS)))
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
