# -*- coding: utf-8 -*-
"""运行本地脚本的自检。

使用临时文件和子进程超时，不访问网络或数据库。
"""

import subprocess
import sys
import tempfile
from pathlib import Path

from scholarkit_errors import ScholarKitError

ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable


def run_command(args, timeout):
    """在仓库根目录运行一条命令。

    @param args 含解释器在内的参数
    @param timeout 超时秒数
    @return 完成的进程
    @raises ScholarKitError 无法启动或超时时
    """
    try:
        return subprocess.run(
            args,
            cwd=str(ROOT),
            timeout=timeout,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
    except subprocess.TimeoutExpired as exc:
        raise ScholarKitError("命令超过 {0} 秒".format(timeout), exc) from exc
    except OSError as exc:
        raise ScholarKitError("无法启动命令", exc) from exc


def write_fixtures(directory):
    """写入用于自检的临时文件。

    @param directory 临时目录
    @return 路径字典
    @raises ScholarKitError 无法写入时
    """
    try:
        csv_path = directory / "sample.csv"
        csv_path.write_text("a,b\n1,2\n1,2\n3,\n", encoding="utf-8")
        doi_path = directory / "dois.txt"
        doi_path.write_text("10.1000/xyz123\nnot-a-doi\n", encoding="utf-8")
        bib_path = directory / "sample.bib"
        bib_path.write_text(
            "@article{smith2020,\n  author = {Sam Smith},\n  title = {A title},\n"
            "  journal = {Journal},\n  year = {2020}\n}\n",
            encoding="utf-8",
        )
        md_path = directory / "sample.md"
        md_path.write_text("# 标题\n\n有内容。\n\n## 下一节\n\n也有内容。\n", encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法写入临时文件", exc) from exc
    return {"csv": csv_path, "doi": doi_path, "bib": bib_path, "md": md_path}


def expect(completed, ok, label):
    """按预期退出码判断自检步骤。

    @param completed 子进程结果
    @param ok 期望成功还是失败
    @param label 步骤名称
    @return None
    @raises ScholarKitError 退出码不符时
    """
    success = completed.returncode == 0
    if success != ok:
        raise ScholarKitError(
            "{0} 退出码 {1}，输出：{2} {3}".format(
                label, completed.returncode, completed.stdout, completed.stderr
            )
        )


def main():
    """执行脚本自检、安装同步和 Skill 校验。

    @return 0 表示通过
    @raises 不向外抛出
    """
    try:
        with tempfile.TemporaryDirectory() as temp_name:
            fixtures = write_fixtures(Path(temp_name))
            expect(
                run_command([PYTHON, "scripts/inspect_csv.py", str(fixtures["csv"])], 20),
                True,
                "csv",
            )
            expect(
                run_command([PYTHON, "scripts/check_doi.py", "--file", str(fixtures["doi"])], 20),
                False,
                "doi",
            )
            expect(
                run_command([PYTHON, "scripts/check_bibtex.py", str(fixtures["bib"])], 20),
                True,
                "bib",
            )
            expect(
                run_command(
                    [PYTHON, "scripts/check_markdown_structure.py", str(fixtures["md"])], 20
                ),
                True,
                "markdown",
            )
        expect(run_command([PYTHON, "scripts/sync_agent_skills.py"], 30), True, "sync")
        expect(run_command([PYTHON, "scripts/validate_skills.py"], 30), True, "validate")
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("OK self-check")
    return 0


if __name__ == "__main__":
    sys.exit(main())
