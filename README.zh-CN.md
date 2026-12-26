<p align="center">
  <img src="assets/hero-v7.svg" alt="生态学与保护生物学开放科研资源库 — 官方源开放数据" width="100%">
</p>

<p align="center">
  <a href="README.md">English</a> · <strong>简体中文</strong>
  &nbsp;|&nbsp;
  <a href="https://juanli.me/zh/resources/"><strong>中文在线总览: juanli.me/zh/resources/</strong></a> · <a href="https://juanli.me/resources/">English Web Hub</a>
  &nbsp;|&nbsp;
  <a href="LICENSE-DATA">数据: CC BY 4.0</a> · <a href="LICENSE-CODE">代码: MIT</a>
</p>

面向保护生物学家、野外生态学者、研究生与课题组 PI 的官方源开放科研资源库，涵盖结构化数据表、RFC 5545 实时截止日历与中英双语规范术语库。所有条目均直链官方原始公告并附 90 天时效标记——严守零商业专有指标（不含 JIF/JCR/中科院分区/Nature Index）、零默认汇率换算与零大模型代写摘要的公开边界。

---

## 六大核心模块速查与下载

| 模块 | 收录规模与数据口径 | 在线互动目录 | 数据文件与订阅日历 |
| :--- | :--- | :--- | :--- |
| **科研基金** | **60+** 项国内外基金（覆盖实时开放与常年/年度周期项目）；直链官方原文与 90 天时效标记 | [juanli.me/zh/resources/funding/](https://juanli.me/zh/resources/funding/) | [`grants.csv`](data/grants.csv) · [`grants.json`](data/grants.json) · [`deadlines-grants.ics`](calendars/deadlines-grants.ics) |
| **期刊专刊** | **70** 本国内外核心期刊 + 实时滚动在征专刊；`P→S→J` 政策矩阵、双盲审稿与 `$0` 路线 | [juanli.me/zh/resources/journals/](https://juanli.me/zh/resources/journals/) | [`journals.csv`](data/journals.csv) · [`journal-cfps.csv`](data/journal-cfps.csv) · [`journals.json`](data/journals.json) |
| **双语词库** | **185** 个核心概念词义（`zh_pref` + `forbidden_zh` 红线错译）+ **1,129** 条 FAO AGROVOC 参考词 | [juanli.me/zh/resources/glossary/](https://juanli.me/zh/resources/glossary/) | [`glossary.csv`](data/glossary/glossary.csv) · [`glossary-translate.tsv`](data/glossary/glossary-translate.tsv) · [`babeldoc.csv`](data/glossary/ecology-core.babeldoc.csv) · [`reference-lexicon.csv`](data/glossary/reference-lexicon.csv) |
| **报告规范** | **55** 项研究报告规范与生物多样性数据标准 + **6** 类国内外合规仓储分流 | [juanli.me/zh/resources/standards/](https://juanli.me/zh/resources/standards/) | [`standards.csv`](data/standards/standards.csv) · [`repositories.csv`](data/standards/repositories.csv) · [`standards.json`](data/standards/standards.json) |
| **学术会议** | **25+** 个国内外重要生态与保护学术会议；摘要截止日期与学生/青年差旅资助标注 | [juanli.me/zh/resources/conferences/](https://juanli.me/zh/resources/conferences/) | [`conferences.csv`](data/conferences.csv) · [`conferences.json`](data/conferences.json) · [`deadlines-all.ics`](calendars/deadlines-all.ics) |
| **学术讲坛** | **20** 个国内外常态化线上/混合生态学讲坛系列 + 近期报告预告 | [juanli.me/zh/resources/seminars/](https://juanli.me/zh/resources/seminars/) | [`seminars.json`](data/seminars.json) · [`seminars.ics`](calendars/seminars.ics) |

> 面向表格软件的 CSV 统一采用带 BOM 的 UTF-8（`utf-8-sig`），Excel / WPS 双击打开零乱码；面向程序与翻译工具的文件（`.tsv`、`.json`、`.yaml`、`ecology-core.babeldoc.csv`）保持无 BOM 纯 UTF-8。发现截止日期变动或遗漏条目，可直接在 [GitHub Issues](https://github.com/sahmoli/ecology-conservation-resources/issues/new/choose) 填表反馈，无需懂 Git。

---

## 架构图解与三端接入

<p align="center">
  <img src="assets/architecture-v7.svg" alt="自动提取官方源到标准化开放资产与三端零门槛即用架构图" width="100%">
</p>

### 1. 日历订阅与翻译词表导入（零代码）

- **1 分钟订阅 `.ics` 实时截止日历**（苹果日历：*文件 → 新建日历订阅*；Google 日历：*其他日历 → + → 通过网址*；Outlook：*添加日历 → 从 Web 订阅*）：
  - **全部近期滚动截止日**（基金申报 + 会议摘要 + 专刊截稿合一）：
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-all.ics`
  - **仅看科研基金截止日**：
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-grants.ics`
- **一键导入中英术语表：** 将 [`data/glossary/glossary-translate.tsv`](data/glossary/glossary-translate.tsv)（三列 `en / zh_pref / forbidden_zh`）直接导入 **DeepL**、**沉浸式翻译（Immersive Translate）** 或 **Zotero PDF Translate**，或将 [`data/glossary/ecology-core.babeldoc.csv`](data/glossary/ecology-core.babeldoc.csv) 导入 **BabelDOC**，让 `keystone species → 关键种`、`realized niche → 现实生态位`、`umbrella species → 伞护种` 在看文献与写论文时始终准确。

### 2. R 与 Python 三行直读

```r
base <- "https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/data"
grants    <- read.csv(paste0(base, "/grants.csv"), encoding = "UTF-8")
journals  <- read.csv(paste0(base, "/journals.csv"), encoding = "UTF-8")
standards <- read.csv(paste0(base, "/standards/standards.csv"), encoding = "UTF-8")
glossary  <- read.csv(paste0(base, "/glossary/glossary.csv"), encoding = "UTF-8")
```

```python
import pandas as pd

BASE = "https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/data"
grants    = pd.read_csv(f"{BASE}/grants.csv")
journals  = pd.read_csv(f"{BASE}/journals.csv")
standards = pd.read_csv(f"{BASE}/standards/standards.csv")
glossary  = pd.read_csv(f"{BASE}/glossary/glossary.csv")
```

### 3. AI 科研智能体接入与自动化术语校对

为 Claude Code、Cursor、Codex 或 Antigravity 安装只读开放数据技能：

```bash
npx skills add sahmoli/ecology-conservation-resources
```

本仓库**仅分发客观开放科研数据**（[`juanli.me/zh/resources/`](https://juanli.me/zh/resources/) 各模块同时支持 `Accept: text/markdown` 原生 Markdown 响应）；文献精读、科研绘图与方法学工作流独立维护于 [`sahmoli/lj-skills`](https://github.com/sahmoli/lj-skills)。

<details>
<summary><strong>专业译者、编辑部与术语工程产物（TBX / SKOS / SSSOM / Vale / textlint / CLI）</strong></summary>

- **计算机辅助翻译（CAT）：** ISO 30042 TBX 术语库（[`data/glossary/dist/ecology-core.tbx`](data/glossary/dist/ecology-core.tbx)），兼容 Trados、MemoQ 与 OmegaT。
- **语义网与关联开放数据：** W3C SKOS JSON-LD（[`ecology-core.skos.jsonld`](data/glossary/dist/ecology-core.skos.jsonld)）与 SSSOM 跨词表映射（[`crosswalks.sssom.tsv`](data/glossary/mappings/crosswalks.sssom.tsv)），完整保留 FAO AGROVOC `aims.fao.org` 概念 URI。
- **自动校对规则与 CLI：** 内置 **Vale**（[`dist/vale/`](data/glossary/dist/vale/)）与 **textlint / prh**（[`dist/textlint/prh.yml`](data/glossary/dist/textlint/prh.yml)）规则包，并支持确定性脚本按需注入正词与稿后红线扫描（`python data/glossary/scripts/lint_terms.py --prompt-pack --source draft.md` 及 `--check draft.md`）。
- **数据契约校验：** 提供 [`data/standards/standards.schema.json`](data/standards/standards.schema.json) 与 [`data/glossary/schemas/termbase.schema.json`](data/glossary/schemas/termbase.schema.json) 严格校验字段与时效。

</details>

---

## 整理说明、引用方式与开源协议

> **整理方法与使用说明：** 本目录通过自动化脚本与 AI 辅助，从各资助机构、出版商/学会官网及公开学术数据库（OpenAlex、DOAJ、FAO AGROVOC 等）提取并结构化整理，未经人工逐条审核。自动解析可能存在偏差，且官方政策与截止日期随时可能调整，正式申报、投稿或采用前请务必点击条目直链核对官方最新原文；如发现错漏，欢迎通过 [GitHub Issues](https://github.com/sahmoli/ecology-conservation-resources/issues/new/choose) 指正。

如本开放数据集、截止日历或双语术语库对您的教学、翻译或研究有所帮助，欢迎通过 [`CITATION.cff`](CITATION.cff) 或下方 BibTeX 引用：

```bibtex
@dataset{li2026ecology_open_resources,
  author       = {Li, Juan},
  title        = {Ecology \& Conservation Open Resources},
  year         = {2026},
  version      = {2027.1.0},
  publisher    = {GitHub},
  url          = {https://juanli.me/resources/},
  howpublished = {https://github.com/sahmoli/ecology-conservation-resources},
  note         = {ORCID: 0000-0003-1147-2188}
}
```

- **双协议开源与来源署名：** 精选数据集与日历（`data/`、`calendars/`）采用 **[CC BY 4.0](LICENSE-DATA)** 协议开放共享；脚本、校验规范与技能代码采用 **[MIT](LICENSE-CODE)** 协议。1,129 条参考术语层（`reference-lexicon.csv` / `.jsonl`）整理自 **FAO AGROVOC**（CC BY 4.0，已规范为简体中文并保留 `aims.fao.org` 原始 URI，详见 [`NOTICE`](NOTICE)）。
- **维护团队：** 由西交利物浦大学李娟课题组（[juanli.me](https://juanli.me)）整理维护。
