# APA、IEEE 和 Vancouver 不能混用

三种格式服务不同学科。一份稿件只选用户指定的一种。用户没指定时，先询问，不自行混排。

| 格式 | 文内 | 常见领域 | 官方入口 |
| --- | --- | --- | --- |
| APA | 作者—日期 | 心理学、教育学和许多社会科学 | [APA Style](https://apastyle.apa.org/) |
| IEEE | 按出现顺序编号 | 工程和计算机 | [IEEE Author Center](https://ieeeauthorcenter.ieee.org/) |
| Vancouver | 按出现顺序编号 | 生物医学 | [ICMJE Recommendations](https://www.icmje.org/recommendations/) |

## 核对字段，而不是背下一种格式冒充另一种

- APA 参考文献强调作者、年份、题名、来源和 DOI。
- IEEE 参考文献按类型使用编号、文章题名、刊名缩写、卷期和页码。具体缩写以 IEEE 当期体例为准。
- Vancouver 使用 NLM/ICMJE 的编号和期刊缩写规则。不要把 APA 的句号习惯直接套进去。

本仓库的 `scripts/check_doi.py` 和 `scripts/check_bibtex.py` 只查语法和字段是否缺失。它们不能证明文献存在，也不能代替格式手册。

无法在线核对时，状态写成“语法可接受，存在性未核验”或“字段缺失”。不要写成“已核实”。
