# -*- coding: utf-8 -*-
"""检查 Markdown 标题层级和空标题段。

用于论文大纲和 Skill 文档的结构初检，不判断学术内容是否正确。
"""

import argparse
import re
import sys
from pathlib import Path

from scholarkit_errors import ScholarKitError

HEADING_RE = re.compile(r"^(#{1,6})\s+(\S.*)$")


def check_markdown(text):
    """检查 Markdown 标题结构。

    @param text Markdown 全文
    @return 问题列表；空列表表示未发现结构问题
    @raises ScholarKitError 文本不是字符串或没有任何标题时
    """
    if not isinstance(text, str):
        raise ScholarKitError("Markdown 内容必须是字符串")
    lines = text.splitlines()
    headings = []
    for number, line in enumerate(lines, start=1):
        match = HEADING_RE.match(line.strip())
        if match:
            headings.append((number, len(match.group(1)), match.group(2).strip()))
    if not headings:
        raise ScholarKitError("文档没有 Markdown 标题")
    issues = []
    for index, (line_no, level, title) in enumerate(headings):
        if index == 0 and level != 1:
            issues.append("第 {0} 行：文档不是从一级标题开始".format(line_no))
        if index > 0:
            previous = headings[index - 1][1]
            if level > previous + 1:
                issues.append(
                    "第 {0} 行：标题从 {1} 级跳到 {2} 级（{3}）".format(
                        line_no, previous, level, title
                    )
                )
        end = headings[index + 1][0] - 1 if index + 1 < len(headings) else len(lines)
        body = "\n".join(lines[line_no:end]).strip()
        if not body and index != len(headings) - 1:
            issues.append("第 {0} 行：标题「{1}」下面没有内容".format(line_no, title))
    return issues


def check_file(path):
    """读取并检查一个 Markdown 文件。

    @param path 文件路径
    @return 问题列表
    @raises ScholarKitError 文件无法读取或没有标题时
    """
    file_path = Path(path)
    try:
        text = file_path.read_text(encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法读取 Markdown：{0}".format(file_path), exc) from exc
    except UnicodeError as exc:
        raise ScholarKitError("Markdown 不是 UTF-8：{0}".format(file_path), exc) from exc
    return check_markdown(text)


def main(argv=None):
    """命令行入口。

    @param argv 参数列表
    @return 0 表示通过，1 表示有问题
    @raises 不向外抛出
    """
    parser = argparse.ArgumentParser(description="检查 Markdown 标题结构")
    parser.add_argument("markdown_path")
    args = parser.parse_args(argv)
    try:
        issues = check_file(args.markdown_path)
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    if not issues:
        print("OK")
        return 0
    print("\n".join(issues))
    return 1


if __name__ == "__main__":
    sys.exit(main())
