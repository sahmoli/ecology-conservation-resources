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

本目录提供带来源链接的开放数据、RFC 5545 截止日历和中英术语。来源包括机构官网和公开登记数据。各条目的核验日期、适用范围和费用依据见相应记录。

[当前快照和文件校验值](data/release.json) · [历史发行 v2027.1.0（55 刊）](https://github.com/sahmoli/ecology-conservation-resources/releases/tag/v2027.1.0)

---

## 六大核心模块速查与下载

### 科研基金

**66** 项国内外基金（覆盖实时开放与常年/年度周期项目）；官方原文与核验日期。网页时间轴标注往届与预计关注日期。日历提醒仅使用已核实的正式截止。

[在线目录](https://juanli.me/zh/resources/funding/) · [`grants.csv`](data/grants.csv) · [`grants.json`](data/grants.json) · [`deadlines-grants.ics`](calendars/deadlines-grants.ics)

### 期刊专刊

**70** 本国内外核心期刊 + 实时在征专刊列表；`P→S→J` 政策矩阵、双盲审稿与 `$0` 路线

[在线目录](https://juanli.me/zh/resources/journals/) · [`journals.csv`](data/journals.csv) · [`journal-cfps.csv`](data/journal-cfps.csv) · [`journals.json`](data/journals.json) · [政策 CSV](data/journals-policy.csv) · [政策 JSON](data/journals-policy.json)

### 双语词库

**152** 条双语词条（**142** 条精选生态学术语 + **10** 条合并纳入的联合国昆蒙框架官方双语术语；**37** 组文献辨析、**61** 条易混/机翻提示）· **134** 对多义词过滤 `pdf2zh` CSV · **125** 条 FAO AGROVOC 参考标签 · TBX 与 SKOS JSON-LD 导出（`ecoterm v1.0` G2）

[在线目录](https://juanli.me/zh/resources/glossary/) · [`pdf2zh-core.csv`](data/glossary/pdf2zh-core.csv) · [`glossary.json`](data/glossary/glossary.json) · [`termbase.json`](data/glossary/termbase.json) · [`glossary.csv`](data/glossary/glossary.csv) · [`glossary-translate.tsv`](data/glossary/glossary-translate.tsv) · [`ecology-core.tbx`](data/glossary/ecology-core.tbx) · [`ecology-core.skos.jsonld`](data/glossary/ecology-core.skos.jsonld)

### 报告规范

**55** 项研究报告规范与生物多样性数据标准 + **6** 类国内外合规仓储分流

[在线目录](https://juanli.me/zh/resources/standards/) · [`standards.csv`](data/standards/standards.csv) · [`repositories.csv`](data/standards/repositories.csv) · [`standards.json`](data/standards/standards.json)

### 学术会议

**33** 个国内外重要生态与保护学术会议；摘要截稿、差旅资助与参会支持。资助按官方届次及轮次标注。空白表示未核得可用的官方详情。

[在线目录](https://juanli.me/zh/resources/conferences/) · [`conferences.csv`](data/conferences.csv) · [`conferences.json`](data/conferences.json) · [`deadlines-all.ics`](calendars/deadlines-all.ics)

### 全球生物多样性治理坐标（2027）

**6** 项双语全球生态与保护治理节点（观察员/代表团为主，独立导出，不混入学术会议摘要截止日历）。

[`governance-milestones.json`](data/governance-milestones.json) · [`governance-milestones.ics`](calendars/governance-milestones.ics)

### 学术讲坛

**20** 个国内外常态化线上/混合生态学讲坛系列 + 快照内的近期报告

[在线目录](https://juanli.me/zh/resources/seminars/) · [`seminars.json`](data/seminars.json) · [`seminars.ics`](calendars/seminars.ics)

> CSV 使用 UTF-8。基金、期刊、专刊、会议及 `glossary.csv` 含 BOM；政策、规范、仓储与 `pdf2zh-core.csv` 请按 UTF-8 导入。发现截止日期变动、错误或遗漏，可登录 GitHub 后在 [Issues](https://github.com/sahmoli/ecology-conservation-resources/issues/new/choose) 填表反馈。

---

## 架构图解与三端接入

<p align="center">
  <img src="assets/architecture-v7.svg" alt="自动提取官方源到标准化开放资产与三端零门槛即用架构图" width="100%">
</p>

### 1. 日历订阅与翻译词表导入（零代码）

- **订阅 `.ics` 截止日历**（苹果日历：*文件 → 新建日历订阅*；Google 日历：*其他日历 → + → 通过网址*；Outlook：*添加日历 → 从 Web 订阅*）：
  - **全部近期滚动截止日**（基金申报 + 会议摘要 + 专刊截稿合一）：
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-all.ics`
  - **仅看科研基金截止日**：
    `https://raw.githubusercontent.com/sahmoli/ecology-conservation-resources/main/calendars/deadlines-grants.ics`
- **下载中英术语表。** 经多义词过滤的 [`pdf2zh-core.csv`](data/glossary/pdf2zh-core.csv) 提供 134 对 `source,target,tgt_lng`（排除 8 个易歧义英文单词词头，自动替换仍须结合语境复核）。[`glossary-translate.tsv`](data/glossary/glossary-translate.tsv)（`en / zh_pref / forbidden_zh`）、[`glossary.csv`](data/glossary/glossary.csv)、[`ecology-core.tbx`](data/glossary/ecology-core.tbx) 与 [`ecology-core.skos.jsonld`](data/glossary/ecology-core.skos.jsonld) 收录全部 152 条 G2 双语词条（142 条生态学术语 + 10 条联合国昆蒙框架官方双语术语）。

### 2. R 与 Python

下载或克隆数据，在仓库根目录运行以下示例。

```sh
Rscript examples/quickstart.R
python examples/quickstart.py
```

[查看 R 示例](examples/quickstart.R) · [查看 Python 示例](examples/quickstart.py)

### 3. AI 科研智能体接入与自动化术语校对

支持 Skills CLI 的客户端可安装只读数据技能。

```bash
npx skills add sahmoli/ecology-conservation-resources
```

本仓库**仅分发客观开放科研数据**（[`juanli.me/zh/resources/`](https://juanli.me/zh/resources/) 各模块同时支持 `Accept: text/markdown` 原生 Markdown 响应）；文献精读、科研绘图与方法学工作流独立维护于 [`sahmoli/lj-skills`](https://github.com/sahmoli/lj-skills)。

<details>
<summary><strong>双语术语库（`ecoterm v1.0`）：可浏览词表、直连统计与命令行技能</strong></summary>

- **可浏览词表与核心义项直连：** [`data/glossary/termbase.json`](data/glossary/termbase.json) 收录 152 条双语词条（142 条生态学核心义项 + 10 条合并纳入的联合国昆蒙框架官方双语术语；37 组文献辨析、61 条易混/机翻提示、已清理 Wikidata 冗余链接）、533 条 Darwin Core 术语版本、1,607 条 IPBES 英文首选标签、15 对昆蒙框架双语术语及 125 条 AGROVOC 参考标签；52 个经 Crossref 核验的 DOI 在 70 个义项形成 105 条文献链接。
- **期刊用法统计：** 基于《生物多样性》874 篇双语论文标题与关键词（按 DOI 去重），仅在命中篇数 >= 3 且采用篇数 >= 2 的义项展示聚合计数与 DOI 指针。
- **命令行与智能体技能：** 语境分流 `scan`、`pack`、`check`、`verify` 见 [`skills/ecology-term-guard/SKILL.md`](skills/ecology-term-guard/SKILL.md) 及 [`data/glossary/`](https://github.com/sahmoli/ecology-conservation-resources/tree/main/data/glossary)（`ecoterm v1.0`）（通过 40/40 冻结工程基准；语义等价须经独立科学审读）。
- **数据契约校验：** 报告规范校验见 [`data/standards/standards.schema.json`](data/standards/standards.schema.json)。

</details>

---

## 整理说明、引用方式与开源协议

> 本目录由 AI 辅助整理与自动化脚本从官方来源提取，未逐行人工终审，不构成人工背书；期刊政策按字段比对官方原文，有证据时区分常规研究费用、可选开放获取、版面或彩印费，AI 图像规则以所列出处与适用范围为准。使用任何条目前，请务必前往所附官方链接核实最新原文。

引用方式见 [`CITATION.cff`](CITATION.cff)。 引用当前数据时，请记录固定 Git 提交及清单的 `source_generation_id`。引用既有发行，请使用该发行标签及附件。

- **双协议开源与来源署名：** 精选数据集与日历（`data/`、`calendars/`）采用 **[CC BY 4.0](LICENSE-DATA)** 协议开放共享；脚本、校验规范与技能代码采用 **[MIT](LICENSE-CODE)** 协议。双语术语层（`ecoterm v1.0` G2）整合 7 项上游数据来源，各自适用原始许可（`CC-BY-4.0`、`CC0-1.0`、`LicenseRef-UN-Public-Domain-Official-Decision`），不代表上游机构背书（详见 [`NOTICE`](NOTICE)）。
- **维护团队：** 由西交利物浦大学李娟课题组（[juanli.me](https://juanli.me)）整理维护。

[`submission_decision` 字段](data/journals-policy.json)只列普通研究论文有依据的费用与图像规则。PNAS 按发表卷区分延迟开放出版费与即时开放总费。

《动物学研究》按 2022 年 6 月 1 日起投稿的研究论文费表列页数档及彩图附加费。`zero_fee_path` 的 CSV 空值或 JSON `null` 表示常规无强制费用路径待确认。

在仓库根目录运行 `python scripts/verify_release.py .`，或用同一脚本验证含清单的本地 ZIP。SHA-256 对原始字节校验，数据文本使用 LF，日历保留 CRLF。Avian Research 条目附有可核对适用费率的官方入口。

## 发布治理

统一资源记录目标契约见 [`data/resource.schema.json`](data/resource.schema.json)。来源事实、基线证据、发布清单与决策记录见 [`SOURCE_OF_TRUTH.md`](SOURCE_OF_TRUTH.md)、[`AUDIT.md`](AUDIT.md)、[`RELEASE_CHECKLIST.md`](RELEASE_CHECKLIST.md)、[`DECISIONS.md`](DECISIONS.md) 和 [`REJECTED.md`](REJECTED.md)。引用版本前请运行 `python scripts/verify_release.py . --json` 与 `python scripts/validate_resources.py . --json`。
