# KAIYUANSHE (开源社) corpus: reports, data and OpenShare

*Research note, 25 Nov 2026. Branch R18 in [RESEARCH-REGISTER.md](RESEARCH-REGISTER.md). Evidence levels follow [METHODOLOGY.md](METHODOLOGY.md) §4. Background on the organisation: [CN-FOUNDATIONS.md](CN-FOUNDATIONS.md) §2 and [COSCON-THEMES.md](COSCON-THEMES.md).*

## 0. Why this is a key source

KAIYUANSHE is the volunteer community behind COSCon (China Open Source Conference) and, since 2015, the **China Open Source Annual Report** (中国开源年度报告). It is the longest-running, openly licensed, bilingual series of measurements of Chinese open source:
- the data chapters are built with X-lab/ECNU (OpenDigger, OpenRank);
- the reports also include a developer questionnaire, a commercialisation chapter and a yearly chronicle.

Together with the external report in [EXT-REPORT-CN-OSS-LANDSCAPE.md](EXT-REPORT-CN-OSS-LANDSCAPE.md), it is the main **non-governmental** evidence base for the Chinese side of this project. We treat it as a key source:
- archived in full;
- linked from the home page, the research index and the data page;
- read systematically (roadmap in §5).

**Evidence level.** KAIYUANSHE reports are self-published secondary sources by a named organisation.
- Narrative and chronicle claims are level **B** when they cite primaries, **C** otherwise.
- Their quantitative tables (OpenDigger/OpenRank on GH Archive data) are level **B** for the metric as defined. Our own recomputation from the OpenShare/OpenDigger files below makes them **A** for the figure itself.
- The questionnaires are opt-in surveys, not samples: they are level **C** for population claims.

## 1. What we archived (25 Nov 2026)

**Full mirror of the GitHub organisation's published sites.** All 24 repositories of `github.com/kaiyuanshe` that publish a GitHub Pages site under `kaiyuanshe.github.io/` were cloned with `git clone --mirror` (all branches, full history, about 1 GB). There is also a crawl of the live home site (103 files). Location: `/home/euchina/mirrors/kaiyuanshe/` on the project server (not in git because of its size).

The inventory, with HEAD commit, licence, branches and live URL, is in [`data/external/kaiyuanshe/repos.tsv`](../data/external/kaiyuanshe/repos.tsv). The most relevant items are:

| Item | Years | Language | Licence | Live |
|---|---|---|---|---|
| China Open Source Annual Report 2016 | 2016 | ZH | CC0 1.0 | [site](https://kaiyuanshe.github.io/2016-China-Open-Source-Report/) |
| China Open Source Annual Report 2018, 2019 | 2018–19 | ZH | Apache-2.0 | [2018](https://kaiyuanshe.github.io/2018-China-Open-Source-Report/) · [2019](https://kaiyuanshe.github.io/2019-China-Open-Source-Report/) |
| China Open Source Annual Report 2020, 2021 (PDF; 2021 also EN/JP) and KAIYUANSHE annual reports 2020, 2021 (PDF) | 2020–21 | ZH/EN/JP | not stated | `kaiyuanshe.github.io` repo, branch `hexo`, `document/` |
| China Open Source Annual Report 2023, 2024, 2025 | 2023–25 | ZH + **EN** | CC BY-SA 4.0 | [2023](https://kaiyuanshe.github.io/2023-China-Open-Source-Report/) · [2024](https://kaiyuanshe.github.io/2024-China-Open-Source-Report/) · [2025](https://kaiyuanshe.github.io/2025-China-Open-Source-Report/) |
| **China AI Open Source Ecosystem Blue Paper** (中国人工智能开源生态蓝皮书). **Not a KAIYUANSHE work:** written by the Datawhale AI Industry Research Institute, published by the Hangzhou AI Open Source Ecosystem Academy and co-published by Zhejiang AI institutions, SJTU, ModelScope and others. It is only hosted on KAIYUANSHE's GitHub, with the repo created 6–8 Nov 2026. | Mar 2026 (front matter) | ZH + EN | see repo | [site](https://kaiyuanshe.github.io/China-Artificial-Intelligence-Open-Source-Ecosystem-Blue-Book-2026/) |
| Chinese OSS Landscape (中国开源地图, CNCF Landscape2 fork) | 2026 | ZH | see repo | [site](https://kaiyuanshe.github.io/chinese-oss-landscape/) (31 entries on 25 Nov; live `data/full.json` archived) |
| Japanese translations of the China reports (CNOSSTranslationJP) | 2020– | JP | MIT | [site](https://kaiyuanshe.github.io/CNOSSTranslationJP/) |
| COSCon 2016 site, COSCon posters, KAIYUANSHE report 2015 | 2015–21 | ZH | mixed | see repos.tsv |
| *Becoming an open-source person*, oss-book, open-source articles, conference guide | 2019–26 | ZH | mixed (oss-book CC BY-SA) | see repos.tsv |

**English text available for direct reading** (words per chapter, `en/` folders):

| Report | Chapters |
|---|---|
| 2023 | Data analytics (12.9k), commercialisation (23.8k), chronicle (15.4k), questionnaire (2.6k) |
| 2024 | Data analytics (21.0k), open-source AI (10.9k), commercialisation (12.6k), chronicle (24.1k), questionnaire (4.3k) |
| 2025 | Data (26.3k), open-source AI (18.8k), embodied intelligence (10.1k), commercialisation (13.8k), chronicle (9.6k), questionnaire (5.0k), Web3 (4.9k) |
| AI Blue Paper (Datawhale, Mar 2026) | 5 chapters with references and appendix |

**OpenShare (open-share.com).** This is KAIYUANSHE and X-lab's 2026 platform for open-source contribution, points and talent. Its public analytics are static JSON files on OpenDigger's object storage (`selfoss.open-digger.cn`), which we downloaded with [`tools/openshare_dump.py`](../tools/openshare_dump.py) to `/home/euchina/mirrors/openshare/` (manifest with SHA-256 per file). The files cover:
- **Open World overview.** Developers, contribution and influence by country, for the world and drilled down for China and the US.
  - Natural year 2025, plus the half-year window July 2025 – June 2026.
  - Summary: 9.65 bn GitHub events, 380.7 m repositories, 246 countries. Developers: 180.1 m (27.6 m active) in natural year 2025; 193.9 m (28.9 m active) in the Jul 2025–Jun 2026 window; both updated 8 Oct 2026 (A, [overview/meta.json](https://selfoss.open-digger.cn/openshare/overview/meta.json) and `overview_half_year/meta.json`). *Corrected 7 Dec 2026: the 193.9 m figure was given without its window.*
- **Open Leaderboard.**
  - 9 scopes: Global, China, Agentic AI, Database, Big Data, Cloud Native, Development Tools, Operating System, Web Frameworks.
  - 4 group types: project, repository, initiator (company or organisation), foundation.
  - Ranked by OpenRank, yearly from 2015 and monthly from 2020.
- We did **not** collect user profiles, organisation member lists, points, the shop or messages. Those are personal or account data.

## 2. What it closes in our research

| Open gap (file) | How the corpus closes it |
|---|---|
| COSR25 figures read at level C via secondary reports ([CN-OSS-LANDSCAPE.md](CN-OSS-LANDSCAPE.md) §"Read the KAIYUANSHE 2024 and 2025 reports directly") | The original text in ZH and EN is now archived: re-read the tables and raise them to B, or to A where we recompute them from OpenDigger. |
| KAIYUANSHE FY2022–FY2025 annual reports not fetched ([CN-FOUNDATIONS.md](CN-FOUNDATIONS.md) §2) | 2020 and 2021 annual reports are in the archive (PDF). In the public wiki repo `kaiyuanshe/memory-fragments` (mirrored 26 Nov), the 2022 report is a stub and the 2023 report is an unfinished draft whose **financial statement section is empty**. *Update Dec 2026:* FY2022 finances are now published: the 2022 annual report (foreword 25 May 2023) is a PDF in `kaiyuanshe/kaisource-website` ([PDF](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/report/2022%E5%BC%80%E6%BA%90%E7%A4%BE%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A.pdf)). Income CNY 0.71 m, expense CNY 0.66 m, net CNY 54k (A; the statement is not audited). The statement does not add up: listed income items sum to CNY 566k, CNY 144k less than the stated total (the CNY 144k pending sponsorship appears to be counted twice), and listed expense items sum to CNY 602k, CNY 54k less than the stated total (our arithmetic). FY2023–25 are still unpublished: the annual-reports page on kaisource.org lists none (Dec 2026). |
| COSCon 2016–2017 themes only at level D ([COSCON-THEMES.md](COSCON-THEMES.md)) | ✔ 2016 settled at level A from the official site (18.5). |
| No time series of China's share of global open-source activity | OpenShare's Open World and the "China" scope of the leaderboard give yearly and monthly series since 2015, with a public metric (OpenRank). |
| The 504-project list in the external report lacks AtomGit/Gitee activity | The leaderboard's repo and project entries cover Gitee and AtomGit via OpenDigger where available. Cross-match (18.3). |

## 3. How we use it on the site

- The home page, the research index and the data page now have a **Key sources** block. It shows the external report (PDF, 504-project dataset, analysis) and this KAIYUANSHE corpus with links to every report.
- The reports remain on KAIYUANSHE's own sites; we link to them. We republish nothing under licences that do not allow it (the 2020–21 PDFs carry no licence statement).
- The 2023–2025 reports are CC BY-SA 4.0. Any extract we publish keeps the attribution "China Open Source Annual Report 20xx, KAIYUANSHE (开源社), CC BY-SA 4.0" and the same licence for that extract.

## 4. Relations

KAIYUANSHE is a stakeholder as well as a source: [COLLAB-MAP.md](COLLAB-MAP.md) row `x-kaiyuanshe`, [DIRECTORY-CN.md](DIRECTORY-CN.md) `cm-kaiyuanshe`. The yearly "State of Europe–China Digital Commons" in [OPERATIONS.md](OPERATIONS.md) is planned to be released alongside their report. Building the reading below as an open, citable index of their work is also a concrete basis for contacting them.

**Their international liaison group (国际接轨组) is the natural counterpart.** Source: public wiki, `kaiyuanshe/memory-fragments`, `Wiki/执行委员会/国际接轨组/`, level A for their own plans.
- **Remit.** Its 2024–25 and 2025–26 work plans give it the job of connecting Chinese and global open-source communities. This means:
  - multilingual content, including the English edition of the annual report;
  - presence at international conferences;
  - helping Chinese projects go abroad (openKylin is named).
- **European events in 2025.** Members attended FOSDEM (Brussels, Feb 2025) and OpenUK's State of Open Con (London, Feb 2025).
- **Advisory council.** It discussed "sovereign AI" after an LF AI & Data webinar (Apr 2025) and planned to publish its views.
- **International identity (2026).** KAIYUANSHE now presents itself internationally as **KaiSource**, with an English-default website, www.kaisource.org; its llms.txt says KaiSource, KaiYuanShe and KAIYUANSHE are the same community (A, [llms.txt](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/llms.txt)). Three of the five board members elected on 24 Feb 2026 list international liaison (国际接轨) in their portfolios (A, KAIYUANSHE site content, [preview-content.json](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/src/data/preview-content.json)). Its June 2026 council newsletter announced that its OpenGood group would represent it at UN Open Source Week (New York, 22–26 Jun 2026), its first UN-related open-source stage (A for the announcement; delivery not verified). Organisational contacts: the board address and the liaison group.
- **Formal cooperation partners.** The 2022 annual report lists its international cooperation as FOSSASIA Summit 2022, GitHub Universe 2022 and the China-Japan-Korea IT Director-General OSS meeting; no European event or partner is listed (A). European contacts came later: FOSDEM and State of Open Con (2025, above), guests from FOSDEM and OpenUK at COSCon'25 (A, KAIYUANSHE recap), and a first European member in 2026 (A, June 2026 newsletter). INFERENCE: Europe is still thin in its formal cooperation, which supports proposing a joint session.
- **For engagement.** The group meets every two weeks and already targets FOSDEM-type venues. A joint session or a bilingual interview series at FOSDEM 2027 or COSCon'27 fits both their plan and our mission. Contact through the group, not through individuals; the wiki names volunteers and we do not reproduce their names.
- The wiki also holds council minutes (`kaiyuanshe/RFC`, mirrored), useful for governance (CN-FOUNDATIONS §2).

## 5. Research roadmap (R18)

| # | Task | Output |
|---|---|---|
| 18.1 | ✔ (26 Nov, §7.1) Read the EN data chapters 2023–2025 and extract every quantitative claim about China vs the world (developers, OpenRank, top projects, foundations). | `data/external/kaiyuanshe/cosr-claims.tsv` with chapter, claim and level |
| 18.2 | Recompute the headline figures from the OpenShare files: China's share of developers, contribution and influence; top Chinese projects and initiators per year; Operating System and Cloud Native scopes. | Table in CN-OSS-LANDSCAPE, level A for the figures |
| 18.3 | Cross-match the leaderboard's "China" scope (project and repo, 2025) with the external report's 504 projects and with our catalogue. | List of projects missing from each |
| 18.4 | ◐ KAIYUANSHE FY2022–2025 annual reports. FY2022 published (2022 annual report PDF in kaiyuanshe/kaisource-website; figures in §2; internal arithmetic gaps of CNY 54k on expense and CNY 144k on income). FY2023–25 still unpublished (kaisource.org annual-reports page lists none, Dec 2026); ask them. | Update CN-FOUNDATIONS §2 (not yet done) |
| 18.5 | ✔ COSCon 2016 slogan from the archived COSCON2016 site: "天下开源是一家、社区携手迸火花" (A), 26 Nov. | Done: COSCON-THEMES row 1 |
| 18.6 | ✔ (26 Nov, §7.4; not a KAIYUANSHE work) Read the AI Blue Paper (EN) for policy, funding and international-cooperation passages. | Note plus claims TSV |
| 18.7 | ✔ (26 Nov, §7.2) Read the commercialisation and questionnaire chapters for funding models of Chinese open-source companies, to compare with PROJECT-FUNDING. | Rows in project-funding where applicable |
| 18.9 | Ask KAIYUANSHE/X-lab for the inclusion criteria of the "China" scope and for the country-attribution method behind "influence". | Note in §6 |
| 18.10 | Resolve conflicts C1–C5 (§7.3) and check the 2023 VC tables against the Chinese edition before adding a CN equity-VC layer to data/funding. | Corrections in CN-FOUNDATIONS / FUNDING-COMPARISON |
| 18.11 | Trace the new items of §7.3 to primaries: model licences, GPL rulings, SBOM standard 2024-1400T-SJ, GB 45438-2025, WAIC initiative, China–ASEAN and China–Russia mechanisms. | Archive + level A/B |
| 18.11 ✔ (27 Nov, partial) | Done for GPL rulings ([GPL-CASE-LAW](GPL-CASE-LAW.md)), SBOM standards ([CRA-SBOM-CN](CRA-SBOM-CN.md): 2024-1400T-SJ is now SJ/T 12097-2026; national GB/T 47020-2026; GB 45438-2025 is AI-content labelling, not SBOM) and China–ASEAN/Russia mechanisms ([CN-ASEAN-RUSSIA-MECHANISMS](CN-ASEAN-RUSSIA-MECHANISMS.md); WAIC plan does not mention ASEAN). Model licences: OpenAtom Model License v1.0 traced (Dec 2026, §7.3); Mulan-Qizhi, BAAI and Mulan-Magnolia still open. | Archived, levels A/A-v/B |
| 18.12 | Recompute the country × project-origin contribution matrix from OpenDigger event data, adding EU-led projects and the EU27 as one unit (indicators I1–I6 in [CONTRIBUTION-FLOWS](CONTRIBUTION-FLOWS.md)). | Matrix at level A + code |
| 18.8 | Refresh the mirror quarterly (`git remote update` in each mirror, re-run `tools/openshare_dump.py`). **Re-run now (Dec 2026):** month 2026-11 leaderboard files (the 36 404s of 25 Nov) are published (fetched 2 Dec), and the 2026-10 China project file was republished after our 25 Nov copy with 287 instead of 282 projects, so our mirror's 2026-10 files are stale. Overview meta unchanged (8 Oct 2026). | Manifest diff |

## 6. Findings from the OpenDigger data (18.2–18.3, first pass, 26 Nov 2026)

*Figures recomputed by us from the archived OpenShare/OpenDigger files ([`tools/kys_opendigger_analysis.py`](../tools/kys_opendigger_analysis.py); tables in [`data/external/kaiyuanshe/derived/`](../data/external/kaiyuanshe/derived/), full summary in [SUMMARY.md](../data/external/kaiyuanshe/derived/SUMMARY.md)). The figures are level A as calculations on the published data. As measures of "open source", they are only as good as OpenRank and GitHub/Gitee/AtomGit coverage, so read them with the caveats below.*

1. **FACT (A, OpenDigger 2025). Europe contributes more developer activity than China; China owns more of the projects that matter.**

   | | Share of active developers | Share of developer OpenRank contribution | Share of project OpenRank influence |
   |---|---|---|---|
   | EU27 | 20.5% | 28.9% | 6.6% |
   | China | 8.6% | 6.5% | 20.1% |
   | US | 17.0% | 22.9% | 68.7% |

   - Germany is second in the world for developer contribution, after the US and ahead of China. France is 6th, the Netherlands 9th.
   - **INFERENCE.** This is the clearest quantitative case for the project's "compete above, cooperate below" thesis: Europe supplies labour to the commons largely through projects initiated elsewhere (mostly US), while China has built its own project base.
2. **FACT (A). Chinese projects hold 13.7% of the global top-300 OpenRank (2025), up from 2.1% in 2015.**
   - The number of Chinese projects in the top 300 fell from 60 (2018) to 34 (2025), so the share is concentrating in fewer, larger projects.
   - **OpenHarmony is no. 1 in the world in 2025** (OpenRank 82,122, twice Azure's). openEuler is 13th.
   - Chinese initiators hold 16.7% of the top-300 initiator OpenRank, up from 4.1% in 2015. Huawei is 2nd after Microsoft and Alibaba 11th.
2b. **FACT (A, our computation). OpenShare "China" figures are increasingly a measure of Huawei's ecosystem.** Huawei's share of the OpenRank of all Chinese initiators was 39.3% for calendar 2025. In the monthly files it rose from 36.2% (Jan 2025) and 48.5% (Dec 2025) to 57.9% (Apr 2026), 75.7% (Jul 2026), 65.7% (Sep 2026) and 65.1% (Nov 2026). In Nov 2026 the top seven projects (OpenHarmony, CANN, Ascend, openEuler, openJiuwen, openUBMC, Cangjie) are all Huawei-initiated and hold 74.9% of project OpenRank. Sources: archived Nov 2026 files ([initiator](https://selfoss.open-digger.cn/open_leaderboard/china/initiator/month/202611/data.json), [project](https://selfoss.open-digger.cn/open_leaderboard/china/project/month/202611/data.json)) and our mirror. INFERENCE: this strengthens the caveat on corporate projects with many employee contributors; "China" trends in OpenShare should not be read as broad-based.
3. **FACT (A). Chinese projects make up 25.9% of foundation OpenRank (2025), up from 2.7% in 2015.**
   - The OpenAtom Foundation is no. 1 of 34 foundations.
   - Inside the ASF, Chinese projects account for 25,394 of 106,336 OpenRank (24%).
   - This supports the external report's finding (R17) that Apache is the main international foundation channel for Chinese projects.
4. **FACT (A). China's share of global active developers is flat at about 8–9% (2021–2025)**, and of developer contribution at about 6.5%. The growth in point 2 comes from projects, not from developer headcount.
5. **Cross-match (18.3).** Of the 282 projects in OpenShare's China scope, 94 match the external report's 504 by name and 188 do not. The unmatched include 1Panel, SecretFlow, Coze, OpenTiny, JumpServer, Asterinas, openFuyao, OpenBMB, DeepSeek-V3/R1, MeterSphere and KusionStack. Name matching is approximate (variants such as "DeepSeek-V3" vs "DeepSeek"); list in `xmatch-opendigger-vs-ext-report.tsv`.

**Caveats.**
- OpenRank weights project activity by collaboration networks. Large corporate projects with many employee contributors, such as OpenHarmony, score high whatever their external adoption.
- Developers are located by self-declared profile data; many have none.
- **Gitee and AtomGit are counted entirely as China** in the OpenShare country figures (no location data on those platforms), and AtomGit users are added to China's developer count at 80%; from 2025 values are multiplied by 1.15 (shares unchanged). Developer country is the geocoded GitHub profile location. Source: OpenDigger code, see [CONTRIBUTION-FLOWS](CONTRIBUTION-FLOWS.md) §5.1.
- "Influence" lists only 30 countries, so shares of influence are shares of that subset.
- OpenShare's "China" scope is KAIYUANSHE/X-lab's list (282 projects, 136 initiators). Inclusion criteria are not published; ask (18.9).
- **The China scope is not fixed.** Five projects (openJiuwen, openUBMC, TRAE, AtomCode, GPAC, a CSSC CAD kernel) and two initiators (AtomGit, China State Shipbuilding) were added in the 2026-10 file without removals: 287 projects, 138 initiators (A, [Nov 2026 file](https://selfoss.open-digger.cn/open_leaderboard/china/project/month/202611/data.json), our comparison). Freeze and record the scope list with each data pull (hash the project list); otherwise month-to-month shares mix scope changes with activity changes.

## 7. What the reports say (18.1, 18.6, 18.7 and chronicles; read 26 Nov 2026)

All the English chapters of the 2023–2025 reports and the AI Blue Paper were read in full, about 240k words. **1,348 claims** were extracted with a verbatim quote of at most 25 words each, checked automatically against the source. Tables are in [`data/external/kaiyuanshe/claims/`](../data/external/kaiyuanshe/claims/): `18.1-data-claims.tsv` (469), `18.7-commercial-claims.tsv` (212), `18-chronicle-claims.tsv` (511), `18.6-bluebook-claims.tsv` (156); reading notes in the same folder. All these claims are **level C** ("reported by KAIYUANSHE/X-lab") until traced to a primary, except where we recomputed them (§6).

### 7.1 Data chapters (18.1)
- **Europe ahead of China on developers.**
  - The 2024 report counts the **EU as one unit: 17.28 m active GitHub developers (+22.7%), 2nd**; China 9.40 m (+6.1%), 4th. Germany is also listed separately, so it is double-counted.
  - On the 2025 developer-influence metric, **Germany is 2nd (625,814) and China 3rd (611,892)**, and Germany has more high-impact developers (159 vs 110).
  - This agrees with our recomputation in §6: EU27 28.9% vs China 6.5% of developer contribution, with China ahead only on *project* influence.
- **Chinese projects are inward-facing.**
  - 79.1% of contributions to China-led projects come from China, and EU countries supply only about 3%.
  - EU countries supply about 15% of contributions to US-led projects.
  - Full table, EU aggregates, bounds and proposed cooperation indicators: [CONTRIBUTION-FLOWS](CONTRIBUTION-FLOWS.md).
  - **INFERENCE.** This measures the gap our cooperation agenda targets: European developers are a large external workforce of the commons, but they are almost absent from Chinese-led projects.
- **Activity is moving off GitHub.** In 2025 China added about 15k new GitHub developers against over 1 m on Gitee/AtomGit. GitHub-only comparisons increasingly undercount China.
- **Reliability.**
  - There are series breaks every year: Gitee is added in 2023; 2024 drops GitLink and lacks Oct–Dec; 2025 uses a new framework.
  - "China" includes Taiwan, Hong Kong and (2025) Macao.
  - China's developer totals range from 2.1 m to over 20 m depending on the year and definition.
  - The 2024 province shares are copied from 2023, and some 2025 table labels are swapped.
  - **Do not build time series from the reports; use the OpenDigger files (§6).**

### 7.2 Commercialisation and surveys (18.7)
- **Deal-level data exists only in 2023.**
  - That chapter was written by **Yunqi Partners**, a VC fund that names its own portfolio.
  - It has a table of 58 Chinese open-source startups and their latest rounds, and a table of 9 open-model startups: Zhipu CNY 1.2 bn (Sep 2023), Baichuan US$300 m, Gitee/OSChina B+ round CNY 775 m (Jul 2023, investors not named).
  - The English table is machine-translated, and "dollars" often means yuan. **Check against the Chinese edition before adding anything to `data/funding/`.**
- **The 2024 investor interviews describe** US outbound-investment rules hurting USD funds and a shift to RMB funds backed by local governments. Software revenue comes mostly from SOEs and central enterprises ("inverted pyramid"), and willingness to pay is weak. This supports our finding that Xinchuang procurement is China's main demand-side instrument.
- **Surveys** (n = 875 / 631 / 350, opt-in convenience samples, no weighting):
  - up to half of contributors get no financial return, and donations stay in single digits;
  - there are no questions on employer support, foundations or Europe.
  - Level C, not generalisable.
- **Europe appears as a competitor or a benchmark**, never as a partner. One investor advises Chinese firms to target markets "European and American companies are reluctant to touch".

### 7.3 Chronicles, open-source AI, embodied AI, Web3 (511 events)
- **New to the repo, to trace to primaries:**
  - Chinese **AI model and data licences**: OpenAtom Model License v1.0 (Sep 2024), Mulan-Qizhi (Dec 2023), Zhiyuan/BAAI (May 2023), Mulan-Magnolia Open Data License. *Traced Dec 2026:* the OpenAtom Model License v1.0 was released on 25 Sep 2024 as a bilingual licence for model parameters and weights (A, [openatom.cn](https://www.openatom.cn/law/licence)). It grants a perpetual, worldwide, royalty-free licence with no field-of-use restriction beyond a ban on unlawful use; the Chinese text prevails where Chinese law applies; ScanCode classifies it as permissive (B, [ScanCode LicenseDB](https://scancode-licensedb.aboutcode.org/openatom-model-1.0.html)). Mulan-Qizhi, BAAI and Mulan-Magnolia remain to be traced.
  - **Court rulings on the GPL**: Supreme People's Court IP Tribunal, Wangjing v Yibang ((2021)最高法知民终51号, 12 Oct 2023, about the OfficeTen software; the report calls it the "OfficeTen ruling"); DedeCMS, Wuxi (Feb 2024). Traced to primaries and compared with European case law in [GPL-CASE-LAW](GPL-CASE-LAW.md).
  - **SBOM**:
    - the SBOM Chain initiative (Sep 2024);
    - the industry standard *SBOM Data Format Specification*, project no. 2024-1400T-SJ, a direct analogue of the CRA's SBOM duty;
    - GB 45438-2025, an AIGC labelling standard that touches open-weight distribution.
  - **China's external open-source diplomacy**:
    - WAIC Global AI Governance Action Initiative (Jul 2025);
    - MIIT international AI open-source cooperation initiative;
    - MOST China–ASEAN AI open-source community;
    - China–Russia consultation mechanism on AI and open source (May 2024);
    - MIIT promoting openEuler in Africa (Jul 2024).
  - **OpenAtom hosted the 2nd Open Source Congress** (Beijing, Aug 2024) with the Linux Foundation, the **Eclipse Foundation**, OSI, OpenInfra and the Rust Foundation.
  - **Public procurement of AI agents**, H1 2025: 371 awards, RMB 1.016 bn.
- **Europe in the chronicles (46 mentions).**
  - The CRA is mentioned throughout, including the ASF's compliance work.
  - The EU Open Source Policy Summit 2025 explored an EU-supported long-term maintenance fund.
  - The Horizon Europe **€107 m RAISE pilot** is mentioned.
  - The 2025 report names a Commission "open source first" roadmap with a "European Open Source Sovereignty Fund"; the name and fund label are **unverified (C)**, so check against R01.
  - It reports the **OpenHarmony × Eclipse Oniro** overseas launch and the Lasso/Orange ruling (reported as €650k; the judgment awards €800k plus €60k costs, see [GPL-CASE-LAW](GPL-CASE-LAW.md)).
- **Conflicts with our documents (to resolve; our A-level data prevails meanwhile):**
  - **C1:** OpenAtom's hosting of the 2024 Congress qualifies CN-FOUNDATIONS §7 finding 2 (no international cooperation in its 2026 coverage). Restate the finding as a 2024→2026 change.
  - **C2:** the report says CNY 13.384 m was awarded in the 2023 OpenAtom Competition, but OpenAtom's own 2023 accounts show CNY 5.62 m spent. The prizes may have been paid partly outside the foundation (co-organisers, local governments). Do not use 13.4 m as OpenAtom spending.
  - **C3:** Shenzhen "up to CNY 20 m for major open-source projects" (report) vs our CNY 10 m (A). Possibly a different instrument; check.
  - **C4:** Guangdong CNY 8 m and Shanghai CNY 5 m are dated 2025 in the report and 2026 in FUNDING-COMPARISON. Find which Shanghai text carries the 5 m, because 沪府办〔2025〕33号 has no amounts.
  - **C5:** the report gives DeepSeek-V3/R1 as "DeepSeek License"; we have MIT (A). R1 and later V3 are MIT. The report is imprecise.

### 7.4 AI Blue Paper (18.6)
- **Authorship.** The Blue Paper is **not a KAIYUANSHE work**. It was written by the Datawhale AI Industry Research Institute, published by the Hangzhou AI Open Source Ecosystem Academy and co-published by Zhejiang AI institutions, SJTU and ModelScope (March 2026). Datawhale also appears in it as a case study, so its self-descriptions are C.
- **Main argument.** China leads on open-weight models at the application layer, but the foundations stay closed: chips, compute, training and inference systems. Neutral, foundation-governed projects are rare in China, against about 40% of high-impact US projects.
- **Model openness.**
  - None of Qwen, GLM, DeepSeek, MiniMax or Intern releases its pretraining data.
  - Their licences are Apache/MIT, so by the book's own reading of OSAID 1.0 they are open-weight, not open-source AI. This is relevant to the AI Act's open-source exemption.
- **Policy anchors with dates:**
  - State Council "AI+" opinions (Aug 2025);
  - MIIT and 7 ministries, AI+ manufacturing (Jan 2026);
  - 2026 Government Work Report ("support AI open-source communities");
  - local 2027–28 targets for Shanghai, Beijing and Suzhou.
- **Funding.** Money flows through compute, model, data and corpus vouchers and through guidance funds. There are **no figures on public money for neutral foundations**.
- **Europe.** It is mentioned once (the "market-driven" US and Europe). The comparison is China–US only.
- **Accuracy.** At least four citation errors, listed in the notes.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-13
- **FACT (A).** X-lab published on 2 Nov 2026 a public review draft of the monograph "Open Source Evaluatology: Theory, Methods, and Empirical Studies" (Wang Wei, Zhao Shengyu, Han Fanyu, Xia Xiaoya; 11 chapters incl. OpenRank, OpenDigger and open-source think tanks), readable online in English; no PDF is published and no open-content licence has yet been assigned to the text. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/open-source-evaluatology/main/README.md) (archived `sources/archive/raw.githubusercontent.com-ab972ff62a.agent.md`).
- **FACT (A).** In chapter 10 of the Open Source Evaluatology draft (2 Nov 2026), X-lab itself states that the public GOSD 2026 geographical aggregates do not expose all the individual entity-to-region assignments needed for an independent reconstruction, i.e. the country attribution behind its maps cannot be reproduced from the published data. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/open-source-evaluatology/main/manuscript/chapters/chapter10.tex) (archived `sources/archive/raw.githubusercontent.com-ea13ee10b1.agent.tex`).
- **FACT (A).** The same chapter (2 Nov 2026) gives the GOSD 2026 calendar-2025 GitHub active-developer map top five as the US 4.941 m, India 2.851 m, China 2.505 m, Brazil 1.935 m and Germany 1.419 m; these differ from the GOSD five-group figures already in the chapter (US 4.652 m, China 4.545 m for Jul 2025-Jun 2026), confirming that China counts depend strongly on scope and window. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/open-source-evaluatology/main/manuscript/chapters/chapter10.tex) (archived `sources/archive/raw.githubusercontent.com-ea13ee10b1.agent.tex`).
- **FACT (A).** X-lab delivered the first edition of OpenDipper (开源北斗), an open-source ecosystem observatory built on OpenDigger and OpenRank, on 28 Oct 2026, with five modules (global observation, AI radar, Open Galaxy, Agent intelligence room, community). Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/open-dipper/main/CHANGELOG.md) (archived `sources/archive/raw.githubusercontent.com-78ff1fd606.agent.md`).
- **FACT (A).** As of 13 Dec 2026 OpenDipper's Open Galaxy module covers 19,771 code repositories plus 24,000 model/dataset/Space nodes, and its AI radar 160 sourced identities; the README states that synthetic activity is not live measurement and that the radar index is a preview sample. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/open-dipper/main/README.md) (archived `sources/archive/raw.githubusercontent.com-1a479751cf.agent.md`).
- **FACT (B).** A peer-reviewed paper on OpenDigger (ACM Web Conference WWW 2026, pp. 7745-7756, published 12 Apr 2026) by ECNU authors with co-authors from Tongji, Ant Group, the China Electronics Standardization Institute (CESI), Alibaba and the Apache Software Foundation reports that OpenDigger has accumulated over 9 billion GitHub and Gitee log records and is deployed at Alibaba, Ant Group, the Apache Foundation and the Mulan open source community. Source: [pure.ecnu.edu.cn](https://pure.ecnu.edu.cn/zh/publications/opendigger-a-practical-framework-for-assessing-community-health-a/) (archived `sources/archive/pure.ecnu.edu.cn-69fddbc84a.agent.html`).
- **FACT (B).** Tide News reported on 14 Nov 2026 that COSCon'26 in Hangzhou had over 1,000 attendees on its first day, that Angie Jones, VP of developer experience at the Agentic AI Foundation (AAIF), gave a main-forum talk, and that a youth forum had more than 20 child speakers; this is the first named international speaker for COSCon'26 we have found (no European speaker identified). Source: [tidenews.com.cn](https://tidenews.com.cn/news.html?id=3614824) (archived `sources/archive/tidenews.com.cn-75db397727.agent.html`).
- **Not found.** 2026 China Open Source Annual Report or call for contributions: WebSearch (ZH) "2026中国开源年度报告 开源社" and KAIYUANSHE GitHub org (repos sorted by push, 13 Dec 2026) found nothing; newest report repo still 2025-China-Open-Source-Report (last push 20 Sep 2026).
- **Not found.** COSCon'26 official KAIYUANSHE wrap-up: kaisource-website has no commits since 26 Nov 2026 and kaiyuanshe/website only a partner update (20 Nov); WebSearch (ZH) returned only media pieces (tidenews, ifeng, caiwennews) already archived. No official attendance, track list or speaker list found.
- **Not found.** OpenShare: China project leaderboard for 2026-12 returns 404 on 13 Dec 2026 (expected); leaderboard meta.json updatedAt = 5 Dec 2026, same 9 scopes; no methodology for the China scope (18.9). Chinese OSS Landscape full.json still has 31 items (unchanged since 25 Nov; last content commit 27 Oct 2026).
- **Not found.** 18.9 country attribution: WebSearch (ZH) "OpenRank 国家 归属 方法 开发者 地理位置 X-lab" found no published entity-level attribution method beyond GOSD Appendix A and the Evaluatology draft.
- **Not found.** 18.10 (conflicts C1-C5, 2023 VC tables) and 18.11 remaining model licences (Mulan-Qizhi, BAAI): not re-searched in this run beyond the above; no new primary found.

### 2026-12-08
- **FACT (A).** The 2026 Global Open Source Development Report (GOSD 2026), whose online edition was last updated on 22 Oct 2026 and which media reported on 2 Dec 2026 as recently released by X-lab, is led by the CAST UN Consultative Committee on Open Source and Innovation (中国科协联合国咨商开源创新专委会); its source text and per-figure data are on GitHub under CC BY 4.0. Source: [x-lab.info](https://www.x-lab.info/2026-Global-Open-Source-Development-Report/) (archived `sources/archive/www.x-lab.info-f920530c36.agent.html`).
- **FACT (B).** GOSD 2026 (period 1 Jul 2025 to 30 Jun 2026) ranks OpenHarmony first among global projects with OpenRank 75,809.42 (2.6 times Azure) and counts 7 Chinese projects in the global top 100 (OpenHarmony, openEuler, CANN, Ascend, MindSpore, PaddlePaddle, Cangjie), all Huawei-, OpenAtom- or Baidu-led base software and AI compute projects. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/chapters/chapter3/3.4-%E5%85%A8%E7%90%83%E5%BC%80%E6%BA%90%E9%A1%B9%E7%9B%AE%E5%BD%B1%E5%93%8D%E5%8A%9B%E6%8E%92%E8%A1%8C%E6%A6%9C-P-Ranking.md) (archived `sources/archive/raw.githubusercontent.com-9ba6de3803.agent.md`).
- **FACT (B).** GOSD 2026's own data file for the top-100 project country distribution gives the US 69 projects, China 7, the Netherlands 3, Germany 3, Belgium 1 and Bulgaria 1 (EU countries 8 in total, our sum), while the Markdown table in the same chapter gives the US 63 and lists Kotlin under Czechia; the report is internally inconsistent on these counts. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/data/processed/chapter3/table-3-4-2_project_country_distribution_top100.csv) (archived `sources/archive/raw.githubusercontent.com-a096fa19fb.agent.csv`).
- **FACT (B).** In GOSD 2026's foundation ranking (Jul 2025 to Jun 2026) the Linux Foundation, merged with its 14 sub-foundations, is first with OpenRank 196,128.27, the OpenAtom Foundation second with 99,965.35 and 23,173 active developers, and the Apache Software Foundation third with 81,247.51. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/chapters/chapter3/3.3-%E5%85%A8%E7%90%83%E5%BC%80%E6%BA%90%E5%9F%BA%E9%87%91%E4%BC%9A%E5%BD%B1%E5%93%8D%E5%8A%9B%E6%8E%92%E8%A1%8C%E6%A6%9C-F-Ranking.md) (archived `sources/archive/raw.githubusercontent.com-17daab06fb.agent.md`).
- **FACT (B).** GOSD 2026's foundation table lists the Eclipse Foundation 20th of 21 with OpenRank 111.19 and 189 active developers and codes its country as Canada; the only foundations coded to an EU country are the Dutch NixOS (4th) and Godot (7th) foundations. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/data/processed/chapter3/table-3-3-1_global_foundation_openrank.csv) (archived `sources/archive/raw.githubusercontent.com-8fb04b8882.agent.csv`).
- **FACT (B).** In GOSD 2026's global company ranking (Jul 2025 to Jun 2026) Huawei is second after Microsoft with OpenRank 141,253.65 and 20,311 active repositories; Alibaba (11), ByteDance (13) and Ant Group (22) are the other Chinese firms in the top 30, and the only EU-based firms are JetBrains (18, coded Netherlands) and Odoo (27, Belgium). Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/data/processed/chapter3/table-3-2-1_global_company_openrank_top30.csv) (archived `sources/archive/raw.githubusercontent.com-371ba976d2.agent.csv`).
- **FACT (B).** GOSD 2026's "five-group" statistics for reporting year 2026 (Jul 2025 to Jun 2026) put developer OpenRank contribution at 6.50 m for Europe, 4.43 m for China and 4.24 m for the US (China 4.5% above the US), whereas its GitHub-location map for calendar 2025 gives the US 4.24 m, Germany 1.55 m and China 1.21 m; the report states the two scopes cannot be merged or subtracted. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/chapters/chapter2/2.2-%E5%85%A8%E7%90%83%E5%BC%80%E6%BA%90%E8%B4%A1%E7%8C%AE%E5%9C%B0%E5%9B%BE-C-Map.md) (archived `sources/archive/raw.githubusercontent.com-e8193e202a.agent.md`).
- **FACT (B).** In the same five-group statistics GOSD 2026 reports 6.754 m active developers in Europe, 4.652 m in the US and 4.545 m in China for 2026, with China up 1.345 m (+42.0%) on 2025; the report separately counts about 11.28 m active developers on AtomGit and Gitee. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/chapters/chapter2/2.1-%E5%85%A8%E7%90%83%E5%BC%80%E6%BA%90%E6%B4%BB%E8%B7%83%E5%9C%B0%E5%9B%BE-V-Map.md) (archived `sources/archive/raw.githubusercontent.com-ca0ff2232c.agent.md`).
- **FACT (A).** GOSD 2026 Appendix A (updated 22 Oct 2026) states X-lab's attribution rules: developer location is standardised from public profiles and does not establish nationality; project or organisation geography is the public organisational relationship used by the ranking; China's provincial view retains Taiwan, Hong Kong and Macao records; unknown locations stay in global totals. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/X-lab2017/2026-Global-Open-Source-Development-Report/main/appendices/appendix-a.en.md) (archived `sources/archive/raw.githubusercontent.com-5f6fecc1ab.agent.md`).
- **FACT (A).** On 14 Sep 2023 the OSI License Committee recommended that the four Mulan Open Works Licences (MulanOWL, Dec 2022, covering works including 'model works') are not appropriate for OSI approval because, as open culture licences, they are outside OSI's purview; the Board vote was scheduled for 15 Sep 2023. Source: [lists.opensource.org](https://lists.opensource.org/pipermail/license-review_lists.opensource.org/2023-September/005422.html) (archived `sources/archive/lists.opensource.org-388a824808.agent.html`).
- **Not found.** Searched WebSearch (ZH) "开源社 2026中国开源年度报告 征集 OR 发布" and the kaiyuanshe GitHub org (repos sorted by push, 8 Dec 2026): no 2026 China Open Source Annual Report or call for contributions; newest report repo is still 2025-China-Open-Source-Report (last push 20 Sep 2026).
- **Not found.** COSCon'26 official wrap-up (attendance, tracks, international speakers) from KAIYUANSHE: still not found. kaisource-website src/data/preview-content.json is byte-identical (SHA-256 ed3ebb35…) to the copy archived on 2 Dec; repo commits to 26 Nov are code fixes. Media coverage found (tidenews, ifeng, caiwennews) is already archived.
- **Not found.** Mulan-Qizhi (木兰-启智) model licence and BAAI model licence: WebSearch (ZH) found no primary text; only OpenI's own 启智开源许可证 and the MulanOWL OSI thread. 18.11 remains open for these.
- **Not found.** OpenShare monthly leaderboard for 2026-12 not yet published (china/project/month/202612 returns 404 on 8 Dec 2026, expected); leaderboard meta updated 5 Dec 2026 lists the same 9 scopes and 4 group types, with no methodology for the China scope.
- **Not found.** GOSD 2026: no press release or launch event page from X-lab or CAST was found; the 2 Dec 2026 media reports (IT之家, 环球科技网 via ifeng; mydrivers) cite the OpenAtom Foundation as the source. Release date of the full report other than the 22 Oct 2026 online update is therefore unverified.
- **Not found.** 18.10 conflicts C1-C5 and KAIYUANSHE FY2023-25 finances were not re-examined in this run.

### 2026-12-02
- **FACT (A).** KAIYUANSHE's annual report for 2022 (foreword dated 25 May 2023) is published as a PDF in its new website repository; its FY22 financial statement reports total income of CNY 710,032.00, total expense of CNY 655,662.49 and net income of CNY 54,369.95, with sponsorship of CNY 526,000 (of which CNY 144,000 pending). This closes the FY2022 part of gap 18.4. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/report/2022%E5%BC%80%E6%BA%90%E7%A4%BE%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A.pdf) (archived `sources/archive/raw.githubusercontent.com-659e0e796b.agent.pdf`).
- **FACT (A).** The FY22 statement in KAIYUANSHE's 2022 annual report does not add up: listed income items sum to CNY 566,032.44 (710,032.44 if the CNY 144,000 pending sponsorship is counted again), and listed expense items sum to CNY 601,662.49, CNY 54,000 less than the stated total expense of CNY 655,662.49 (our arithmetic on the published lines, Dec 2026). Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/report/2022%E5%BC%80%E6%BA%90%E7%A4%BE%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A.pdf) (archived `sources/archive/raw.githubusercontent.com-659e0e796b.agent.pdf`).
- **FACT (A).** KAIYUANSHE's 2022 annual report lists its international cooperation in 2022 as FOSSASIA Summit 2022, GitHub Universe 2022 (community session) and the 20th China-Japan-Korea IT Director-General OSS meeting / Northeast Asia OSS forum; no European event or partner is listed. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/report/2022%E5%BC%80%E6%BA%90%E7%A4%BE%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A.pdf) (archived `sources/archive/raw.githubusercontent.com-659e0e796b.agent.pdf`).
- **FACT (A).** Since late 2026 KAIYUANSHE uses the English name KaiSource and runs an English-default international website, www.kaisource.org, from the same codebase as kaiyuanshe.cn (repository kaisource-website, created 7 Oct 2026); its llms.txt states that KaiSource, KaiYuanShe and KAIYUANSHE are the same community. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/llms.txt) (archived `sources/archive/raw.githubusercontent.com-ddfb8dc101.agent.txt`).
- **FACT (A).** KAIYUANSHE's own announcement (22 Sep 2026, COSCon'26 organising committee) states that COSCon'26, the 11th China Open Source Conference, has the theme 开源下一代 / OpenSource: The Next Generation and is co-hosted by KAIYUANSHE and Datawhale; its June 2026 council newsletter states that the 14-15 Nov 2026 edition at Hangzhou Yungu Center is the first in Hangzhou since COSCon began in 2015. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/src/data/preview-content.json) (archived `sources/archive/raw.githubusercontent.com-ad99d80c58.agent.json`).
- **FACT (A).** On 24 Feb 2026 KAIYUANSHE's formal members elected a five-member 2026 board; the chair and two other board members each list international liaison (国际接轨) in their portfolios, i.e. three of five board members cover international relations. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/src/data/preview-content.json) (archived `sources/archive/raw.githubusercontent.com-ad99d80c58.agent.json`).
- **FACT (A).** KAIYUANSHE's first council newsletter (June 2026) announced that the head of its OpenGood public-interest group would represent KAIYUANSHE at UN Open Source Week in New York (22-26 Jun 2026), described as its first appearance on a UN-related open-source stage; this is an announcement, delivery not verified. Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/src/data/preview-content.json) (archived `sources/archive/raw.githubusercontent.com-ad99d80c58.agent.json`).
- **FACT (B).** According to a 15 Nov 2026 report, COSCon'26 (14-15 Nov 2026, Hangzhou) held a ceremony for the first batch of 'open-source mentors', released the China AI Open-Source Ecosystem Blue Book, and had a main-forum roundtable on the next ten years of global open-source communities. Source: [caiwennews.com](https://www.caiwennews.com/article/1701238.shtml) (archived `sources/archive/www.caiwennews.com-f1bbc73f44.agent.html`).
- **FACT (A).** In OpenShare's China leaderboard for November 2026, Huawei holds 65.1% of the OpenRank of all 138 Chinese initiators (20,159.13 of 30,979.9), against 39.3% for calendar 2025 and 45.8% for January 2026; the next initiators are Alibaba (6.0%) and ByteDance (4.0%) (our computation on the published file, 2 Dec 2026). Source: [selfoss.open-digger.cn](https://selfoss.open-digger.cn/open_leaderboard/china/initiator/month/202611/data.json) (archived `sources/archive/selfoss.open-digger.cn-3a925e2c86.agent.json`).
- **FACT (A).** In the November 2026 China project leaderboard, the top seven projects (OpenHarmony, CANN, Ascend, openEuler, openJiuwen, openUBMC, Cangjie) are all Huawei-initiated and hold 74.9% of the OpenRank of the 287 listed projects, against 56.7% for the top seven in calendar 2025, when PaddlePaddle, Milvus and ModelScope were among them (our computation). Source: [selfoss.open-digger.cn](https://selfoss.open-digger.cn/open_leaderboard/china/project/month/202611/data.json) (archived `sources/archive/selfoss.open-digger.cn-4f9b3f64f5.agent.json`).
- **FACT (A).** The OpenShare China scope changed between the September and October 2026 monthly files: five projects were added (openJiuwen, openUBMC, TRAE, AtomCode, GPAC) and two initiators (AtomGit and China State Shipbuilding Corporation), taking the scope from 282 to 287 projects and 136 to 138 initiators; no project was removed. 'GPAC' here is a CSSC 3D CAD kernel, not the French GPAC multimedia framework. Source: [selfoss.open-digger.cn](https://selfoss.open-digger.cn/open_leaderboard/china/project/month/202611/data.json) (archived `sources/archive/selfoss.open-digger.cn-4f9b3f64f5.agent.json`).
- **FACT (A).** The OpenAtom Foundation released the OpenAtom Model License v1.0 on 25 Sep 2024 at its ecosystem conference, as a bilingual, foundation-stewarded licence for model parameters and weights; it also released an OpenAtom Open Hardware License v1.0 on 20 Dec 2024. Source: [openatom.cn](https://www.openatom.cn/law/licence) (archived `sources/archive/www.openatom.cn-cc1d39da9b.agent.html`).
- **FACT (B).** The OpenAtom Model License v1.0 grants a perpetual, worldwide, royalty-free licence over model parameters (weights, biases, checkpoints, optimizer state) and their derivatives, with no field-of-use restrictions beyond a ban on unlawful uses; for hosted services the copy-of-licence and change-notice conditions do not apply; the Chinese text prevails where Chinese law (incl. HK, Macao, Taiwan) applies. ScanCode classifies it as permissive. Source: [scancode-licensedb.aboutcode.org](https://scancode-licensedb.aboutcode.org/openatom-model-1.0.html) (archived `sources/archive/scancode-licensedb.aboutcode.org-377ee94288.agent.html`).
- **Not found.** Searched (WebSearch ZH/EN, KAIYUANSHE GitHub org, kaisource.org) for a 2026 China Open Source Annual Report or its call for contributions: none found as of 2 Dec 2026; the newest repo is 2025-China-Open-Source-Report (created 13 Apr 2026, last push 20 Sep 2026). The 2025 report was reported released on 22 Jun 2026 (search snippet, not fetched).
- **Not found.** Searched for new X-lab/OpenDigger publications in 2026 (WebSearch 'X-lab OpenDigger OpenRank 2026 报告'): no new X-lab report found beyond the COSR 2025 data chapter; overview meta unchanged since 8 Oct 2026.
- **Not found.** 18.9 inclusion criteria for the OpenShare China scope and country attribution of 'influence': no published methodology found on kaisource.org, the KAIYUANSHE GitHub org or selfoss meta.json (leaderboard meta lists scopes and group types only). Still needs a direct question to KAIYUANSHE/X-lab.
- **Not found.** 18.10 conflicts C1-C5: not addressed in this run (no new primary found); KAIYUANSHE FY2023-FY2025 finances: kaisource.org annual-reports page and kysreports page show no reports (fetched 2 Dec 2026; page content loads client-side and the repo page code has an empty list).
- **Not found.** COSCon'26 official wrap-up (attendance, track list, international speakers) from KAIYUANSHE itself: not found; kaisource.org/events/coscon shows no events (client-side loading) and the content snapshot ends 7 Oct 2026. Only media reports (caiwennews, tidenews) available.

## Changelog
- 2026-12-07: review queue: OpenShare developer figures split by window (§1); FY2022 finances published, with arithmetic gaps (§2, 18.4); KaiSource identity, board liaison portfolios, UN Open Source Week, 2022 partner list (§4); China scope change and Huawei share 2b (§6); 18.8 re-run note (Oct file republished); OpenAtom Model License traced (§7.3). Deferred: AI Act Art. 53(2) reading of the licence (needs the archived AI Act text and GPAI guidelines).
- 26 Nov 2026: 18.1, 18.6, 18.7 and chronicles read in full (§7): 1,348 verbatim-checked claims; conflicts C1–C5 opened; Blue Paper re-attributed to Datawhale.
- 26 Nov 2026: 18.5 done (COSCon 2016 slogan, A); 18.4 negative result (finances unpublished); KAIYUANSHE wiki (memory-fragments) and RFC repos mirrored; international liaison group described in §4.
- 26 Nov 2026: 18.2 and 18.3 first pass (§6): EU27/China/US shares, China in the global top 300 (2015–2025), foundations, cross-match with the external report.
- 25 Nov 2026: OpenShare/OpenDigger dump complete. 3,409 files (181 MB) with SHA-256 in [`data/external/kaiyuanshe/openshare-manifest.tsv`](../data/external/kaiyuanshe/openshare-manifest.tsv): 3,384 leaderboard files (9 scopes × 4 group types, years 2015–2026, months 2020-01–2026-10) plus overview and geo files. The 36 404s are month 2026-11, not yet published.
- 25 Nov 2026: corpus archived (24 repositories, live site, OpenShare/OpenDigger JSON); inventory and roadmap written.
