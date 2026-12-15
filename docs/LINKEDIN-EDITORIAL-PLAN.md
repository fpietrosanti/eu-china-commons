# LinkedIn editorial plan, January to June 2027

*Ticket #5. Draft of 15 December 2026 for Fabio's decision. Nothing has been posted and LinkedIn has not been used. The structured calendar is in [`data/outreach/linkedin-plan.tsv`](../data/outreach/linkedin-plan.tsv); the empty posting log is [`data/outreach/linkedin-posts.tsv`](../data/outreach/linkedin-posts.tsv). Texts are licensed CC BY 4.0.*

## 0. Brief and rules that every post follows

Fabio's brief (15 Dec 2026): at least one post a week on the project's LinkedIn page, in EN and ZH, telling what we found in a very positive way. Every post:

1. presents a European initiative or one from a named EU member state (open source);
2. presents a Chinese one;
3. carries the perspective that this cooperation should be strengthened by policy;
4. ends with the signature line **Fabio Pietrosanti, Associazione Hermes**.

Guard rails we apply so that "positive" does not become "inflated":

- **Named initiatives come only from `data/catalogue-verified.json`**, and only records with evidence level **A, A-v or B** (42 of the 65 records). Records without a level (19) or at level C (4) are not used, even when their status says "verified". Chapters supply the numbers and context. An organisation that appears only in a chapter (for example KAIYUANSHE, CAAM, Eclipse Foundation) is named as a *source*, not as the featured initiative.
- **Every number and claim comes from the repository at level A or B** and links to a chapter or catalogue entry. The tsv gives the id of both initiatives and the chapter. Where a figure is self-reported, the post says so ("reports", "describes itself"). Targets and budgets are called targets and commitments, never results.
- **Policy lines are labelled "our proposal"** (or "our inference") because they are ours; two instruments (an open-source line in a dialogue work plan; foundation-hosted joint projects) are adapted from the ASEAN chapter, where they are rated adaptable (A).
- No claim that any institution endorses us. No superlatives beyond a source's own words, attributed ("describes itself as"). Neutral on politics on both sides; no characterisation of either side. We leave out the Russia material in the CN-ASEAN-RUSSIA chapter entirely.
- LinkedIn is not reachable from mainland China. The ZH posts therefore target Chinese-speaking professionals abroad, and are written so they can be reused unchanged on the WeChat Official Account and Moments (see `docs/OPERATIONS.md` section 4).

**Corrections to the brief's assumptions, for Fabio.** (a) `catalogue-verified.json` has 65 records, but only 49 have status "verified"; 42 have evidence A, A-v or B. (b) The Chinese-language names in the ZH drafts are taken only from the catalogue and chapters; where the repository has no Chinese name (for example openEuler, OpenHarmony, Qwen, CAAM), the Latin name is kept. (c) Site links point to the pages that `tools/build_site.js` generates (`/catalogue/<id>/`, `/research/<slug>/`); `build_site.js` has uncommitted changes, so check each link after the next build.

## 1. Calendar: 26 weeks

Weeks start on Monday. Post time: Tuesday to Thursday morning CET is usual for professional audiences, but the plan keeps one fixed slot per week (Monday 09:00 CET for EN, same day 20:00 CET for ZH, which is early morning in China and evening for the Chinese diaspora in Europe); test and adjust after week 8.

**Scenario A: first post on Monday 4 January 2027** (weeks 1 to 26; week 26 is 28 June 2027).
**Scenario B: first post on Monday 21 December 2026.** Add **week 0**, the year-end post (draft in section 2). There is no post in the week of 28 December. From 4 January the calendar is the same as A, so B has 27 posts.

Calendar notes: Easter Monday is 5 April 2027 (week 14: post Tuesday 6 April). Chinese New Year falls on 6 February 2027: hold the ZH posts of weeks 5 and 6 until the holiday week has passed, or post them with a neutral greeting. Check both dates when scheduling. Initiatives recur in some later weeks with a new angle, because the catalogue has 42 usable records for 27 posts; weeks 9 to 26 are outlines to be turned into drafts two weeks ahead.

Legend: EU and CN columns give name (catalogue id, evidence level); source URLs and chapter links are in the tsv.

| Wk | Date | Theme | EU / member-state initiative | Chinese initiative | Policy angle (one line) | Format | Call to action | Hashtags EN | Hashtags ZH |
|---|---|---|---|---|---|---|---|---|---|
| 0 (B only) | 21 Dec 2026 | Year-end: what we catalogued in 2026 and why cooperation on open source deserves a standing place in policy dialogue | openDesk (ZenDiS, Germany) (`eu-opendesk`, A; DE) | OpenAtom Foundation (开放原子开源基金会) (`cn-openatom`, A (self-described claims attributed)) | Give open source a standing item in the existing EU-China digital dialogues (our proposal; instrument adapted from the ASEAN-China work plan). | Text + logo card | Review a catalogue record or join as a reviewer; write to contact@eu-china-commons.eu | #OpenSource #DigitalCommons #EUChina #OpenDesk #OpenAtom | #开源 #数字公地 #中欧合作 #开放原子 |
| 1 | 04 Jan 2027 | Public money, public code: administrations that build on open source | Schleswig-Holstein migration to LibreOffice and open source (Germany) (`eu-schleswig-holstein`, A; DE) | Fujian provincial e-government cloud: openEuler as default OS (`cn-fujian-egov-cloud-openeuler`, A) | Comparable public rules for publishing and reusing government software, and reciprocal exchanges between public-sector open-source offices (our proposal). | Text + image (two-column card) | Open the two catalogue records and tell us what we missed | #OpenSource #PublicSector #LibreOffice #openEuler #EUChina | #开源 #电子政务 #LibreOffice #openEuler #中欧合作 |
| 2 | 11 Jan 2027 | Government apps on open foundations: Matrix in France, OpenHarmony scenarios in Wuhan | Tchap (Matrix), France (`eu-tchap`, A; FR) | Wuhan OpenHarmony ecosystem plan with public-funds clause (2026) (`cn-wuhan-openharmony-plan`, A) | Fund interoperability tests and shared technical documentation so open-protocol public services on both sides can compare results (our proposal). | Text | Tell us about other public-service apps on open platforms | #OpenSource #GovTech #Matrix #OpenHarmony #EUChina | #开源 #数字政府 #Matrix #OpenHarmony #中欧合作 |
| 3 | 18 Jan 2027 | Contribution runs both ways: a measurable baseline (EU->CN 21,241; CN->EU 11,760 pushes and PRs in 2025) | Eclipse Oniro (OpenHarmony-based, vendor-neutral) (`eu-eclipse-oniro`, A (project); B for H1 2026 outputs (Eclipse blog); EU (Eclipse Foundation, Brussels)) | OpenHarmony (OpenAtom) (`cn-openharmony`, B) | Add cross-border contribution indicators, in both directions, to the annual monitoring of the EU Open Source Strategy (COM(2026) 503) (our proposal). | Chart from our data (two bars) + text | Read the chapter and suggest better indicators | #OpenSource #OpenData #GitHub #EUChina #DigitalCommons | #开源 #开放数据 #GitHub #中欧合作 #数字公地 |
| 4 | 25 Jan 2027 | Data spaces: Catena-X meets CAAM and VDA in an automotive trusted data space | Eclipse Tractus-X / Catena-X (automotive data space) (`eu-tractusx-catenax`, A; DE-led (BMW, Mercedes-Benz, VW among hosts)) | Chinese side of the China-Europe automotive trusted data space (CAAM, 25 Chinese companies in the pilot) (`xx-catenax-caam-trusted-data-space`, A) | Support industry-led interoperability pilots on data-space standards and keep them open to both sides' companies (our proposal). | Text + timeline card (Apr 2025, 17 Jul 2025, 22 Jul 2026, 3 Aug 2026) | Industry readers: tell us which use cases come after the battery passport | #DataSpaces #Automotive #CatenaX #OpenSource #EUChina | #数据空间 #汽车 #CatenaX #开源 #中欧合作 |
| 5 | 01 Feb 2027 | Open-source licences in court: Chinese and European judges reach compatible answers | Developers Italia: art. 69 CAD reuse and publiccode.yml (Italy) (`eu-developers-italia`, B; IT) | openEuler (OpenAtom), MulanPSL2 licence (`cn-openeuler`, A) | Support mutual understanding of open-source licence case law: translated summaries and legal exchanges between courts, bar and community (our proposal). | Text + table card (3 matching holdings) | Lawyers and maintainers: review the case table | #OpenSource #GPL #Copyleft #LegalTech #EUChina | #开源 #GPL #著作权 #开源合规 #中欧合作 |
| 6 | 08 Feb 2027 | Software bills of materials: EU CRA (from 11 Dec 2027) and China's 2026 SBOM standards can speak to each other | Sovereign Cloud Stack (SCS) (`eu-scs`, A; EU (community; certified providers incl. Germany)) | OpenAnolis / Anolis OS (OpenChain ISO/IEC 5230 and 18974 conformance) (`cn-openanolis`, B) | Work towards mutual recognition of SBOM data fields and identifiers (e.g. PURL) between the CRA and Chinese standards; this is our inference and proposal. | Carousel (4 slides: EU duty, CN texts, common fields, next step) | Standards people: tell us which field mappings you already use | #SBOM #CyberResilienceAct #OpenSource #SupplyChain #EUChina | #SBOM #软件物料清单 #网络弹性法案 #开源 #中欧合作 |
| 7 | 15 Feb 2027 | Funding open source: different instruments, comparable data | IPCEI-CIS (Next Generation Cloud Infrastructure and Services) (`eu-ipcei-cis`, A; 7 member states (FR, DE, HU, IT, NL, PL, ES)) | Shenzhen subsidy for industrial adoption of OpenHarmony and OpenHarmony-adapted RISC-V (`cn-shenzhen-openharmony-industrial-subsidy`, A) | Publish open-source funding in a comparable open format on both sides, and consider co-funding in neutral foundations (our proposal). | Text + instrument-type card (no totals compared) | Funders: send us instruments we have not listed | #OpenSource #PublicFunding #IPCEI #OpenHarmony #EUChina | #开源 #公共资金 #IPCEI #OpenHarmony #中欧合作 |
| 8 | 22 Feb 2027 | Open-weight AI that speaks each other's languages: EuroLLM and Qwen | EuroLLM (open-weight multilingual model) (`eu-eurollm`, A; PT/FR/NL/UK consortium, EU-funded) | Qwen open-weight LLMs (Alibaba) (`cn-qwen`, A (COSR25 download shares A, our check)) | Transparent, shared evaluation of open-weight models, including multilingual EU-Chinese benchmarks (instrument from the ASEAN chapter, adapted; our proposal). | Text + licence card (Apache-2.0 both sides) | Researchers: join the model-evaluation discussion on GitHub | #OpenSourceAI #LLM #Multilingual #EuroLLM #Qwen | #开源AI #大模型 #多语言 #EuroLLM #Qwen |
| 9 | 01 Mar 2027 | RISC-V: open processors from Barcelona to Beijing | DARE: Digital Autonomy with RISC-V in Europe (EuroHPC) (`eu-dare-riscv`, A; ES-coordinated (BSC), 13 countries) | XiangShan RISC-V CPU (ICT-CAS / BOSC) (`cn-xiangshan`, A) | Reciprocal participation of researchers in open hardware working groups hosted by neutral bodies (our proposal). | Text | Hardware people: point us to joint RISC-V work | #RISCV #OpenHardware #HPC #EUChina #OpenSource | #RISCV #开源硬件 #高性能计算 #中欧合作 #开源 |
| 10 | 08 Mar 2027 | Open-weight models and open licences: OpenEuroLLM and DeepSeek | OpenEuroLLM (`eu-openeurollm`, A; EU (Digital Europe Programme)) | DeepSeek open-weight LLMs (MIT) (`cn-deepseek`, A) | Shared, published evaluation protocols and open compute access for open research (our proposal). | Text + licence card | Share evaluation protocols you trust | #OpenSourceAI #LLM #OpenWeights #EUChina #Research | #开源AI #大模型 #开放权重 #中欧合作 #研究 |
| 11 | 15 Mar 2027 | Where public code lives: government forges and Chinese code platforms | code.overheid.nl (Netherlands) (`eu-nl-code-overheid`, A; NL) | openEuler (OpenAtom), moved from Gitee to AtomGit (`cn-openeuler`, A) | Keep code platforms interoperable: mirrors and federation so contributors can work across platforms and borders (our proposal). | Text | Maintainers: where do you host and mirror? | #OpenSource #Forgejo #CodeHosting #EUChina #GovTech | #开源 #代码托管 #AtomGit #中欧合作 #数字政府 |
| 12 | 22 Mar 2027 | Costs in the open: La Suite numerique and a municipal price list | La Suite numerique (DINUM): Docs, Visio (`eu-lasuite`, A-v (figures flagged); FR) | Jinan e-government cloud price list includes open-source OS (`cn-jinan-egov-cloud-openeuler`, A) | Publish adoption costs and savings with their method, so administrations can compare (our proposal). | Text + one-number card (28.26 vs 60.56 yuan per set-month) | Share cost studies of open-source adoption | #OpenSource #PublicProcurement #Cloud #EUChina | #开源 #政府采购 #政务云 #中欧合作 |
| 13 | 29 Mar 2027 | Cities as laboratories: Decidim in Barcelona, openEuler on Yancheng's government cloud | Decidim (Barcelona) (`eu-decidim`, A; ES-Catalonia) | Yancheng (Jiangsu) e-government cloud offers openEuler (`cn-yancheng-egov-cloud-openeuler`, A) | City-to-city exchanges on open-source practice, as a low-risk first step (our proposal). | Text | Cities: tell us your open-source programme | #OpenSource #SmartCities #CivicTech #EUChina | #开源 #智慧城市 #公民科技 #中欧合作 |
| 14 | 05 Apr 2027 | The sovereign workplace: openDesk and a municipal platform specifying openEuler (Easter Monday 5 Apr: post Tuesday 6 Apr) | openDesk (ZenDiS, Germany) (`eu-opendesk`, A; DE) | Shijiazhuang market-supervision platform phase II specifies openEuler 22.03 LTS (`cn-shijiazhuang-market-supervision-openeuler`, A) | Reciprocal OSPO and training exchanges (instrument from the ASEAN chapter, adapted). | Text | OSPO staff: join an exchange call | #OpenSource #OSPO #PublicSector #EUChina | #开源 #开源办公室 #公共部门 #中欧合作 |
| 15 | 12 Apr 2027 | Software-defined vehicles: Eclipse SDV and EasyXMen | Eclipse SDV and S-CORE (`eu-eclipse-sdv`, A; EU (Eclipse Foundation)) | EasyXMen (开源小满), open-source automotive basic software (CETC) (`cn-easyxmen-automotive`, A) | Prefer foundation-hosted joint projects to state-launched alliances (instrument from the ASEAN chapter, adapted). | Text + diagram card | Automotive engineers: where could the stacks meet? | #SDV #Automotive #OpenSource #EUChina | #软件定义汽车 #汽车 #开源 #中欧合作 |
| 16 | 19 Apr 2027 | Ambition in the open: Gaia-X governance and Guangzhou's 2026-2028 plan | Gaia-X (data and cloud federation) (`eu-gaia-x`, B; EU (AISBL, Brussels)) | Guangzhou Harmony Smart City Action Plan 2026-2028 (`cn-guangzhou-harmony-plan-2026`, A) | Report targets and results side by side so plans can be learned from (our proposal). | Text | Tell us where results are published | #OpenSource #DataSpaces #SmartCity #EUChina | #开源 #数据空间 #智慧城市 #中欧合作 |
| 17 | 26 Apr 2027 | Communities and skills: RISE and Shenzhen's native-app programme | RISE Project (RISC-V software ecosystem) (`eu-rise-riscv`, B; LF project, global) | Shenzhen 2024 action plan for OpenHarmony native apps (`cn-shenzhen-openharmony-2024`, A) | Joint training and student exchanges on open-source practice (our proposal). | Text | Educators: share open-source curricula | #OpenSource #Skills #RISCV #EUChina | #开源 #人才培养 #RISCV #中欧合作 |
| 18 | 03 May 2027 | Cooperation mechanisms elsewhere: what the ASEAN-China work plan teaches | Eclipse Oniro (`eu-eclipse-oniro`, A; EU (Eclipse Foundation)) | OpenAtom Foundation (开放原子开源基金会) (`cn-openatom`, A) | The ASEAN-China 2026 work plan lists open source as a focus; the ASEAN-EU 2026 plan does not. An open-source line in EU digital dialogues is an adaptable instrument (A; our proposal). | Carousel (3 adaptable instruments) | Policy readers: read the mechanism inventory | #DigitalDiplomacy #OpenSource #ASEAN #EUChina | #数字外交 #开源 #东盟 #中欧合作 |
| 19 | 10 May 2027 | Measuring in the open: the China Open Source Annual Report and Developers Italia | Developers Italia (publiccode.yml catalogue) (`eu-developers-italia`, B; IT) | OpenHarmony (OpenRank 60,089 in 2025, COSR25) (`cn-openharmony`, B (COSR25 figure A)) | Open, reusable data on both sides, with shared definitions (our proposal). | Text + chart (OpenRank top projects) | Data people: help recompute OpenRank figures | #OpenData #OpenSource #Research #EUChina | #开放数据 #开源 #研究 #中欧合作 |
| 20 | 17 May 2027 | AI building blocks: EuroLLM and PaddlePaddle | EuroLLM (`eu-eurollm`, A; EU consortium) | PaddlePaddle deep-learning framework (`cn-paddlepaddle`, A) | Support open frameworks and models as shared research infrastructure (our proposal). | Text | Researchers: tell us your shared tooling | #OpenSourceAI #DeepLearning #Research #EUChina | #开源AI #深度学习 #科研 #中欧合作 |
| 21 | 24 May 2027 | Neutral foundations as meeting places | RISE Project (`eu-rise-riscv`, B; LF project) | OpenAtom Foundation (开放原子开源基金会) (`cn-openatom`, A) | Encourage projects co-hosted by EU and Chinese organisations in neutral foundations; count them (indicator I5; our proposal). | Text | Tell us about co-hosted projects | #OpenSource #Foundations #Governance #EUChina | #开源 #基金会 #开源治理 #中欧合作 |
| 22 | 31 May 2027 | Linux kernel: both sides contribute | RISE Project (`eu-rise-riscv`, B; LF project) | openEuler (OpenAtom) (`cn-openeuler`, A) | Track kernel contributions per release as an open indicator (I6; our proposal). | Chart (LWN shares, four releases, with caveats) | Kernel developers: check our sums | #Linux #OpenSource #Kernel #EUChina | #Linux #内核 #开源 #中欧合作 |
| 23 | 07 Jun 2027 | Seven indicators for cooperation: quarterly update | Eclipse Oniro (`eu-eclipse-oniro`, A; EU) | OpenHarmony (`cn-openharmony`, B) | Adopt a small shared indicator set in the annual review (our proposal). | Chart + table (refresh data before posting) | Comment on the indicator list | #OpenSource #Indicators #EUChina #DigitalCommons | #开源 #指标 #中欧合作 #数字公地 |
| 24 | 14 Jun 2027 | Open participation: Decidim's model and OpenAtom's community | Decidim (Barcelona) (`eu-decidim`, A; ES-Catalonia) | OpenAtom Foundation (开放原子开源基金会) (`cn-openatom`, A) | Open participation channels for citizens and developers in digital policy (our proposal). | Text | Join as reviewer or translator | #OpenSource #CivicTech #Community #EUChina | #开源 #公民科技 #开源社区 #中欧合作 |
| 25 | 21 Jun 2027 | A playbook for a first joint step | code.overheid.nl (NL OSPO programme) (`eu-nl-code-overheid`, A; NL) | OpenAnolis / Anolis OS (OpenChain conformance) (`cn-openanolis`, B) | Three steps: a work-plan line, a technical expert group, a foundation-hosted pilot (A for the instruments; our proposal). | Carousel | Ask us for the one-page playbook | #OpenSource #Policy #OSPO #EUChina | #开源 #政策 #开源办公室 #中欧合作 |
| 26 | 28 Jun 2027 | Six months on: where the first two initiatives stand (update data before posting) | Schleswig-Holstein migration to LibreOffice and open source (Germany) (`eu-schleswig-holstein`, A; DE) | Fujian provincial e-government cloud: openEuler as default OS (`cn-fujian-egov-cloud-openeuler`, A) | Make the exchange permanent: annual open review of EU and Chinese public-sector open-source results (our proposal). | Link to report + text | Read the report; send corrections | #OpenSource #PublicSector #EUChina #DigitalCommons | #开源 #公共部门 #中欧合作 #数字公地 |

Format rotation: text posts most weeks; a data chart in weeks 3, 19, 22 and 23; a carousel in weeks 6, 18 and 25; a direct link to the report in week 26 (and as the closing line of week 0 in scenario B).

**Chart for week 3 (from our data).** Two bars, 2025: EU to China-owned repositories 21,241; China to EU-owned repositories 11,760 (pushes and pull requests; GitHub Innovation Graph, evidence A; our sums; IP-based). Title it "Contribution in both directions", label the source and the VPN caveat on the chart, and do not add the US bars: the aim is to show a baseline we can grow, not a comparison against a third party. Data and method: `docs/CONTRIBUTION-FLOWS.md` sections 1 and 3 (indicator I7).

## 2. Full drafts, weeks 0 to 8

Each EN text is at most 1,300 characters including link, signature and hashtags (counts below). Each ZH text carries the same content in natural Chinese and is marked **needs native review**. Links carry a short UTM tag so that clicks to the site can be counted.  Before posting, re-open each source once and tick the claim list.

### Week 0, 21 Dec 2026 (scenario B only: 21 Dec 2026): Year-end: what we catalogued in 2026 and why cooperation on open source deserves a standing place in policy dialogue

EU: openDesk (ZenDiS, Germany) (`eu-opendesk`, A). CN: OpenAtom Foundation (开放原子开源基金会) (`cn-openatom`, A (self-described claims attributed)). Chapter: `catalogue (index)`. Format: Text + logo card.

**EN** (1173 characters)

```text
2026 in review: open code is becoming public infrastructure on both sides.

This year the Observatory catalogued, with sources, who builds public open source and how.

🇪🇺 Germany: openDesk, an open-source office and collaboration suite run by ZenDiS, a federally owned company founded in December 2022. Version 1.0 appeared on 20 October 2024. The federal digital ministry's target is a sovereign workplace for federal administration by October 2028.

🇨🇳 China: the OpenAtom Foundation, a non-profit founded in Beijing in June 2020. It describes itself as China's first open-source foundation and hosts OpenHarmony, openEuler, openKylin and IvorySQL.

Two different models, one shared idea: software that the public relies on works best when it is open and well governed.

Our proposal: open source deserves a standing item in the existing EU-China digital dialogues, so these communities can compare notes every year.

Every figure we use carries an evidence level (A to D).

Catalogue: https://eu-china-commons.eu/catalogue/?utm_source=li&utm_campaign=w00en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSource #DigitalCommons #EUChina #OpenDesk #OpenAtom
```

**ZH** (needs native review; 564 characters)

```text
2026 年终回顾：开放代码正在成为中欧双方的公共基础设施。

今年，观察站开始带着来源，逐条整理公共领域的开源项目。

🇪🇺 德国：openDesk 是由 ZenDiS 运营的开源办公协作套件，ZenDiS 是 2022 年 12 月成立的联邦全资公司。1.0 版于 2024 年 10 月 20 日发布；联邦数字化部门提出的目标是，到 2028 年 10 月为联邦行政机关提供自主可控的办公环境。

🇨🇳 中国：开放原子开源基金会，2020 年 6 月在北京成立的非营利机构，自称是中国首个开源基金会，托管 OpenHarmony、openEuler、openKylin 和 IvorySQL 等项目。

模式不同，理念相通：公众依赖的软件，在开放、治理良好时最能发挥价值。

我们的建议：在现有的中欧数字对话中为开源设一个固定议题，让两边的社区每年交流一次。

我们引用的每个数字都标有证据等级（A 至 D）。

项目目录：https://eu-china-commons.eu/catalogue/?utm_source=li&utm_campaign=w00zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源 #数字公地 #中欧合作 #开放原子
```

### Week 1, 04 Jan 2027: Public money, public code: administrations that build on open source

EU: Schleswig-Holstein migration to LibreOffice and open source (Germany) (`eu-schleswig-holstein`, A). CN: Fujian provincial e-government cloud: openEuler as default OS (`cn-fujian-egov-cloud-openeuler`, A). Chapter: `catalogue`. Format: Text + image (two-column card).

**EN** (1139 characters)

```text
Public money, public code: two administrations, one idea.

🇪🇺 Schleswig-Holstein (Germany): in April 2024 the state cabinet decided to move its administration to LibreOffice and other open source. Trade press reported almost 80% of workstations on LibreOffice by the end of 2025. The savings figures come from the state itself.

🇨🇳 Fujian (China): the provincial e-government cloud lists openEuler 20.03 as the default operating system in its official IaaS registration form (May 2025), on a platform open to provincial bodies. How many machines run it is not published.

Different scales, same logic: an administration that builds on open code can inspect, choose and share what it runs.

Policy angle (our proposal): comparable public rules for publishing and reusing government software, and reciprocal exchanges between public-sector open-source offices.

Evidence: A (state press release; platform's official form). Records: https://eu-china-commons.eu/catalogue/eu-schleswig-holstein/?utm_source=li&utm_campaign=w01en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSource #PublicSector #LibreOffice #openEuler #EUChina
```

**ZH** (needs native review; 573 characters)

```text
公共资金，公共代码：两个政府部门，同一个思路。

🇪🇺 德国石勒苏益格-荷尔斯泰因州（Schleswig-Holstein）：2024 年 4 月，州内阁决定把行政部门迁移到 LibreOffice 等开源软件。行业媒体报道，到 2025 年底，近 80% 的工作站已使用 LibreOffice；节省金额的数据来自该州自己。

🇨🇳 福建：省级电子政务云平台在其官方 IaaS 登记表（2025 年 5 月）中，把 openEuler 20.03 列为默认操作系统，平台面向省内各单位。实际运行的数量尚未公布。

规模不同，逻辑相同：建立在开放代码之上的政府部门，可以检查、选择并分享自己所用的软件。

政策建议（我们的提议）：双方可以建立可比较的政府软件发布与复用规则，并在公共部门开源办公室之间开展对等交流。

证据等级：A（州政府新闻稿；平台官方表格）。条目：https://eu-china-commons.eu/catalogue/eu-schleswig-holstein/?utm_source=li&utm_campaign=w01zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源 #电子政务 #LibreOffice #openEuler #中欧合作
```

### Week 2, 11 Jan 2027: Government apps on open foundations: Matrix in France, OpenHarmony scenarios in Wuhan

EU: Tchap (Matrix), France (`eu-tchap`, A). CN: Wuhan OpenHarmony ecosystem plan with public-funds clause (2026) (`cn-wuhan-openharmony-plan`, A). Chapter: `catalogue`. Format: Text.

**EN** (1118 characters)

```text
Government apps on open foundations.

🇪🇺 France: Tchap, the government's secure messenger, is built on the open Matrix protocol (end-to-end encrypted, decentralised) and hosted in the Interior Ministry's cloud. A March 2026 DINUM presentation reports about 400,000 monthly active users.

🇨🇳 Wuhan (China): a municipal government document published on 15 January 2026 sets a target of 30+ OpenHarmony government scenarios by 2027, from transport and utility pipelines to government services. It also provides for adapting municipal government apps with funding guaranteed. These are targets, not results yet.

Open protocols and open platforms let public services be built, checked and improved by many hands, in either country.

Policy angle (our proposal): fund interoperability tests and shared technical documentation, so open-protocol public services on both sides can compare results.

Evidence: A (official pages). Records: https://eu-china-commons.eu/catalogue/eu-tchap/?utm_source=li&utm_campaign=w02en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSource #GovTech #Matrix #OpenHarmony #EUChina
```

**ZH** (needs native review; 537 characters)

```text
政务应用，建在开放的基础之上。

🇪🇺 法国：政府安全即时通讯 Tchap 基于开放的 Matrix 协议（端到端加密、去中心化），部署在内政部的云上。法国数字事务司（DINUM）2026 年 3 月的一份介绍称，月活跃用户约 40 万。

🇨🇳 武汉：武汉市人民政府办公厅 2026 年 1 月 15 日公布的文件提出，到 2027 年落地 30 个以上“OpenHarmony + 政务”场景，涵盖交通、地下管网、隧道、内涝防治和政务服务，并明确市级政务应用的适配有资金保障。这些是目标，还不是成果。

开放协议和开放平台，让公共服务可以由更多人共同建设、检验和改进，无论在哪个国家。

政策建议（我们的提议）：资助互操作测试，共享技术文档，让双方基于开放协议的公共服务可以相互比较结果。

证据等级：A（官方页面）。条目：https://eu-china-commons.eu/catalogue/eu-tchap/?utm_source=li&utm_campaign=w02zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源 #数字政府 #Matrix #OpenHarmony #中欧合作
```

### Week 3, 18 Jan 2027: Contribution runs both ways: a measurable baseline (EU->CN 21,241; CN->EU 11,760 pushes and PRs in 2025)

EU: Eclipse Oniro (OpenHarmony-based, vendor-neutral) (`eu-eclipse-oniro`, A (project); B for H1 2026 outputs (Eclipse blog)). CN: OpenHarmony (OpenAtom) (`cn-openharmony`, B). Chapter: `CONTRIBUTION-FLOWS section 1 and 3`. Format: Chart from our data (two bars) + text.

**EN** (1153 characters)

```text
Contribution runs both ways, and we can now measure it.

GitHub's Innovation Graph (28 Oct 2026 release) counts code collaboration by location. In 2025, developers in the EU sent 21,241 pushes and pull requests to China-owned repositories; developers in China sent 11,760 to EU-owned ones (evidence A; sums are ours; IP-based, so VPN use can distort it).

🇪🇺 Eclipse Oniro, a vendor-neutral project of the Eclipse Foundation, builds on OpenHarmony. In H1 2026 its delivered work included a Wikipedia app port and a Telegram wearable client (Eclipse blog, 8 Jul 2026, B).

🇨🇳 OpenHarmony, operated by the OpenAtom Foundation, is the other half of that bridge.

A shared baseline is the first step to shared goals.

Policy angle (our proposal): add cross-border contribution indicators, in both directions, to the annual monitoring of the EU Open Source Strategy (COM(2026) 503). On our reading, none of its 14 KPIs covers this today.

Chart and method: https://eu-china-commons.eu/research/contribution-flows/?utm_source=li&utm_campaign=w03en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSource #OpenData #GitHub #EUChina #DigitalCommons
```

**ZH** (needs native review; 622 characters)

```text
开源贡献是双向的，现在我们可以把它量化。

GitHub 创新图谱（2026 年 10 月 28 日发布）按地区统计代码协作。2025 年，欧盟的开发者向中国所有的仓库提交了 21,241 次推送和拉取请求；中国的开发者向欧盟所有的仓库提交了 11,760 次（证据等级 A；合计为我们自行计算；按 IP 定位，使用 VPN 会造成偏差）。

🇪🇺 Eclipse Oniro 是 Eclipse 基金会的中立项目，基于 OpenHarmony。2026 年上半年的成果包括 Wikipedia 应用移植和 Telegram 手表客户端（Eclipse 博客，2026 年 7 月 8 日，B）。

🇨🇳 由开放原子开源基金会运营的 OpenHarmony，是这座桥的另一端。

有了共同的起点，才谈得上共同的目标。

政策建议（我们的提议）：把双向的跨境贡献指标纳入《欧盟开源战略》（COM(2026) 503）的年度监测。据我们阅读，其 14 项关键指标目前没有涉及这一点。

图表与方法：https://eu-china-commons.eu/research/contribution-flows/?utm_source=li&utm_campaign=w03zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源 #开放数据 #GitHub #中欧合作 #数字公地
```

### Week 4, 25 Jan 2027: Data spaces: Catena-X meets CAAM and VDA in an automotive trusted data space

EU: Eclipse Tractus-X / Catena-X (automotive data space) (`eu-tractusx-catenax`, A). CN: Chinese side of the China-Europe automotive trusted data space (CAAM, 25 Chinese companies in the pilot) (`xx-catenax-caam-trusted-data-space`, A). Chapter: `catalogue`. Format: Text + timeline card (Apr 2025, 17 Jul 2025, 22 Jul 2026, 3 Aug 2026).

**EN** (1137 characters)

```text
Data spaces: Europe and China are building a bridge in automotive.

🇪🇺 Eclipse Tractus-X is the open-source dataspace software of the Catena-X Automotive Network. Its hosting partners include BMW, Mercedes-Benz, Volkswagen and Fraunhofer ISST.

🇨🇳 CAAM, the Chinese automotive industry association, signed a strategic cooperation agreement with Germany's VDA and Catena-X at Auto Shanghai in April 2025. A China-Europe pilot with 25 Chinese companies followed at IAA 2025. On 3 August 2026 CAAM reported the ecosystem signing and a first use case: the battery passport.

The bridge is built on data-space standards and interoperability. Reuse of Tractus-X code by Chinese partners is not documented, and we do not claim it.

Policy angle (our proposal): support industry-led interoperability pilots on data-space standards and keep them open to companies from both sides.

Evidence: A (CAAM and Catena-X pages). Record: https://eu-china-commons.eu/catalogue/xx-catenax-caam-trusted-data-space/?utm_source=li&utm_campaign=w04en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#DataSpaces #Automotive #CatenaX #OpenSource #EUChina
```

**ZH** (needs native review; 598 characters)

```text
数据空间：中欧在汽车领域正在搭一座桥。

🇪🇺 Eclipse Tractus-X 是 Catena-X 汽车网络所用的开源数据空间软件，托管伙伴包括宝马、梅赛德斯-奔驰、大众和弗劳恩霍夫 ISST 研究所。

🇨🇳 中国的汽车行业协会 CAAM 于 2025 年 4 月在上海车展上，与德国汽车工业协会（VDA）和 Catena-X 签署了战略合作协议。随后，在 2025 年国际汽车展（IAA）期间启动了有 25 家中国企业参加的中欧试点。2026 年 8 月 3 日，CAAM 通报了生态合作签约，并公布首个应用场景：电池护照。

这座桥建立在数据空间标准和互操作性之上。中方是否复用 Tractus-X 的代码，目前没有文件记载，我们也不作此断言。

政策建议（我们的提议）：支持由行业主导的数据空间标准互操作试点，并向双方企业保持开放。

证据等级：A（CAAM 与 Catena-X 官方页面）。条目：https://eu-china-commons.eu/catalogue/xx-catenax-caam-trusted-data-space/?utm_source=li&utm_campaign=w04zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#数据空间 #汽车 #CatenaX #开源 #中欧合作
```

### Week 5, 01 Feb 2027: Open-source licences in court: Chinese and European judges reach compatible answers

EU: Developers Italia: art. 69 CAD reuse and publiccode.yml (Italy) (`eu-developers-italia`, B). CN: openEuler (OpenAtom), MulanPSL2 licence (`cn-openeuler`, A). Chapter: `GPL-CASE-LAW key findings 3-5`. Format: Text + table card (3 matching holdings).

**EN** (1148 characters)

```text
Open-source licences in court: judges in China and Europe are finding compatible answers.

Our chapter compares 10 Chinese and 11 European cases. Three points stand out:
• China's Supreme People's Court treats the GPL as a contract with a condition subsequent (Luohe v Fengling, (2021)最高法知民终2063号, 5 May 2023). German courts reached the same construction in 2004.
• France got a similar practical result by another route: in Entr'ouvert v Orange the Paris Court of Appeal awarded EUR 800,000 in damages plus EUR 60,000 in costs (14 Feb 2024).
• A GPL violator keeps copyright against third parties: the SPC, the Jiangsu High Court and OLG Karlsruhe (2021) agree.

🇪🇺 Italy's Developers Italia: public bodies publish code in the open with a publiccode.yml file (B).
🇨🇳 openEuler, with its MulanPSL2 licence (A).

Policy angle (our proposal): translated case summaries and exchanges between courts, bar and community.

Evidence: A and A-v for judgments. Chapter: https://eu-china-commons.eu/research/gpl-case-law/?utm_source=li&utm_campaign=w05en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSource #GPL #Copyleft #LegalTech #EUChina
```

**ZH** (needs native review; 667 characters)

```text
开源许可证进了法庭：中欧法官给出了相互兼容的答案。

我们的研究章节对比了 10 个中国案例和 11 个欧洲案例，有三点值得注意：
• 最高人民法院把 GPL 视为附解除条件的合同（济宁市罗盒网络科技有限公司诉福建风灵创景科技有限公司等，(2021)最高法知民终2063号，2023 年 5 月 5 日）。德国法院早在 2004 年就采用了相同的构造。
• 法国经由另一条路径得到相近的实际结果：在 Entr'ouvert 诉 Orange 案中，巴黎上诉法院 2024 年 2 月 14 日判决赔偿 80 万欧元，另加 6 万欧元诉讼费。
• 违反 GPL 的一方，对第三方仍然享有自己代码的著作权：最高人民法院、江苏省高级人民法院和德国卡尔斯鲁厄高等法院（2021）的看法一致。

🇪🇺 意大利的 Developers Italia：公共机构公开发布代码，并附 publiccode.yml 说明文件（B）。
🇨🇳 openEuler，采用 MulanPSL2 许可证（A）。

政策建议（我们的提议）：翻译判例摘要，促进法院、律师界和开源社区之间的交流。

证据等级：判决为 A 和 A-v。章节：https://eu-china-commons.eu/research/gpl-case-law/?utm_source=li&utm_campaign=w05zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源 #GPL #著作权 #开源合规 #中欧合作
```

### Week 6, 08 Feb 2027: Software bills of materials: EU CRA (from 11 Dec 2027) and China's 2026 SBOM standards can speak to each other

EU: Sovereign Cloud Stack (SCS) (`eu-scs`, A). CN: OpenAnolis / Anolis OS (OpenChain ISO/IEC 5230 and 18974 conformance) (`cn-openanolis`, B). Chapter: `CRA-SBOM-CN summary`. Format: Carousel (4 slides: EU duty, CN texts, common fields, next step).

**EN** (1147 characters)

```text
Software bills of materials: the EU and China are writing compatible rules.

🇪🇺 The Cyber Resilience Act (Regulation (EU) 2024/2847) requires manufacturers to draw up an SBOM in a commonly used, machine-readable format. It applies from 11 December 2027.

🇨🇳 China published two recommended SBOM standards in 2026: GB/T 47020-2026 (in force 1 August 2026) and SJ/T 12097-2026 (1 June 2026). Neither is mandatory. The Chinese texts treat licence information as a required field. A group-standard draft maps its fields to SPDX 2.2 and CycloneDX 1.6.

Open-source projects already work along this line:
🇪🇺 Sovereign Cloud Stack co-develops open standards for cloud (A).
🇨🇳 OpenAnolis reports OpenChain ISO/IEC 5230 and 18974 conformance (B).

Our inference: the two systems can interoperate at the level of identifiers and data fields such as PURL.

Policy angle (our proposal): work towards mutual recognition of SBOM fields and formats.

Chapter: https://eu-china-commons.eu/research/cra-sbom-china/?utm_source=li&utm_campaign=w06en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#SBOM #CyberResilienceAct #OpenSource #SupplyChain #EUChina
```

**ZH** (needs native review; 662 characters)

```text
软件物料清单：中欧正在写出可以相互衔接的规则。

🇪🇺 欧盟《网络弹性法案》（Cyber Resilience Act，条例 (EU) 2024/2847）要求制造商以通用的机器可读格式编制 SBOM（软件物料清单），自 2027 年 12 月 11 日起适用。

🇨🇳 中国在 2026 年发布了两项推荐性 SBOM 标准：GB/T 47020-2026（2026 年 8 月 1 日起实施）和 SJ/T 12097-2026（6 月 1 日起实施）。两者都不是强制性标准；中文文本把许可证信息列为必填字段。另有一份团体标准报批稿，其字段可对应到 SPDX 2.2 和 CycloneDX 1.6。

开源项目已经在这条路上前行：
🇪🇺 Sovereign Cloud Stack 共同制定开放的云标准（A）。
🇨🇳 OpenAnolis 报告已符合 OpenChain ISO/IEC 5230 和 18974（B）。

我们的推断：两套体系可以在标识符和数据字段（例如 PURL）层面实现互操作。

政策建议（我们的提议）：推动 SBOM 字段和格式的相互认可。

章节：https://eu-china-commons.eu/research/cra-sbom-china/?utm_source=li&utm_campaign=w06zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#SBOM #软件物料清单 #网络弹性法案 #开源 #中欧合作
```

### Week 7, 15 Feb 2027: Funding open source: different instruments, comparable data

EU: IPCEI-CIS (Next Generation Cloud Infrastructure and Services) (`eu-ipcei-cis`, A). CN: Shenzhen subsidy for industrial adoption of OpenHarmony and OpenHarmony-adapted RISC-V (`cn-shenzhen-openharmony-industrial-subsidy`, A). Chapter: `FUNDING-COMPARISON method and section 1b`. Format: Text + instrument-type card (no totals compared).

**EN** (1264 characters)

```text
Funding open source: different instruments, comparable data.

Our funding chapter lists what each side publishes and keeps commitments apart from disbursed money. It is open research, not official statistics, and absence means we found nothing, not that nothing exists.

🇪🇺 IPCEI-CIS, approved by the European Commission on 5 December 2023: up to EUR 1.2 billion of public funding from 7 member states (FR, DE, HU, IT, NL, PL, ES), expected to unlock EUR 1.4 billion of private investment, for an interoperable, openly accessible cloud and data ecosystem. A commitment, not a result.

🇨🇳 Shenzhen (2026): industrial upgrade projects of 5 million yuan or more that adopt OpenHarmony can receive up to 15% of approved investment, with a cap of 10 million yuan per project. A budget line, not disbursement.

Grants, memberships, direct spending, adoption subsidies: the tools differ, and each side can learn from the other's.

Policy angle (our proposal): publish open-source funding in a comparable open format, and consider co-funding in neutral foundations.

Chapter: https://eu-china-commons.eu/research/funding-data/?utm_source=li&utm_campaign=w07en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSource #PublicFunding #IPCEI #OpenHarmony #EUChina
```

**ZH** (needs native review; 578 characters)

```text
开源资助：工具各异，数据可以对照。

我们的资助章节列出双方公开的信息，并把承诺额度和已拨付资金分开列示。这是开放研究，不是官方统计；没有记录，只表示我们没有找到，不代表不存在。

🇪🇺 IPCEI-CIS，2023 年 12 月 5 日获欧盟委员会批准：来自 7 个成员国（法、德、匈、意、荷、波、西）的公共资金最高 12 亿欧元，预计带动 14 亿欧元私人投资，用于建设可互操作、开放可及的云与数据处理生态。这是承诺，不是成果。

🇨🇳 深圳（2026 年）：投资 500 万元以上、采用 OpenHarmony 的工业技改项目，可获得核定投资额最高 15% 的支持，单个项目上限 1000 万元。这是预算条款，不是已拨付资金。

补助、会员费、直接支出、采用补贴：工具不同，双方都可以向对方学习。

政策建议（我们的提议）：以可比较的开放格式公布开源资助信息，并考虑在中立基金会中共同出资。

章节：https://eu-china-commons.eu/research/funding-data/?utm_source=li&utm_campaign=w07zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源 #公共资金 #IPCEI #OpenHarmony #中欧合作
```

### Week 8, 22 Feb 2027: Open-weight AI that speaks each other's languages: EuroLLM and Qwen

EU: EuroLLM (open-weight multilingual model) (`eu-eurollm`, A). CN: Qwen open-weight LLMs (Alibaba) (`cn-qwen`, A (COSR25 download shares A, our check)). Chapter: `CN-OSS-LANDSCAPE row 11`. Format: Text + licence card (Apache-2.0 both sides).

**EN** (1115 characters)

```text
Open-weight AI that speaks each other's languages.

🇪🇺 EuroLLM is an open-weight model family covering 35 languages, including the 24 official EU languages and Chinese, released under Apache-2.0. It is developed by a consortium (IST Lisbon, Edinburgh, Unbabel, Paris-Saclay, Amsterdam and others) with EU funding, per its model card.

🇨🇳 Qwen, from Alibaba, publishes open-weight models, among them Qwen3-235B-A22B under Apache-2.0. In the 2025 China Open Source Annual Report, Qwen has 20% of downloads of models above 1B parameters, second after Meta at 23.2 percent (we checked this against the report). Hugging Face lists more than 113,000 derivative models (March 2026).

Both sides share open licences that anyone, in any country, can use and build on.

Policy angle (our proposal): transparent, shared evaluation of open-weight models, including EU-Chinese multilingual benchmarks.

Evidence: A. Chapter: https://eu-china-commons.eu/research/china-open-source-landscape/?utm_source=li&utm_campaign=w08en

Fabio Pietrosanti, Associazione Hermes · Text CC BY 4.0
#OpenSourceAI #LLM #Multilingual #EuroLLM #Qwen
```

**ZH** (needs native review; 612 characters)

```text
开放权重的 AI，让两种语言互相听得懂。

🇪🇺 EuroLLM 是一个开放权重的模型系列，涵盖 35 种语言，包括欧盟 24 种官方语言和中文，采用 Apache-2.0 许可证。据其模型卡，它由里斯本高等理工学院、爱丁堡大学、Unbabel、巴黎-萨克雷大学、阿姆斯特丹大学等组成的联盟开发，获得欧盟资助。

🇨🇳 阿里巴巴的 Qwen 发布开放权重模型，例如采用 Apache-2.0 许可证的 Qwen3-235B-A22B。在《2025 中国开源年度报告》中，Qwen 占 10 亿参数以上模型下载量的 20%，仅次于 Meta 的 23.2%（我们已对照报告原文核实）。Hugging Face 上的衍生模型超过 11.3 万个（2026 年 3 月）。

双方都采用开放许可证，任何国家的任何人都可以使用并在此基础上继续开发。

政策建议（我们的提议）：对开放权重模型开展透明、共享的评测，包括中欧双语的多语言基准。

证据等级：A。章节：https://eu-china-commons.eu/research/china-open-source-landscape/?utm_source=li&utm_campaign=w08zh

Fabio Pietrosanti，Associazione Hermes · 文本采用 CC BY 4.0
#开源AI #大模型 #多语言 #EuroLLM #Qwen
```

## 3. Style guide

**Tone.** Warm, concrete, curious. Say what a thing is, who runs it and what the source says, then say what it could mean. Positive means we choose to show what works and what is being built; it does not mean adjectives. We write about institutions and projects, never about the "other side" as a bloc. Both sides appear in every post with the same level of detail and the same sentence structure.

**What we never write.** "Leading", "world-class", "revolutionary", "first" or "largest" in our own voice (only attributed: "describes itself as"). Words that characterise a government or a company negatively. Anything implying that an institution backs the Observatory. Targets presented as achievements. Figures without a level A or B source.

**Structure of a post (EN).** Hook line (one sentence, no question). 🇪🇺 paragraph. 🇨🇳 paragraph. One sentence of shared meaning. Policy angle, labelled "our proposal" or "our inference". Evidence line (level and where to look). Link. Signature. Hashtags.

**Length.** EN up to 1,300 characters in total (LinkedIn allows 3,000; shorter posts are read to the end). ZH about half the character count with the same content. Paragraphs of two to three lines, blank line between them.

**Emoji.** Only the flags 🇪🇺 and 🇨🇳 as paragraph markers, and at most one other emoji per post. No emoji in the signature or hashtags.

**Citing sources.** In the text: the body or document and the date ("DINUM presentation, March 2026"; "Eclipse blog, 8 Jul 2026"). Evidence level in one phrase ("Evidence: A"). One link only, to the catalogue entry or chapter, with the UTM tag. Repository, not social media, is the place for full citations: every post's claim list (id, chapter section, level) is in the tsv and the posting log. A figure that is self-reported or from the press says so. Where the catalogue flags a caveat (for example HarmonyOS is not OpenHarmony; user figures are self-reported), the post keeps it or the claim is not used.

**When to link the report.** Weeks 3, 5, 6, 7, 8, 18, 19, 22, 23 and 25 link a chapter because the post summarises one. Weeks with a single catalogue record link the record. Week 26 links the full report. Never link more than one URL in a post. The launch post (`docs/outreach/linkedin-post-en.md`) is pinned and not repeated.

**Policy line.** One sentence at the end of the body, written as a proposal. It names a concrete instrument (an indicator, a work-plan line, a pilot, an exchange, a comparable data format) rather than a slogan, and never asks either government to do something outside its competence.

**Bilingual rules.** ZH is not a word-for-word translation: same content, natural Chinese order and phrasing. Chinese names of Chinese bodies, policies, cases and reports are copied exactly from the catalogue or the chapters; we never derive a Chinese name from pinyin. European proper names that have a standard Chinese rendering (country names, the CRA title as 欧盟《网络弹性法案》 used in the repository) are checked by the native reviewer. Every new ZH text gets a native read, even though earlier ZH was praised; the status goes in the log (`zh_review_status`).

**Hashtags.** Four or five, EN: #OpenSource #DigitalCommons #EUChina plus two topical. ZH: #开源 #数字公地 #中欧合作 plus two topical. Always at the end of the post.

**Replies.** Answer every substantive comment within two working days, in the commenter's language, with the same rules (sources, no superlatives). Do not argue politics; point to the chapter. Corrections from readers are logged and, if right, published as a correction post or comment.

## 4. Posting log (`data/outreach/linkedin-posts.tsv`, header only)

One row per published post and language. Columns:

| Column | Meaning |
|---|---|
| `post_id` | Stable id, e.g. `2027-w01-en` |
| `week`, `planned_date`, `published_date`, `published_time_utc` | Plan week (0 to 26), planned and actual date and time |
| `language`, `format` | `en` or `zh`; text, chart, carousel, report-link |
| `eu_id`, `cn_id`, `chapter_ref` | Catalogue ids and chapter section behind the claims |
| `post_url`, `utm_campaign` | LinkedIn URL; campaign tag used in the link (e.g. `w01en`) |
| `zh_review_status`, `zh_reviewer` | `needs native review`, `reviewed`, `reviewed with changes`; initials of the reviewer |
| `signature_ok`, `evidence_check_by` | Signature line present; who re-checked each claim against the source |
| `impressions_7d`, `impressions_28d` | LinkedIn page analytics |
| `clicks_to_site_7d`, `clicks_to_site_28d` | Visits with the UTM tag (site analytics or server log) |
| `reactions`, `comments`, `replies_received`, `reposts` | Engagement counts; `replies_received` = comments and messages from named experts, institutions or collaborators |
| `followers_at_post`, `followers_at_7d`, `new_followers_7d` | Page followers snapshot |
| `wechat_reuse_date` | Date the ZH text was reused on WeChat, if any |
| `notes` | Corrections, questions raised, leads for the collaboration map (no personal data) |

## 5. Measures

Four measures, read every Monday from the log, with a 28-day review:

1. **Impressions** per post and per language (7 and 28 days). Compare EN and ZH separately: the audiences differ.
2. **Clicks to the site**: visits carrying `utm_source=li` (UTM per post), counted in site analytics or the server log. Report clicks per 1,000 impressions.
3. **Followers**: page total on each Monday and new followers in the 7 days after each post.
4. **Replies**: substantive comments or messages from researchers, foundations, public bodies or companies, counted separately from reactions. Each one is a lead for review or collaboration, recorded without personal data.

No numeric targets are set before a baseline exists. Proposal: use weeks 1 to 8 as baseline, then set targets for weeks 9 to 26 and review the plan at week 8. Also track per week: share of claims at level A (target in `docs/METHODOLOGY.md` section 8: at least 70% of published facts at A or A-v), and the number of corrections issued (target: zero uncorrected errors).

## 6. Open points for Fabio

- Confirm the posting slot and that ZH posts are published on the same page (a single page, two languages) or on a ZH-only page.
- Decide scenario A or B.
- Native read of the nine ZH drafts, especially: the CRA title, the transliterated Schleswig-Holstein, court names, and the sentence "自称是中国首个开源基金会".
- Weeks 9 to 26 are outlines; four of them (3, 22, 23, 26) need fresh data before posting (Innovation Graph quarterly release, LWN kernel tables, any change since January).
