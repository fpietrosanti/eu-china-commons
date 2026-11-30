# Chapter — How Europe and China fund open source

*Version 1.0, 3 November 2026. Closes research branches R12–R15 (docs/RESEARCH-REGISTER.md) for this round. Later rounds produce new versions of this chapter; changes are listed at the end.*

> **Open-source research from public sources, not official statistics.** Incomplete and correctable. Absence of data means *we found nothing*, not that nothing exists. Contribute: GitHub issues (label `funding-data`) or contact@eu-china-commons.eu.

Labels: **[F]** fact (sourced, evidence A/B) · **[C]** commitment (announced, not shown as spent) · **[I]** inference · **[P]** proposal.

## 1. What we measured
| Component | Records | Source file |
|---|---|---|
| Public money, open-source-specific only | EU 24, CN 21 (+ excluded generic schemes logged) | data/funding/, docs/FUNDING-COMPARISON.md |
| Private corporate money via foundations | EU 23 (Eclipse, FSFE, KDE, TDF…), CN OpenAtom 2020–23 | same, §1a |
| Modalities (who decides, instruments, strings) | qualitative fields on all records | docs/FUNDING-MODALITIES.md |
| Funding of individual projects | 34 projects (18 CN-origin, 16 EU) | docs/PROJECT-FUNDING.md, data/project-funding.json |

Amounts in EUR at ECB annual average rates. Depth reached: centres 2–3, peripheries 1–2 (docs/RESEARCH-DEPTH.md).

## 2. Findings

### 2.1 Amounts
1. **[F]** Documented EU public open-source money that can be summed: €11.5M (2023), €36M (2024), €19M (2025) — Germany and France only. On top, multi-year EU envelopes **[C]**: DARE up to €120M, NGI Zero ≈€65.5M (2018–27), OpenEuroLLM €20.6M, Chips JU RISC-V €60M.
2. **[F]** No Chinese public open-source amount could be summed: China publishes **per-project caps and rates**, not budgets or disbursements (largest caps: Wuhan East Lake ¥30M, Shanghai ¥20M, Shenzhen ¥10M). **[F]** No central-government open-source budget line was found.
3. **[F]** OpenAtom, China's national open-source foundation, filed ¥270M of income 2020–23 (≈€9–10M/yr in donations), 100% domestic, Huawei 37% (2023), plus ¥20.7M of government subsidy in 2023. **[I]** The widely cited "¥600M+ since 2020" (Xinhua) is not supported by the filings.
4. **[F]** European private corporate money is fragmented and small where it can be isolated (FSFE + KDE ≈€0.1–0.2M/yr); Eclipse Foundation (Belgium) has €9.4–15.4M revenue (2022–25) but does not separate member fees from public grants. **[I]** With Eclipse as an upper bound, European foundation money is of the same order as OpenAtom.

### 2.2 Modalities
5. **[F]/[I]** **China pays for adoption; Europe pays for creation and maintenance.** Chinese instruments are local adoption subsidies (Shenzhen 15% of investment + 5% for OpenHarmony-adapted RISC-V), prize-style grants paid after deployment, per-device rates. European instruments are competitive grants for new strategic tech (RISC-V, LLMs), small grants via intermediaries (NLnet), and — uniquely in Germany — a standing maintenance fund (Sovereign Tech Fund: curl €195k, OpenSSL €406k, KDE €1.29M).
6. **[F]** **Chinese money is tied to named national stacks** (OpenHarmony, openEuler, RISC-V, OpenAtom-hosted projects) and local registration; **European money is stack-neutral** and conditioned on open licences and co-funding. **[I]** In practice Chinese instruments exclude foreign firms; European ones do not exclude anyone by nationality.
7. **[F]** **Who decides:** in China local industry bureaus and development zones (the centre acts through OpenAtom, under MIIT supervision); in Europe the Commission's programmes and a few national agencies. The EU periphery (member states) is mostly absent: 23 of 27 show no dedicated money in our search **[I: light search, not conclusive]**.

### 2.3 Projects
8. **[F]/[I]** **Chinese flagships depend on one company each** (Huawei for OpenHarmony/openEuler; Alibaba, Baidu, Tencent, Ant, PingCAP, High-Flyer…), with the top funder close to 100%; Chinese-origin projects at Apache keep the founding company as payer. **European projects have more diverse, multinational funders** and are paid mostly by subscriptions or dual licensing (Nextcloud, Qt, SUSE, Element), with grants and donations for maintenance (curl, GnuPG, KDE, OpenSSL).
9. **[F]** Individual donations are almost absent in China (Ant Design ≈US$18k all-time on Open Collective; KubeSphere 0) versus e.g. curl ≈US$91k/yr.
10. **[F]** Governments as **paying customers** of open-source vendors are a European channel (BSI VS-Desktop for GnuPG, BwMessenger/Tchap for Element, openDesk); the closest Chinese equivalent is 信创 procurement of commercial openEuler distributions, which buys the proprietary product layer, not the commons. **[F]** Part of OpenAtom's project money flows back to the main donor (¥6.49M of ¥25.8M OpenHarmony spending to Huawei Cloud, 2023).

### 2.4 Transparency
11. **[F]** The transparency gap is the largest asymmetry found: European budgets and grants are published per project; Chinese support is visible as rules and ceilings, and award notices are scattered across local portals. **[I]** Any headline "China spends X vs Europe Y" is today unfounded in both directions.

## 3. Limits of this round
- Peripheries under-researched: EU national budgets not read; Chinese provincial portals not swept one by one; Chinese award notices (拟资助名单) not collected.
- Contributor-employer shares mostly inferred (B/C); OpenDigger affiliation data pulled for one project only.
- OCR-derived OpenAtom figures to be re-read on page images; several European figures (SCS, GnuPG STF, Matrix.org) to confirm.
- Exchange rates: annual averages; multi-year envelopes converted at start year.

## 4. Implications for EU–China cooperation **[P]**
1. **Complementarity is real and measurable:** China funds adoption at scale, Europe funds maintenance and creation. A shared agenda on **maintenance of common upstreams** (projects both sides depend on: Linux, OpenSSL, curl, RISC-V toolchains, Apache projects of Chinese origin) is non-competitive and verifiable.
2. **Transparency as the first cooperation deliverable:** a common, open template for reporting public open-source funding (amount, instrument, project, disbursement) — the schema used here could be the starting point.
3. **Diversify funding of Chinese-origin global projects:** single-company dependence is a resilience risk for everyone using them; European maintenance funds and foundations could co-fund under open governance.
4. **Screen, don't exclude:** OpenAtom is a state-supervised, single-country-funded vehicle; engagement should go through neutral foundations (Eclipse, Apache, OpenChain) with economic-security screening, as already practised in Oniro and Catena-X.

## 5. Next rounds (re-run recipes in RESEARCH-REGISTER R12–R15)
Chinese award notices (Shenzhen, Shanghai, Wuhan, Hangzhou, Guangdong); national budgets of the 10 largest EU economies; Eclipse Belgian statutory accounts; OpenDigger affiliation for openEuler, OpenHarmony, MindSpore, PaddlePaddle; OpenAtom 2024–25 filings when published.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-11-30
- **FACT (A).** On 9 November 2026 the Sovereign Tech Agency opened a public survey to identify critical open-source technologies as the first step of the EU Sovereign Tech Fund pilot, led by the Agency as part of the Digital Commons EDIC; the timeline foresees selecting a small cohort of projects for investment from spring 2027 and reporting results from end 2027. Source: [sovereign.tech](https://www.sovereign.tech/news/survey-for-the-eu-sovereign-tech-fund-pilot) (archived `sources/archive/www.sovereign.tech-1ac73567fa.agent.html`).
- **FACT (A).** The EU Sovereign Tech Fund pilot (programme page, November 2026) is co-funded by the EU and the Sovereign Tech Agency under the Digital Europe Programme EDCOM initiative (consortium: Digital Commons EDIC, Sovereign Tech Agency, ZenDiS, DINUM, MinBZK); no budget figure is published on the page. Source: [sovereign.tech](https://www.sovereign.tech/programs/eu-sovereign-tech-fund) (archived `sources/archive/www.sovereign.tech-4a3025c1fa.agent.html`).
- **FACT (A).** The EU Sovereign Tech Fund pilot states that project selection depends on importance to EU economies and governments, not on where maintainers and contributors are based (programme page, November 2026). Source: [sovereign.tech](https://www.sovereign.tech/programs/eu-sovereign-tech-fund) (archived `sources/archive/www.sovereign.tech-4a3025c1fa.agent.html`).
- **FACT (A).** On 13 October 2026, marking five years since its feasibility study, the Sovereign Tech Agency reported more than 110 investments and over €60 million deployed across five programmes (Fund, Resilience, Fellowship, Challenge, Standards). This is a self-reported cumulative figure, not an audited disbursement. Source: [sovereign.tech](https://www.sovereign.tech/news/celebrating-five-years) (archived `sources/archive/www.sovereign.tech-fa5511d5ce.agent.html`).
- **FACT (A).** NLnet states that all grant programmes in Open Internet Stack (OIS) and NGI Zero require a European dimension: at least 60% of the funds must go to people from Horizon Europe-eligible countries. China does not appear in the eligible-country list on the page (fetched 30 Nov 2026). Source: [nlnet.nl](https://nlnet.nl/OIS/european-dimension/) (archived `sources/archive/nlnet.nl-49212562f5.agent.html`).
- **FACT (A).** NLnet reopened open calls on 3 November 2026 (deadline 3 January 2027) under the Open Internet Stack themes Restack and CodeSupply. CodeSupply reserves €400,000 for open calls, with grants of €5,000–50,000 for software-supply-chain metadata work. Source: [nlnet.nl](https://nlnet.nl/codesupply/) (archived `sources/archive/nlnet.nl-a906df635c.agent.html`).
- **FACT (A).** On 15 October 2026 NLnet announced 47 grants from the twelfth (April 2026) NGI Zero Commons Fund call. On 25 November 2026 it announced the final six NGI Fediversity grants, bringing that fund to 20 projects. Source: [nlnet.nl](https://nlnet.nl/news/2026/20261015-47-new-projects.html) (archived `sources/archive/nlnet.nl-15ee80522c.agent.html`).
- **FACT (A).** OpenAtom Foundation 2025 special audit report (published on its disclosure page, file dated 19 Aug 2026): donation income in 2025 was ¥128.84M from 108 companies, all from domestic legal persons. The largest single donor was 花瓣云科技有限公司 (¥18.95M), followed by Huawei Technologies (¥8M). Source: [file.oafimg.cn](https://file.oafimg.cn/official/2026/08/19/13069e22-ca4e-4120-8e78-d81cd0eacdbb.pdf) (archived `sources/archive/file.oafimg.cn-2461bb4e6b.pdf`).
- **FACT (A).** OpenAtom Foundation 2024 audited accounts (CAC京审字[2025]0015号) report donation income of ¥115.75M in 2024 (2023 comparative: ¥75.50M), with no government-subsidy income in 2024 (2023: ¥20.7M). Source: [file.oafimg.cn](https://file.oafimg.cn/official/5e9011ae81bb57221dfe39a7a1296468.pdf) (archived `sources/archive/file.oafimg.cn-13c6d08a94.agent.pdf`).
- **FACT (A).** OpenAtom Foundation 2025 audited accounts report ¥4.88M of government subsidies: ¥1.88M for its ecosystem conference and ¥3.0M for the OpenAtom open-source competition automotive-software track. Total 2025 income was ¥145.69M. Source: [file.oafimg.cn](https://file.oafimg.cn/official/2026/08/19/c2f925c5-6e0a-4d07-a60b-a90370c7cc7c.pdf) (archived `sources/archive/file.oafimg.cn-c098e2ca35.agent.pdf`).
- **FACT (A).** OpenAtom Foundation 2025 special audit report lists large payments of ¥8.62M (openEuler) and ¥18.65M (OpenHarmony) to 北京中软国际信息技术有限公司 for Huawei Cloud fees covering Dec 2024–Nov 2025, about ¥27.3M in total. Source: [file.oafimg.cn](https://file.oafimg.cn/official/2026/08/19/13069e22-ca4e-4120-8e78-d81cd0eacdbb.pdf) (archived `sources/archive/file.oafimg.cn-2461bb4e6b.pdf`).
- **FACT (B).** On 12 November 2026 the Sovereign Tech Agency and iconomy launched the report From Maintenance to Market, with case studies on Python, PURL, Node.js/OpenJS, OpenStreetMap and FFmpeg. In its non-representative SME survey, 62% of German and 75% of French respondents said their product would not exist without open source. Source: [sovereign.tech](https://www.sovereign.tech/news/value-of-public-investment-in-open-source-for-the-european-tech-industry) (archived `sources/archive/www.sovereign.tech-17865253d2.agent.html`).
- **Not found.** Searched for the award list (拟支持/入库名单) of the Guangdong 2026 AI and robotics open-source community/centre fund (WebSearch zh, "广东省工业和信息化厅 … 开源 拟支持项目 公示"). Only the call notices (粤工信信软函〔2025〕29号 and 32号) were found; no award list or disbursement.
- **Not found.** Searched for a budget for the Commission's Open Source Maintenance Instrument (COM(2026) 503) and for the EU Sovereign Tech Fund pilot (WebSearch en; sovereign.tech programme and news pages). No amount was found; both remain commitments without figures.
- **Not found.** Searched for new Chinese central (MIIT) open-source funding measures in Oct–Nov 2026 and for Shanghai 2026 open-source award lists (WebSearch zh). Found only OSCAR 2026 conference coverage (10–11 Nov, already archived) and non-open-source Shanghai special funds; no new central budget line and no Shanghai 拟支持名单 found.
- **Not found.** Searched for new Sovereign Tech Fund individual investments announced in Oct–Nov 2026 (sovereign.tech news index, WebSearch). None found; recent items are the five-year anniversary, the Resilience relaunch, the EU-STF pilot survey and the iconomy report.

## Changelog
- v1.0 (3 Nov 2026): first closure of the funding chapter.
