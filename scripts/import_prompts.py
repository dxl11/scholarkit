# -*- coding: utf-8 -*-
"""把外部 JSON 指令库原样写入 prompts/library，并生成总目录。

不缩短 prompt_content。源文件不在仓库内时拒绝运行，避免生成空目录冒充已导入。
"""

import json
import sys
from pathlib import Path

from scholarkit_errors import ScholarKitError

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIR = Path(r"D:\startUpBusiness\ai_paper\data\import")
WRITING_NAME = "ailwb_论文科研写作Prompt_64条_网站导入.json"
AIGC_NAME = "ailwb_AIGC学术文本质量优化Prompt_41条_网站导入.json"


def load_json(path):
    """读取 JSON 对象。

    @param path 文件路径
    @return 解析后的对象
    @raises ScholarKitError 文件缺失、超时意义上的读取失败或 JSON 损坏时
    """
    if not path.is_file():
        raise ScholarKitError("找不到导入文件：{0}".format(path))
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ScholarKitError("无法读取导入文件", exc) from exc
    except json.JSONDecodeError as exc:
        raise ScholarKitError("导入文件不是有效 JSON", exc) from exc


def writing_skills(prompt_id):
    """给出写作指令对应的 Skill 名称。

    @param prompt_id 如 P001
    @return Skill 名称元组
    @raises ScholarKitError 编号无法识别时
    """
    number = int(prompt_id[1:])
    mapping = {
        1: ("research-topic",),
        2: ("research-topic",),
        3: ("research-question",),
        4: ("research-gap",),
        5: ("research-question",),
        6: ("research-question", "thesis-writing"),
        7: ("research-design",),
        8: ("research-design",),
        9: ("research-topic",),
        10: ("research-topic",),
        15: ("literature-review", "thesis-writing"),
        17: ("research-design", "thesis-writing"),
        23: ("academic-writing", "academic-translation"),
        26: ("academic-writing", "research-design"),
        27: ("literature-review", "academic-writing"),
        28: ("research-design", "academic-writing"),
        29: ("qualitative-analysis", "academic-writing"),
        30: ("research-design", "academic-writing"),
        31: ("academic-writing", "statistical-analysis"),
        32: ("academic-writing",),
        36: ("research-visualization", "academic-writing"),
        37: ("literature-search", "systematic-review"),
        38: ("systematic-review",),
        39: ("literature-reading", "systematic-review"),
        40: ("experimental-design",),
        41: ("experimental-design", "statistical-analysis"),
        42: ("statistical-analysis",),
        43: ("statistical-analysis",),
        44: ("statistical-analysis", "academic-writing"),
        45: ("qualitative-analysis",),
        46: ("qualitative-analysis",),
        47: ("citation-verification",),
        48: ("manuscript-review",),
        61: ("latex-formatting", "manuscript-review"),
        62: ("citation-verification", "manuscript-review"),
        64: ("response-to-reviewers",),
    }
    if number in mapping:
        return mapping[number]
    if 11 <= number <= 20 or number == 35:
        return ("thesis-writing",)
    if 21 <= number <= 34:
        return ("academic-writing",)
    if 49 <= number <= 56:
        return ("academic-text-quality", "academic-editing")
    if 57 <= number <= 63:
        return ("manuscript-review",)
    raise ScholarKitError("无法为 {0} 分配 Skill".format(prompt_id))


def aigc_skills(category):
    """按 AIGC 指令分类分配 Skill。

    @param category 分类名称
    @return Skill 名称元组
    @raises 不抛出
    """
    skills = ["academic-text-quality"]
    if "中文" in category or "英文" in category:
        skills.append("academic-editing")
    if "英文" in category or "翻译" in category:
        skills.append("academic-translation")
    if "文献" in category:
        skills.append("literature-review")
    if "事实" in category or "引用" in category:
        skills.append("citation-verification")
    if "章节" in category:
        skills.append("academic-writing")
    return tuple(dict.fromkeys(skills))


def render_prompt(record, source_name, version, extra_lines):
    """渲染一条未删节的指令 Markdown。

    @param record JSON 中的单条记录
    @param source_name 来源文件名
    @param version 来源版本
    @param extra_lines 额外保留的字段文本
    @return Markdown 文本
    @raises ScholarKitError 缺少正文时
    """
    content = record.get("prompt_content")
    if not isinstance(content, str) or not content.strip():
        raise ScholarKitError("{0} 没有 prompt_content".format(record.get("id")))
    header = [
        "---",
        "id: {0}".format(record["id"]),
        "title: {0}".format(json.dumps(record["title"], ensure_ascii=False)),
        "category: {0}".format(json.dumps(record["category"], ensure_ascii=False)),
        "source: {0}".format(source_name),
        "source_version: {0}".format(version),
        "---",
        "",
        "# {0}".format(record["title"]),
        "",
        "以下字段从导入文件原样保留，未删节。",
        "",
    ]
    header.extend(extra_lines)
    header.extend(["", "## Prompt", "", content, ""])
    return "\n".join(header)


def write_writing(payload, source_path):
    """写入 64 条写作指令。

    @param payload JSON 对象
    @param source_path 来源路径
    @return (文件数, 目录行)
    @raises ScholarKitError 数量或字段不符时
    """
    prompts = payload.get("prompts")
    if not isinstance(prompts, list) or len(prompts) != 64:
        raise ScholarKitError("写作指令不是 64 条")
    destination = ROOT / "prompts" / "library" / "writing"
    destination.mkdir(parents=True, exist_ok=True)
    rows = []
    for record in prompts:
        skills = writing_skills(record["id"])
        body = render_prompt(
            record,
            source_path.name,
            payload.get("version", ""),
            [
                "## 适用场景",
                "",
                record.get("use_case", ""),
                "",
                "## 标签",
                "",
                "、".join(record.get("tags") or []),
                "",
                "## 输入",
                "",
                record.get("input_fields", ""),
                "",
                "## 工作步骤",
                "",
                record.get("workflow", ""),
                "",
                "## 输出要求",
                "",
                record.get("output_spec", ""),
                "",
                "## 质量约束",
                "",
                record.get("quality_constraints", ""),
                "",
                "## 备注",
                "",
                record.get("notes", ""),
            ],
        )
        target = destination / "{0}.md".format(record["id"])
        target.write_text(body, encoding="utf-8")
        rows.append((record["id"], record["title"], record["category"], skills, target.relative_to(ROOT).as_posix()))
    return len(rows), rows


def write_aigc(payload, source_path):
    """写入 41 条学术文本质量指令。

    @param payload JSON 对象
    @param source_path 来源路径
    @return (文件数, 目录行)
    @raises ScholarKitError 数量不符时
    """
    prompts = payload.get("prompts")
    if not isinstance(prompts, list) or len(prompts) != 41:
        raise ScholarKitError("AIGC 质量指令不是 41 条")
    destination = ROOT / "prompts" / "library" / "aigc-quality"
    destination.mkdir(parents=True, exist_ok=True)
    rows = []
    for record in prompts:
        skills = aigc_skills(record.get("category", ""))
        inputs = record.get("required_inputs")
        if isinstance(inputs, list):
            input_text = "\n".join("- {0}".format(item) for item in inputs)
        else:
            input_text = str(inputs or "")
        body = render_prompt(
            record,
            source_path.name,
            payload.get("version", ""),
            [
                "## 说明",
                "",
                record.get("description", ""),
                "",
                "## 适用场景",
                "",
                record.get("use_case", ""),
                "",
                "## 标签",
                "",
                "、".join(record.get("tags") or []),
                "",
                "## 输入",
                "",
                input_text,
                "",
                "## 输出要求",
                "",
                record.get("output_requirements", ""),
                "",
                "## 质量约束",
                "",
                record.get("quality_constraints", ""),
            ],
        )
        target = destination / "{0}.md".format(record["id"])
        target.write_text(body, encoding="utf-8")
        rows.append((record["id"], record["title"], record["category"], skills, target.relative_to(ROOT).as_posix()))
    return len(rows), rows


def original_rows():
    """扫描仓库中原有的阶段指令。

    @return 目录行列表
    @raises 不抛出
    """
    rows = []
    base = ROOT / "prompts"
    for path in sorted(base.rglob("*.md")):
        relative = path.relative_to(ROOT).as_posix()
        if relative.startswith("prompts/library/"):
            continue
        if path.name == "CATALOG.md":
            continue
        rows.append(relative)
    return rows


def write_catalog(writing_rows, aigc_rows, originals, writing_policy, aigc_purpose):
    """生成指令总目录。

    @param writing_rows 写作指令行
    @param aigc_rows 质量指令行
    @param originals 原有文件路径
    @param writing_policy 写作库的完整性声明
    @param aigc_purpose 质量库用途声明
    @return 目录文件路径
    @raises ScholarKitError 无法写入时
    """
    lines = [
        "# Prompt catalog",
        "",
        "本目录只记录仓库里真实存在的指令文件。",
        "",
        "## 来源与边界",
        "",
        "- 原有阶段指令继续放在 `prompts/01-topic-selection` 至 `prompts/09-final-review`，未删除、未搬迁。",
        "- 64 条写作指令来自 `{0}`。完整性声明：{1}".format(WRITING_NAME, writing_policy),
        "- 41 条文本质量指令来自 `{0}`。用途：{1}".format(AIGC_NAME, aigc_purpose),
        "- 质量类指令用于具体性、论证、作者表达和可核验性，不用于规避检测，也不承诺检测分数。",
        "- 主题相近的新旧指令都保留；没有用新文件覆盖旧手册。",
        "",
        "## 原有指令",
        "",
        "| 文件 |",
        "| --- |",
    ]
    for relative in originals:
        lines.append("| `{0}` |".format(relative))
    lines.extend(["", "## 写作指令（64）", "", "| ID | 标题 | 分类 | Skill | 文件 |", "| --- | --- | --- | --- | --- |"])
    for prompt_id, title, category, skills, relative in writing_rows:
        lines.append(
            "| {0} | {1} | {2} | {3} | `{4}` |".format(
                prompt_id, title, category, ", ".join(skills), relative
            )
        )
    lines.extend(["", "## 学术文本质量指令（41）", "", "| ID | 标题 | 分类 | Skill | 文件 |", "| --- | --- | --- | --- | --- |"])
    for prompt_id, title, category, skills, relative in aigc_rows:
        lines.append(
            "| {0} | {1} | {2} | {3} | `{4}` |".format(
                prompt_id, title, category, ", ".join(skills), relative
            )
        )
    target = ROOT / "prompts" / "CATALOG.md"
    try:
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    except OSError as exc:
        raise ScholarKitError("无法写入指令目录", exc) from exc
    return target


def import_prompts(source_dir):
    """执行导入。

    @param source_dir 含两份 JSON 的目录
    @return 写入的新指令数量
    @raises ScholarKitError 来源或内容不完整时
    """
    writing_path = source_dir / WRITING_NAME
    aigc_path = source_dir / AIGC_NAME
    writing = load_json(writing_path)
    aigc = load_json(aigc_path)
    writing_count, writing_rows = write_writing(writing, writing_path)
    aigc_count, aigc_rows = write_aigc(aigc, aigc_path)
    originals = original_rows()
    if len(originals) < 20:
        raise ScholarKitError("原有指令文件少于 20 个，已停止，避免在缺失内容时生成目录")
    write_catalog(
        writing_rows,
        aigc_rows,
        originals,
        writing.get("integrity_policy", ""),
        aigc.get("purpose", ""),
    )
    return writing_count + aigc_count


def main(argv=None):
    """命令行入口。

    @param argv 可选的来源目录
    @return 0 表示成功
    @raises 不向外抛出
    """
    source = Path(argv[0]) if argv else DEFAULT_DIR
    try:
        count = import_prompts(source)
    except ScholarKitError as exc:
        print(str(exc), file=sys.stderr)
        return 1
    print("OK imported={0}".format(count))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
