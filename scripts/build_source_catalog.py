# -*- coding: utf-8 -*-
"""把科研 Skill 候选表写成带来源和许可边界的 Markdown。

候选表不在仓库内。脚本只在文件真实存在时生成目录，不补造记录。
"""

import sys
from pathlib import Path

from openpyxl import load_workbook

from scholarkit_errors import ScholarKitError

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_XLSX = Path(r"D:\startUpBusiness\ai_paper\data\import\ailwb_GitHub_科研Skills候选库.xlsx")

# 2026-12-17 通过 GitHub API 或 LICENSE 文件核对的结果。未列出的仓库保持候选表原值。
VERIFIED = {
    "K-Dense-AI/scientific-agent-skills": "MIT（GitHub API SPDX）。仓库含大量学科软件 Skill；本次未复制。",
    "Imbad0202/academic-research-skills": "CC BY-NC 4.0（已读 LICENSE 首段；API SPDX 为 NOASSERTION）。禁止纳入再分发。",
    "Yuan1z0825/nature-skills": "Apache-2.0（已读 LICENSE）。子目录未逐一复核附加声明。",
    "SiluPanda/academic-researcher": "MIT（GitHub API SPDX）。",
    "muhammad1438/academic-writer-skills": "MIT（GitHub API SPDX）。",
    "kioiskio/academic-paper-skill": "MIT（GitHub API SPDX）。",
    "xiaou61/thesis-skills": "未发现 LICENSE 文件（API license 为空）。待确认，仅外链。",
    "ustc-ai4science/academic-search": "MIT（GitHub API SPDX）。不在候选表 69 条内，是本次任务追加核对的仓库。",
    "KalarisLabs/research-agent-skills": "MIT（已读 LICENSE 许可段；API SPDX 为 NOASSERTION）。",
    "felixschrimpff/academic-writing-skill": "仓库 MIT（GitHub API SPDX）。其中论文语料的版权独立，未复制语料。",
    "neverbiasu/awesome-research-skills": "CC0-1.0（GitHub API SPDX）。只适用于索引仓库，不适用于被索引项目。",
}


def cell(value):
    """把单元格转换成单行文本。

    @param value 单元格原值
    @return 字符串
    @raises 不抛出
    """
    if value is None:
        return ""
    return str(value).replace("\n", " ").replace("|", "/").strip()


def load_rows(path):
    """读取候选清单和工作表名称。

    @param path xlsx 路径
    @return (候选行, 索引行)
    @raises ScholarKitError 文件或工作表缺失时
    """
    if not path.is_file():
        raise ScholarKitError("找不到候选库：{0}".format(path))
    try:
        workbook = load_workbook(path, data_only=True, read_only=True)
    except Exception as exc:
        raise ScholarKitError("无法打开候选库", exc) from exc
    if "Skill候选清单" not in workbook.sheetnames or "资源索引" not in workbook.sheetnames:
        raise ScholarKitError("候选库缺少必要工作表")
    skills = list(workbook["Skill候选清单"].iter_rows(values_only=True))
    indexes = list(workbook["资源索引"].iter_rows(values_only=True))
    workbook.close()
    if len(skills) < 2 or len(indexes) < 2:
        raise ScholarKitError("候选库工作表没有数据")
    return skills, indexes


def integration_for(repo_license, verified):
    """根据许可决定集成方式。

    @param repo_license 候选表中的仓库许可
    @param verified 本次核对说明，可为空
    @return 集成方式说明
    @raises 不抛出
    """
    combined = "{0} {1}".format(repo_license, verified)
    if "CC BY-NC" in combined or "NonCommercial" in combined:
        return "仅外链。非商业许可，不复制、不改写进可再分发目录。"
    if "未发现 LICENSE" in combined:
        return "仅外链。未发现 LICENSE，待确认，不复制。"
    if verified.startswith("沿用候选表"):
        shown = repo_license or "空"
        return "仅外链。候选表记载为「{0}」，本次未复核 LICENSE，待确认。".format(shown)
    return "不复制上游正文或脚本。本次核对过仓库许可；ScholarKit 的流程文本独立编写。"


def build_catalog(path):
    """生成来源目录。

    @param path xlsx 路径
    @return 输出文件路径
    @raises ScholarKitError 数据无法读取或写入时
    """
    skills, indexes = load_rows(path)
    output = ROOT / "references" / "skill-sources" / "catalog.md"
    output.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# 科研 Skill 候选来源",
        "",
        "数据来自 `{0}` 的全部有效工作表。下表不表示这些项目已经并入 ScholarKit。".format(path.name),
        "",
        "统一边界：本次没有把任何第三方 Skill 目录、提示词、脚本或论文语料复制进本仓库。根目录没有 LICENSE 文件，不能把外部许可改写成 ScholarKit 的新许可。",
        "",
        "## 本次直接核对的仓库",
        "",
        "核对日期：2026-12-17。方法是 GitHub API 的 license 字段，以及对 NOASSERTION 或任务指定仓库读取 LICENSE 文件开头。另外查看了仓库根目录条目；对 5 个单文件 Skill 只提取了标题行，没有保存正文。",
        "",
        "| 仓库 | 核对结果 |",
        "| --- | --- |",
    ]
    for repo, note in VERIFIED.items():
        lines.append("| `{0}` | {1} |".format(repo, note))
    lines.extend(
        [
            "",
            "## 候选清单（69）",
            "",
            "| ID | 类型 | 阶段 | 名称 | 仓库 | 候选表许可 | 本次核对 | 集成方式 |",
            "| --- | --- | --- | --- | --- | --- | --- | --- |",
        ]
    )
    data_count = 0
    for row in skills[1:]:
        if not row or not row[0]:
            continue
        data_count += 1
        repo = cell(row[4])
        verified = VERIFIED.get(repo, "沿用候选表，本次未打开该仓库 LICENSE")
        license_text = cell(row[10])
        lines.append(
            "| {0} | {1} | {2} | {3} | `{4}` | {5} | {6} | {7} |".format(
                cell(row[0]),
                cell(row[1]),
                cell(row[2]),
                cell(row[3]),
                repo,
                license_text,
                verified,
                integration_for(license_text, verified),
            )
        )
    if data_count != 69:
        raise ScholarKitError("候选清单不是 69 条，实际 {0}".format(data_count))
    lines.extend(["", "## 资源索引", "", "| ID | 名称 | 链接 | 许可说明 | 使用建议 |", "| --- | --- | --- | --- | --- |"])
    index_count = 0
    for row in indexes[1:]:
        if not row or not row[0]:
            continue
        index_count += 1
        lines.append(
            "| {0} | {1} | {2} | {3} | {4} |".format(
                cell(row[0]), cell(row[1]), cell(row[4]), cell(row[5]), cell(row[6])
            )
        )
    if index_count != 10:
        raise ScholarKitError("资源索引不是 10 条，实际 {0}".format(index_count))
    lines.extend(
        [
            "",
            "## 未实现的上游能力",
            "",
            "K-Dense 仓库根目录下有 177 个 Skill 目录，其中多数是生物信息、化学、实验室或特定 Python 库的封装。nature-skills 含有下载、转 PPT、专利和岩石力学等专用目录。这些都不在 ScholarKit 当前 Skill 中，也不能把目录名写成已经具备的功能。",
            "",
        ]
    )
    try:
        output.write_text("\n".join(lines), encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法写入来源目录", exc) from exc
    return output


def main(argv=None):
    """命令行入口。

    @param argv 可选的 xlsx 路径
    @return 0 表示成功
    @raises 不向外抛出
    """
    source = Path(argv[0]) if argv else DEFAULT_XLSX
    try:
        output = build_catalog(source)
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("OK {0}".format(output.relative_to(ROOT)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
