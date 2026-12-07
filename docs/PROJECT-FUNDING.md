# How major open-source projects are funded — Europe vs China

*3 Nov 2026. 34 projects (18 Chinese or Chinese-origin, 16 European). Data: `data/project-funding.json`. Every channel claim is labelled fact or inference, with an evidence level (docs/METHODOLOGY.md §4).*

> Open-source research from public sources; incomplete and correctable. Contribute: GitHub issues (label `funding-data`) or contact@eu-china-commons.eu.

## Method
- Channels per project: (a) employer-paid developers, (b) foundation budget, (c) public grants, (d) corporate sponsorship/membership, (e) commercial model, (f) individual donations.
- Reused, not re-researched: OpenAtom 2021–23 accounts (docs/CN-FOUNDATIONS.md), local subsidies (data/funding/cn.json), STF/NGI/EuroHPC/KDE/TDF records (data/funding/eu.json).
- New in this pass: Open Collective GraphQL amounts (curl, Ant Design, KubeSphere), Sovereign Tech Fund per-project amounts (curl, OpenSSL, KDE), OpenDigger contributor activity (Apache Doris).
- Contributor affiliation is mostly **inference** (C/B) from project ownership; a systematic OpenDigger/Gitee affiliation pass is still to be done.

## Summary table
| Project | Origin | Host | Dominant channel | Top funder | Funder nationality | Public money | Evidence |
|---|---|---|---|---|---|---|---|
| OpenHarmony | CN | OpenAtom Foundation (MIIT-supervised); code donated by Huawei | corporate (Huawei) via OpenAtom + local adoption subsidies | Huawei | CN | yes | A |
| openEuler | CN | OpenAtom Foundation (since 2021); originated at Huawei (EulerOS) | corporate (Huawei) employer-developers + OpenAtom | Huawei | CN | yes | B |
| OpenAnolis / Anolis OS | CN | OpenAnolis community led by Alibaba Cloud (OpenAtom-listed) | corporate (Alibaba Cloud) | Alibaba | CN | no | C |
| OpenCloudOS | CN | OpenCloudOS community led by Tencent | corporate (Tencent) | Tencent | CN | no | C |
| PaddlePaddle | CN | Baidu (company project) | corporate (Baidu) | Baidu | CN | yes | B |
| MindSpore | CN | Huawei (company project) | corporate (Huawei), hardware-driven | Huawei | CN | yes | B |
| Qwen (open-weight LLMs) | CN | Alibaba Cloud (Tongyi Lab) | corporate (Alibaba) | Alibaba | CN | no | B |
| DeepSeek (open-weight LLMs) | CN | DeepSeek (Hangzhou), founded by Liang Wenfeng / High-Flyer quant fund | founder/High-Flyer + strategic domestic investors incl. SOEs (external rounds from 2026) | Liang Wenfeng / High-Flyer | CN | yes, as state-owned equity (China Mobile, China Telecom in the Nov 2026 round, B); Big Fund stake reported only (C) | B/C |
| Apache Doris | CN-origin | Apache Software Foundation (donated by Baidu) | employer-developers (VeloDB) | VeloDB/SelectDB | CN | no | B |
| Apache ECharts | CN-origin | ASF (donated by Baidu) | employer-developers (Baidu, declining) | Baidu | CN | no | C |
| Apache Dubbo | CN-origin | ASF (donated by Alibaba) | corporate (Alibaba) | Alibaba | CN | no | B |
| Apache RocketMQ | CN-origin | ASF (donated by Alibaba) | corporate (Alibaba) | Alibaba | CN | no | B |
| Apache APISIX | CN-origin | ASF (donated by API7.ai, Shenzhen) | employer-developers (API7.ai) | API7.ai | CN | no | B |
| TiDB | CN | PingCAP (company); TiKV donated to CNCF | corporate (PingCAP, VC) | PingCAP | CN (+ foreign investors) | no | B |
| Dify | CN-origin | LangGenius Inc. (company) | corporate (LangGenius, VC; US$30M Series Pre-A, Mar 2026, led by HSG) | LangGenius | CN (incorporation to verify) | no | A (round) / B |
| XiangShan (RISC-V CPU) | CN | Institute of Computing Technology, CAS + Beijing Institute of Open Source Chip (BOSC) | public (CAS + Beijing) with corporate members | CAS / Beijing municipality | CN | yes | B |
| Ant Design | CN | Ant Group (company) | corporate (Ant Group) | Ant Group | CN | no | A |
| KubeSphere | CN | QingCloud (company) | corporate (QingCloud) | QingCloud | CN | no | B |
| Eclipse SDV / Tractus-X (Catena-X) | EU | Eclipse Foundation AISBL (Brussels) | employer-developers across automakers + working-group fees | Bosch / SAP / BMW (multi) | DE | yes | B |
| Sovereign Cloud Stack | EU | OSBA (Open Source Business Alliance, DE); now Forum SCS | member-funded standards forum (OSBA Forum SCS-Standards, 17 firms) + providers' commercial services; formerly BMWK grant (Mar 2021–Dec 2024) | Forum SCS-Standards members (formerly German federal government) | DE | yes (until 2024; amount to verify, C) | A (timeline) |
| Nextcloud | EU | Nextcloud GmbH (Stuttgart) | commercial subscriptions (Nextcloud GmbH) | Nextcloud GmbH | DE | yes | B |
| LibreOffice / The Document Foundation (+ Collabora Online) | EU | The Document Foundation (Stiftung, Berlin); Collabora Productivity (UK) | individual donations (TDF) + employer-developers (Collabora) | individual donors / Collabora | DE / UK | yes | B |
| Open-Xchange (OX App Suite, Dovecot, PowerDNS) | EU | Open-Xchange AG (DE), private-equity owned | commercial (ISP licences) | Open-Xchange AG | DE (PE owners) | yes | C |
| OpenEuroLLM / EuroLLM | EU | Consortium of 20+ EU organisations; EuroLLM: Unbabel, IST Lisbon, Edinburgh and others | public grant (EU) | European Commission | EU | yes | A |
| Mistral open-weight models | EU | Mistral AI SAS (Paris) | commercial + VC | Mistral AI (investors incl. ASML) | FR (investors NL/US) | no | B |
| VLC / VideoLAN | EU | VideoLAN (French non-profit association); VideoLabs SAS | employer-developers (VideoLabs consulting) + volunteers | VideoLabs | FR | yes | C |
| Matrix / Element | EU | Matrix.org Foundation (UK CIC) + Element (New Vector Ltd, UK) | commercial (Element government contracts) | Element (ecosystem); Foundation: Automattic (US, 50% of revenue) / Element in kind (UK) | UK / US | yes | B (A for Foundation) |
| KDE | EU | KDE e.V. (Berlin) | individual donations + STF grant + dispersed employers | Sovereign Tech Fund (single largest identified) | DE / global | yes | A |
| Qt | EU | The Qt Company (Helsinki, listed) | commercial dual licensing | The Qt Company | FI | no | A |
| SUSE / openSUSE | EU | SUSE S.A. (Luxembourg; EQT-owned); openSUSE Project | commercial subscriptions (SUSE) | SUSE (owner EQT, Sweden) | LU / DE (owner SE) | no | B |
| curl | EU | Daniel Stenberg (SE), employed by wolfSSL | employer (wolfSSL support) + donations + STF | wolfSSL / Open Collective donors | SE / US | yes | A |
| GnuPG | EU | g10 Code GmbH (Düsseldorf) | German public-sector licences (VS-Desktop); no Sovereign Tech Fund investment found | German administration | DE | yes | B |
| OpenSSL | EU | OpenSSL Foundation (US) + OpenSSL Corporation (CH) | support contracts + sponsors (mixed) | OpenSSL Corporation customers | CH / US / DE | yes | A |
| RISC-V: DARE / OpenHW (CORE-V) | EU | DARE: EuroHPC JU consortium (coord. BSC); OpenHW Foundation under Eclipse Foundation | public grant (EuroHPC) + member employer-developers | EuroHPC JU / EU | EU | yes | A |

## Hard numbers found (fact, A/A-v)
| Project | Figure | Source |
|---|---|---|
| OpenHarmony | OpenAtom spending 2023 ¥25.83M, of which ¥6.49M to Huawei Cloud; Huawei = 37% of OpenAtom donations | OpenAtom 2023 report (CN-FOUNDATIONS.md) |
| openEuler | OpenAtom spending 2023 ¥8.65M | idem |
| curl | Open Collective US$505,058 all-time (yearly budget ~US$94k), 3 Dec 2026 (platform self-reported, C); STF €195,000 | api.opencollective.com (GraphQL, account curl); sovereign.tech |
| OpenSSL | STF €405,888 | sovereign.tech |
| KDE | STF €1,285,200, a current investment for 2026–27, i.e. a commitment being disbursed, not a past payment; patrons €67,378 (2024) | https://www.sovereign.tech/tech/kde (A); ev.kde.org |
| Sequoia PGP (OpenPGP, context for GnuPG) | STF €200,000 (2022–23) + €900,000 (2023–24) + €225,000 (2026) = €1.325M | https://www.sovereign.tech/tech/sequoia-pgp-2023 (A) and the 2022/2026 entries |
| LibreOffice/TDF | TDF income €2.18M (2025) | TDF annual report |
| OpenEuroLLM | €20.6M EU envelope | digital-strategy.ec.europa.eu |
| DARE (RISC-V) | €120M EuroHPC envelope | eurohpc-ju.europa.eu |
| Ant Design | Open Collective US$18,520 all-time, 3 Dec 2026 (C) | api.opencollective.com (GraphQL) |
| KubeSphere | Open Collective US$0, 3 Dec 2026 (C) | api.opencollective.com (GraphQL) |
| Matrix.org Foundation | FY2025 (Nov 2024–Oct 2025): Automattic = 50% of revenue; no grants; Element's Platinum membership supported in kind, not booked as revenue | https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf (A) |
| Dify | US$30M Series Pre-A (10 Mar 2026), led by HSG with GL Ventures, Alt-Alpha Capital, 5Y Capital (returning), Mizuho Leaguer Investment, NYX Ventures | https://dify.ai/blog/dify-raises-30m-tomorrow-s-organizations-will-be-built-by-people-and-agents (A, company announcement) |

## EU vs CN patterns — findings
1. **FACT (A).** The two Chinese state-flagship projects (OpenHarmony, openEuler) are financed through one channel stack: an anchor company (Huawei) that writes the code, OpenAtom as foundation budget (itself 37% Huawei-funded in 2023), and local adoption subsidies that pay *users* to deploy them. Part of the foundation money returns to the donor (¥6.49M to Huawei Cloud).
2. **INFERENCE (B).** Every other Chinese project in the sample is single-company: Alibaba (Qwen, Dubbo, RocketMQ, Anolis), Baidu (Paddle, ECharts), Tencent (OpenCloudOS), Ant (Ant Design), PingCAP, API7, LangGenius, QingCloud, High-Flyer (DeepSeek). Concentration on the top funder is near-total. *Update 7 Dec 2026:* DeepSeek took external capital for the first time in 2026: a first round of over RMB 50bn (36Kr, Jun 2026, C) and a second round registered on 17 Nov 2026 with 31 new partners, incl. Tencent- and CATL-linked funds, China Mobile and China Telecom; investors reported it at over RMB 105bn (NBD via https://finance.eastmoney.com/a/202611223936964321.html, B). Investors enter via a Liang-managed partnership without voting rights (36Kr, C). **INFERENCE:** for DeepSeek the pattern still holds for control but no longer for money. A direct Big Fund stake is reported only via 36Kr citing Reuters (C) and is not recorded as fact.
3. **FACT (A/B).** Chinese projects show almost no individual-donation channel: Ant Design ~US$18k all-time, KubeSphere US$0, none for the others found. curl alone collected US$505k on Open Collective (all-time, 3 Dec 2026, C).
4. **INFERENCE (B).** Chinese-origin Apache projects (Doris, ECharts, Dubbo, RocketMQ, APISIX) use the ASF for neutral governance and global reach, but the money is still the founding Chinese company or its VC-funded spin-off; the ASF pays no developers.
5. **FACT/INFERENCE (B).** European projects are more mixed: commercial subscriptions or dual licensing (Nextcloud, Qt, SUSE, Open-Xchange, Element) carry most of the engineering, with small public grants (STF, NGI) and donations covering maintenance gaps (curl, KDE, OpenSSL, GnuPG). *Update 7 Dec 2026:* Sovereign Cloud Stack shows a transition from grant to industry consortium: the BMWK grant ran Mar 2021–Dec 2024; standardisation is now financed by the OSBA Forum SCS-Standards (founded by 14 firms, 17 by Apr 2025) and software work by providers' commercial services (https://alt.scs.community/release/2025/04/11/final-report/, A). **INFERENCE:** this resembles Chinese company-led communities (OpenCloudOS, Anolis), but multi-vendor. For GnuPG, no Sovereign Tech Fund investment exists (see Gaps); German OpenPGP maintenance money went to Sequoia PGP instead, so government-as-customer (VS-Desktop) is GnuPG's only documented public money.
6. **FACT (A).** European public money for named projects is mostly *creation* via large envelopes (OpenEuroLLM €20.6M, DARE €120M) or *maintenance* via STF (€0.2–1.3M per project). Chinese public money in the sample is mostly *adoption* (subsidies to deploy OpenHarmony/openEuler) and state labs (XiangShan/CAS, Peng Cheng/MindSpore).
7. **INFERENCE (C).** The European government-as-customer model is a distinct funding channel: GnuPG (BSI VS-Desktop), Element (BwMessenger, Tchap), openDesk components (Nextcloud, Collabora, Open-Xchange). It has no clear Chinese counterpart in this sample except Xinchuang procurement of commercial openEuler distributions.
8. **FACT (B).** Funder nationality is domestic on both sides for the flagships (OpenAtom donations 100% domestic 2022–23), but European projects draw on cross-border funders (US sponsors of curl/OpenSSL, Google/Valve for KDE, Sweden-owned SUSE, foreign VC in Mistral). *Update 7 Dec 2026:* the Matrix.org Foundation depends for 50% of its revenue on one US company (Automattic), received no grants in FY2025, and gets Element's support in kind, off its books (annual report, A). The report says that while "the wider world realises that Matrix is needed, it hasn't concretised into proper support to our work yet". **INFERENCE:** European public-sector adoption (BwMessenger, Tchap) has not yet turned into foundation funding. On the Chinese side, DeepSeek's 2026 rounds reinforce the domestic-funder pattern (Pattern 2).
9. **FACT (B).** Licences diverge at the edges: MulanPSL-2.0 for openEuler/XiangShan; source-available drift at Dify and KubeSphere (CN), and at Mistral (some weights) and Qt (dual licence) in Europe.

## Gaps / next steps
- Contributor affiliation from OpenDigger/Gitee for openEuler, OpenHarmony, MindSpore, Paddle (would turn inference C into B/A on employer shares).
- Verify SCS BMWK grant amount (the published final-report parts contain no euro figure; no primary source for ~€13–15M found; stays C); Matrix.org Foundation accounts (UK filings).
- GnuPG STF: closed 7 Dec 2026. sovereign.tech/tech/gnupg returns 404 and the STA technology list has no GnuPG entry (https://www.sovereign.tech/tech/gnupg, archived 404 page, A); the STF claim is removed. The dead URL still has to be removed from data/project-funding.json.
- Verify LangGenius (Dify) incorporation before changing the nationality cell.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-03
- **FACT (A).** The Matrix.org Foundation's first public annual report (FY Nov 2024–Oct 2025, published Mar 2026) states that after losing a Gold member, its one remaining Gold member, Automattic (US), accounts for 50% of Foundation revenue. Source: [matrix.org](https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf) (archived `sources/archive/matrix.org-e7f09524ba.agent.pdf`).
- **FACT (A).** The Matrix.org Foundation received no grants in FY2025 (Nov 2024–Oct 2025); donations and memberships were its main revenue lines, with events now run at a profit. Source: [matrix.org](https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf) (archived `sources/archive/matrix.org-e7f09524ba.agent.pdf`).
- **FACT (A).** Element's Platinum membership of the Matrix.org Foundation in 2025 was supported by in-kind contributions and financial support and does not appear as revenue in the Foundation's financial reports (annual report, Mar 2026). Source: [matrix.org](https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf) (archived `sources/archive/matrix.org-e7f09524ba.agent.pdf`).
- **FACT (A).** The BMWK-funded Sovereign Cloud Stack project ran 1 Mar 2021–31 Dec 2024 (final report filed with TIB on 24 Mar 2025); since then standardisation is financed by the OSBA Forum SCS-Standards (founded by 14 companies, 17 by Apr 2025) and software work by providers' commercial service offers. Source: [alt.scs.community](https://alt.scs.community/release/2025/04/11/final-report/) (archived `sources/archive/alt.scs.community-2fdf338742.agent.html`).
- **FACT (A).** The Sovereign Tech Agency lists its €1,285,200 investment in KDE as a current investment for the years 2026 and 2027, i.e. a commitment being disbursed, not a past payment (page fetched 3 Dec 2026). Source: [sovereign.tech](https://www.sovereign.tech/tech/kde) (archived `sources/archive/www.sovereign.tech-19b6591984.agent.html`).
- **FACT (A).** The Sovereign Tech Agency has invested in the OpenPGP implementation Sequoia PGP three times: €200,000 (2022–23), €900,000 (2023–24) and €225,000 (2026); as of 3 Dec 2026 its 100-entry technology list contains no GnuPG entry and /tech/gnupg returns HTTP 404. Source: [sovereign.tech](https://www.sovereign.tech/tech/sequoia-pgp-2023) (archived `sources/archive/www.sovereign.tech-5985f6e80b.agent.html`).
- **FACT (C).** DeepSeek took external capital for the first time in 2026: 36Kr (17 Jun 2026) reports a first round of over RMB 50bn in which Liang Wenfeng personally contributed RMB 20bn and Tencent RMB 10bn, investors entering via a Liang-managed limited partnership without voting rights. Source: [36kr.com](https://www.36kr.com/p/3856984071027329) (archived `sources/archive/www.36kr.com-dd3121ad53.agent.html`).
- **FACT (C).** 36Kr (17 Jun 2026), citing Reuters, reports that the state-backed National IC Industry Investment Fund (Big Fund) invested directly in the DeepSeek entity with voting rights, unlike other investors; not verified against a primary source. Source: [36kr.com](https://www.36kr.com/p/3856984071027329) (archived `sources/archive/www.36kr.com-dd3121ad53.agent.html`).
- **FACT (B).** Per business-registration data reported by NBD (23 Nov 2026), on 17 Nov 2026 DeepSeek's operating company added the partnership 杭州程砚 as investor; 杭州程砚 admitted 31 new partners (Tencent- and CATL-linked funds, China Mobile, CITIC Securities and others) with RMB 3.439bn registered contributions; investors told NBD the second round exceeded RMB 105bn. Source: [finance.eastmoney.com](https://finance.eastmoney.com/a/202611223936964321.html) (archived `sources/archive/finance.eastmoney.com-39a8fb9520.agent.html`).
- **FACT (A).** Dify (LangGenius) raised a US$30M Series Pre-A round led by HSG with GL Ventures, Alt-Alpha Capital, 5Y Capital, Mizuho Leaguer Investment and NYX Ventures, announced by its CEO on 10 Mar 2026. Source: [dify.ai](https://dify.ai/blog/dify-raises-30m-tomorrow-s-organizations-will-be-built-by-people-and-agents) (archived `sources/archive/dify.ai-767bc469a9.agent.html`).
- **Not found.** Searched (EN/DE) for a primary source of the BMWK grant amount to OSBA for Sovereign Cloud Stack (scs.community final report parts 1, BMWK Gaia-X press release search, web search '13,2 Millionen'): no euro figure found in archived primary text; Förderkatalog (foerderportal.bund.de) not queried in this run.
- **Not found.** Searched (ZH) for 2026 funding/budget data on Beijing Institute of Open Source Chip (BOSC/开芯院) for XiangShan: only product news (ICCAD-Expo Nov 2026, Kunminghu delivery), no budget or member-fee figures.
- **Not found.** Searched for a 2026 PingCAP funding round: none found; only a company release citing 439% revenue growth 2022–2025 (Deloitte Fast 500), not fetched.
- **Not found.** Primary Reuters/FT reports on the Big Fund's role in DeepSeek's round were found only via search snippets (May 2026 'in talks to lead'); not fetched, so the Big Fund stake remains C.
