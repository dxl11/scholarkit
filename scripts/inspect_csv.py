# -*- coding: utf-8 -*-
"""检查本地 CSV 的规模、缺失值和完全重复行。

不连接数据库，也不推断统计显著性。文件大小和读取行数都有上限。
"""

import argparse
import csv
import sys
from pathlib import Path

from scholarkit_errors import ScholarKitError


def inspect_csv(path, max_rows=50000, max_bytes=20000000):
    """汇总 CSV 的列、行数、缺失和非空重复行。

    @param path CSV 路径
    @param max_rows 最多扫描的数据行数，不含表头
    @param max_bytes 允许的最大文件字节数
    @return 包含 columns、rows_scanned、truncated、missing、duplicate_extra_rows 的字典
    @raises ScholarKitError 路径无效、超过上限或无法解码时
    """
    file_path = Path(path)
    if not file_path.is_file():
        raise ScholarKitError("找不到 CSV 文件：{0}".format(file_path))
    try:
        size = file_path.stat().st_size
    except OSError as exc:
        raise ScholarKitError("无法读取文件信息", exc) from exc
    if size > max_bytes:
        raise ScholarKitError(
            "CSV 超过 {0} 字节，请先缩小文件后再检查".format(max_bytes)
        )
    last_error = None
    for encoding in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            return _scan(file_path, encoding, max_rows)
        except UnicodeError as exc:
            last_error = exc
    raise ScholarKitError("CSV 无法用 utf-8 或 gb18030 解码", last_error)


def _scan(file_path, encoding, max_rows):
    """按给定编码扫描 CSV。

    @param file_path 文件路径
    @param encoding 文本编码
    @param max_rows 数据行上限
    @return 扫描结果字典
    @raises UnicodeError 解码失败时，由 inspect_csv 捕获
    @raises ScholarKitError 没有表头或出现空列名时
    """
    missing = {}
    seen = {}
    duplicates = 0
    rows = 0
    truncated = False
    with file_path.open("r", encoding=encoding, newline="") as handle:
        reader = csv.reader(handle)
        try:
            header = next(reader)
        except StopIteration as exc:
            raise ScholarKitError("CSV 是空文件") from exc
        if not header or any(not name.strip() for name in header):
            raise ScholarKitError("CSV 表头为空，或存在空白列名")
        width = len(header)
        missing = {name: 0 for name in header}
        for record in reader:
            rows += 1
            if rows > max_rows:
                truncated = True
                rows = max_rows
                break
            padded = list(record) + [""] * (width - len(record))
            padded = padded[:width]
            for name, value in zip(header, padded):
                if str(value).strip() == "":
                    missing[name] += 1
            key = tuple(value.strip() for value in padded)
            if any(key):
                seen[key] = seen.get(key, 0) + 1
    for count in seen.values():
        if count > 1:
            duplicates += count - 1
    return {
        "encoding": encoding,
        "columns": header,
        "rows_scanned": rows,
        "truncated": truncated,
        "missing": missing,
        "duplicate_extra_rows": duplicates,
    }


def render_report(result):
    """把检查结果写成纯文本报告。

    @param result inspect_csv 的返回值
    @return 多行文本
    @raises ScholarKitError 结果缺少必要字段时
    """
    try:
        lines = [
            "encoding: {0}".format(result["encoding"]),
            "columns: {0}".format(len(result["columns"])),
            "rows_scanned: {0}".format(result["rows_scanned"]),
            "truncated: {0}".format(result["truncated"]),
            "duplicate_extra_rows: {0}".format(result["duplicate_extra_rows"]),
            "missing:",
        ]
    except KeyError as exc:
        raise ScholarKitError("检查结果不完整", exc) from exc
    for name in result["columns"]:
        lines.append("  {0}: {1}".format(name, result["missing"][name]))
    return "\n".join(lines)


def main(argv=None):
    """命令行入口。

    @param argv 参数列表；默认读取 sys.argv
    @return 进程退出码，0 表示成功
    @raises 不向外抛出；错误写入 stderr 并返回 1
    """
    parser = argparse.ArgumentParser(description="检查 CSV 的缺失值与完全重复行")
    parser.add_argument("csv_path")
    parser.add_argument("--max-rows", type=int, default=50000)
    parser.add_argument("--max-bytes", type=int, default=20000000)
    args = parser.parse_args(argv)
    try:
        result = inspect_csv(args.csv_path, args.max_rows, args.max_bytes)
        print(render_report(result))
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
