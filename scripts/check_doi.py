# -*- coding: utf-8 -*-
"""检查 DOI 字符串的语法。

只判断格式，不访问 Crossref、doi.org 或其他网络服务，因此不能证明文献存在。
"""

import argparse
import re
import sys

from scholarkit_errors import ScholarKitError

DOI_RE = re.compile(r"^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$")


def normalize_doi(value):
    """去掉空白和常见前缀，得到待检查的 DOI。

    @param value 用户给出的 DOI 或 doi.org 链接
    @return 去掉前缀后的字符串
    @raises ScholarKitError 输入不是字符串或为空时
    """
    if not isinstance(value, str):
        raise ScholarKitError("DOI 必须是字符串")
    text = value.strip()
    if not text:
        raise ScholarKitError("DOI 为空")
    lowered = text.lower()
    for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
        if lowered.startswith(prefix):
            text = text[len(prefix):]
            break
    return text.strip()


def check_doi(value):
    """判断一个 DOI 的语法是否可接受。

    @param value 原始 DOI 文本
    @return (是否通过, 规范化后的文本)
    @raises ScholarKitError 输入为空时
    """
    normalized = normalize_doi(value)
    return DOI_RE.match(normalized) is not None, normalized


def main(argv=None):
    """从文件或参数读取 DOI 并逐条报告。

    @param argv 参数列表
    @return 0 表示全部通过，1 表示存在无效项或读取失败
    @raises 不向外抛出
    """
    parser = argparse.ArgumentParser(description="检查 DOI 语法，不访问网络")
    parser.add_argument("values", nargs="*", help="直接传入的 DOI")
    parser.add_argument("--file", help="每行一个 DOI 的文本文件")
    args = parser.parse_args(argv)
    values = list(args.values)
    if args.file:
        try:
            file_text = open(args.file, "r", encoding="utf-8").read()
        except OSError as exc:
            print(str(ScholarKitError("无法读取 DOI 文件", exc)), file=sys.stderr)
            return 1
        values.extend(line.strip() for line in file_text.splitlines() if line.strip())
    if not values:
        print("没有提供 DOI", file=sys.stderr)
        return 1
    failed = 0
    for value in values:
        try:
            ok, normalized = check_doi(value)
        except ScholarKitError as exc:
            print("INVALID\t{0}\t{1}".format(value, exc))
            failed += 1
            continue
        print("{0}\t{1}".format("OK" if ok else "INVALID", normalized))
        if not ok:
            failed += 1
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
