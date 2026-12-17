# -*- coding: utf-8 -*-
"""检查 BibTeX 的条目键、括号和常见字段。

这是本地语法检查，不查询文献数据库，也不能证明条目对应真实论文。
"""

import argparse
import re
import sys

from scholarkit_errors import ScholarKitError

ENTRY_RE = re.compile(r"@(?P<type>[A-Za-z]+)\s*\{\s*(?P<key>[^,\s]+)\s*,", re.S)
REQUIRED = {
    "article": ("author", "title", "journal", "year"),
    "book": ("author", "title", "year"),
    "inproceedings": ("author", "title", "booktitle", "year"),
    "incollection": ("author", "title", "booktitle", "year"),
    "phdthesis": ("author", "title", "school", "year"),
    "mastersthesis": ("author", "title", "school", "year"),
}


def load_bibtex(path):
    """读取 BibTeX 文件。

    @param path 文件路径
    @return 文件全文
    @raises ScholarKitError 文件不存在或无法解码时
    """
    try:
        return open(path, "r", encoding="utf-8").read()
    except OSError as exc:
        raise ScholarKitError("无法读取 BibTeX 文件", exc) from exc
    except UnicodeError as exc:
        raise ScholarKitError("BibTeX 不是 UTF-8 文本", exc) from exc


def _entry_body(text, start):
    """从起始花括号之后截取平衡的条目正文。

    @param text 完整 BibTeX 文本
    @param start 条目头正则匹配的结束位置
    @return (正文, 正文结束位置)
    @raises ScholarKitError 花括号不平衡时
    """
    depth = 1
    index = start
    while index < len(text):
        char = text[index]
        if char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth == 0:
                return text[start:index], index + 1
        index += 1
    raise ScholarKitError("BibTeX 花括号不平衡")


def _fields(body):
    """提取条目字段名。

    @param body 条目花括号内、键之后的文本
    @return 小写字段名集合
    @raises 不抛出 ScholarKitError
    """
    names = set()
    for match in re.finditer(r"(?m)^\s*([A-Za-z][\w-]*)\s*=", body):
        names.add(match.group(1).lower())
    return names


def check_bibtex(text):
    """检查 BibTeX 文本。

    @param text BibTeX 全文
    @return 问题字符串列表；空列表表示未发现本检查覆盖的问题
    @raises ScholarKitError 文本为空或括号无法闭合时
    """
    if not isinstance(text, str) or not text.strip():
        raise ScholarKitError("BibTeX 内容为空")
    if text.count("{") != text.count("}"):
        raise ScholarKitError("BibTeX 花括号数量不相等")
    issues = []
    seen = {}
    cursor = 0
    found = 0
    for match in ENTRY_RE.finditer(text):
        if match.start() < cursor:
            continue
        entry_type = match.group("type").lower()
        if entry_type in ("comment", "string", "preamble"):
            continue
        key = match.group("key")
        found += 1
        seen[key] = seen.get(key, 0) + 1
        body, cursor = _entry_body(text, match.end())
        fields = _fields(body)
        for field in REQUIRED.get(entry_type, ("title",)):
            if field not in fields:
                issues.append("{0}: 缺少字段 {1}".format(key, field))
    if found == 0:
        issues.append("没有发现 BibTeX 条目")
    for key, count in sorted(seen.items()):
        if count > 1:
            issues.append("{0}: 引用键重复 {1} 次".format(key, count))
    return issues


def main(argv=None):
    """命令行入口。

    @param argv 参数列表
    @return 0 表示未发现问题，1 表示有问题或读取失败
    @raises 不向外抛出
    """
    parser = argparse.ArgumentParser(description="检查 BibTeX 条目键和常见字段")
    parser.add_argument("bib_path")
    args = parser.parse_args(argv)
    try:
        issues = check_bibtex(load_bibtex(args.bib_path))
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
