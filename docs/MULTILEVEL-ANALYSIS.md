# Multi-level registry of open-source / digital-commons initiatives: EU and China

Draft v0.1, 2 November 2026. Data: [../data/initiatives.json](../data/initiatives.json) (50 records). Source URLs: [../data/new_source_urls.txt](../data/new_source_urls.txt).
Method: about 40 web calls. Chinese municipal texts for Beijing, Shanghai, Hangzhou, Shenzhen and Chongqing were read in full or in part through the r.jina.ai relay; MIIT only as a press-conference text. Many EU items rest on search summaries. Each record carries an `evidence` grade (primary / secondary / unverified). Targets are announced goals, not results, unless stated.

## (a) Overview

| Level | Records | Primary | What it contains |
|---|---|---|---|
| EU | 12 | 4 | Open Source Strategy (3 Jun 2026), Maintenance Instrument, Open Internet Stack, Commission OSPO and network, DC-EDIC (members FR, DE, NL, IT, LU; Poland full member from 1 Jan 2027; observers include Finland and Flanders from Mar 2026, Croatia and Norway from Oct 2026), EDCOM, EU-STF pilot, Interoperable Europe Act/OSOR, NGI, CRA Art. 24, Digital Europe (not researched), JRC (not researched) |
| CN-central | 11 | 6 | MIIT AI+Software plan (11 Sep 2026), 14th and 15th FYP, OpenAtom, AtomGit, Gitee, Mulan, GB/T 44272-2024 (unverified), KAIYUANSHE, OpenHarmony, RISC-V guidance (unverified) |
| EU-national | 15 | 3 | FR La Suite (+ unsourced Etalab stub), DE ZenDiS/openDesk, Sovereign Tech Agency, Deutschland-Stack, Schleswig-Holstein, IT CAD arts. 68-69 + Developers Italia, NL policy and code.overheid.nl, ES CTT, DK, EE X-Road, AT Bundesheer, BE, PL |
| CN-provincial | 12 | 7 | Beijing, Shanghai, Zhejiang, Hangzhou, Jiangsu/Suzhou, Guangdong, Shenzhen (+Longgang), Chongqing (plan + foundation), Wuhan, Hunan |

Changes to the memo found while verifying:
- MIIT says "5 or more" key projects by 2028, not "at least five". The text read does not mention SBOM, public-sector adoption or international cooperation.
- Beijing's plan was issued **24 Dec 2025**. It contains no amounts, but it has a procurement-linked instrument ("open-source first solution", support as a share of actual procurement value) and SBOMs "in principle" for fiscally funded software. The memo underplayed this.
- Shanghai: doc no. 沪府办〔2025〕33号, effective 15 Dec 2025 to 14 Dec 2028. No monetary amounts and no procurement or OSPO provisions.
  - Caution: press reports (Economic Information Daily via eastmoney, 11 Nov 2026) attribute RMB 20m (tools) and RMB 5m (projects) caps to the plan. The plan text has none. The caps rest on an oral statement at the Dec 2025 press briefing (B for the caps; see RESEARCH-REGISTER R12). Source: [finance.eastmoney.com](https://finance.eastmoney.com/a/202611113928245554.html)
- Hangzhou caps verified: RMB 1m / 500k, plus RMB 2m platform grants. Hangzhou 杭政办函〔2026〕9号, effective 27 May 2026 to 2028.
- Shenzhen: 深府办规〔2026〕1号, 15% + 5%, RMB 10m cap confirmed.
- Jiangsu: the RMB 1bn is "planned total scale"; paid-in status unstated. 16 first tenants.
- Guangdong: no document number; announced at a press conference (year not on page).
- Chongqing: milestones of 20,000 developers by 2027 (new); no amounts.
- New: Wuhan (Jan 2026), explicitly encouraging fiscally funded public-body systems on OpenHarmony (secondary source); Hunan (13 Oct 2026).
- Not found: Sichuan, Fujian, Shandong provincial open-source plans (one search; absence not proven).
- DC-EDIC membership (A): Finland and Flanders joined as observers on 3 Mar 2026 ([minutes](https://digital-commons-edic.eu/documents/governance/assembly-minutes/dc-edic-assembly-minutes-2026-03-03-public-en.pdf)); on 16 Oct 2026 the Assembly approved Poland as a full member from 1 Jan 2027 and admitted Croatia and Norway as observers ([digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-10-27-assembly-decisions/)). The Digital Commons Policy Summit report (B) counts eight observer nations ([commons.ngi.eu](https://commons.ngi.eu/2026/11/18/digital-commons-policy-summit-2026-the-eu-now-has-everything-it-needs-to-make-open-source-the-main-show)).
- The 15th FYP Outline (13 Mar 2026): the Outline commits in one sentence to build the open-source system and improve its operating mechanisms ("推进开源体系建设，完善开源运行机制", in the Digital China part). No target, budget or institution is named. Source: [news.cn](https://www.news.cn/politics/20260313/085af5de5a4b4268aa7d87d90817df2f/c.html)

## (b) Cross-level comparison

### EU vs China central

| Dimension | EU | China central |
|---|---|---|
| Core instrument | Soft law plus institutions: Strategy, DC-EDIC, EDCOM, OSPO network. Hard law at the edges: Interoperable Europe Act (equivalence-based open-source preference), CRA steward role | Industrial-policy plans (MIIT) that channel projects to one national foundation and one national platform |
| Who funds | Commission grants (NGI, EDCOM, possibly Digital Europe), Member State contributions; Open Internet Stack and the Maintenance Instrument have no amounts yet | No central amounts found in the MIIT text; funding is implicit through OpenAtom and provinces |
| Reuse logic | Reuse of public code and interoperability solutions (portal, OSPO network, procurement guidelines, EUPL) | Reuse of code, models and datasets on AtomGit; reuse as hosting/discovery, not as administrative duty |
| Creation vs maintenance | First explicit maintenance tools: Maintenance Instrument, EU-STF pilot, dependency mapping, CRA stewards | Creation and incubation dominate (key projects, incubation, projects count). Maintenance is not a named instrument in the texts read |
| Governance | Multi-state consortium, subsidiarity, neutrality criteria | One national foundation (OpenAtom) acts as steward and platform owner; independence not assessed |
| Public-sector demand | Procurement guidelines and open-source-first language (weak per CNLL) | Not addressed in the MIIT text read; left to provinces |
| Place in the top plan | Open Source Strategy COM(2026) 503 | 15th FYP Outline has one line: "推进开源体系建设，完善开源运行机制". A principle only; the instruments are in MIIT plans |
| Standards | Not compared in this registry | GB/T 44272-2024 (licence framework), GB/T 43848-2024 (open-source code security) and GB/T 48110-2026 (technical requirements for open-source AI model platforms; TC28/SC42; OpenAtom among the drafters; publication date not shown). Source: [std.samr.gov.cn](https://std.samr.gov.cn/gb/search/gbDetailed?id=2ACFE99EAA38FAE1E06397BE0A0AD0BA) |

### EU national vs China provincial

| Dimension | EU member states | Chinese cities/provinces |
|---|---|---|
| Typical instrument | Platform or institution run by the administration (La Suite, openDesk, code.overheid.nl, CTT), legal duty to publish (IT art. 69, NL "open unless") | Quantified ecosystem targets plus subsidy: project awards (Hangzhou), community operating-cost share (Guangdong), adoption subsidy (Shenzhen), funds (Jiangsu) |
| Who funds | Central government budgets; DINUM seeks ministry contributions; ZenDiS federal; STA federal | City/province budgets; Jiangsu mixes public money and investor funds (announced) |
| Reuse logic | Reuse **between administrations** (same code deployed in many bodies; Docs co-developed FR/DE) | Reuse mostly **between firms and communities** (national hosting required for Hangzhou award); public-sector reuse appears only in Beijing (SBOM, donation to platforms) and Wuhan/Longgang/Chongqing (OpenHarmony systems) |
| Demand side | Sovereignty-driven migration (FR Visio 2027, SH LibreOffice, DK, AT) | Industrial upgrade subsidies (Shenzhen), public-body IoT systems (Wuhan, Chongqing) |
| Maintenance | STA (DE) is the only mature example; most MS programmes build and migrate | Guangdong cost share is the closest analogue; no maintainer-level fund seen |
| Transparency | Usage figures often press/vendor claims, critics exist (Cour des comptes). DE: the federal answer of 5 Nov 2026 (Drs. 21/9020) gives EUR 3,676,484.75 for Deutschland-Stack work in 2025-26 but does not say how much of the Stack is open source ([dserver.bundestag.de](https://dserver.bundestag.de/btd/21/090/2109020.pdf)) | Targets only; achieved results rarely reported |

A recurring pattern: Europe's strength is **administration-to-administration reuse and law**; China's is **fast, quantified, multi-instrument local programmes**. Neither side evidences independent outcome data. INFERENCE: The German Bundestag answer is a written parallel to the Chinese "targets only" pattern: both sides state architecture goals without measuring the open-source share.

## (c) Pairings

| EU / EU-national | China | Fit | Why |
|---|---|---|---|
| EU-01 Strategy | CNC-01 MIIT AI+Software | partial | Both make open source industrial/sovereignty infrastructure. EU stresses public administration and maintenance; MIIT stresses incubation and AI |
| EU-05 DC-EDIC | CNC-04 OpenAtom | partial | Stewardship institutions; very different mandate (consortium of states vs. non-profit foundation) |
| EU-12 EU-STF, EUN-DE-02 STA | CNP-HZ, CNP-GD, CNP-JS | weak | Money for open-source work. Hangzhou pays one-off incubation awards, Guangdong pays community operating costs, Jiangsu is venture finance. None funds maintainers of third-party dependencies. The EU-STF pilot is so far 1.0-1.5 FTE of STA staff time inside EDCOM, not a fund (A, DC-EDIC minutes 3 Mar 2026) |
| EUN-NL-01, EUN-IT-01 | CNP-BJ | partial | Only Beijing couples procurement and SBOM with open source in a public text |
| EU-09 CRA / E6 dependency intelligence | CNP-BJ, CNP-SH (SBOM) | partial | Both lean on SBOMs; legal force differs (EU regulation vs municipal plan) |
| EUN-FR-01, EUN-DE-01 workspace suites | CNP-SZ-LG, CNP-WH, CNP-CQ (OpenHarmony in government systems) | weak | Same goal (government systems on open base) but an OS/IoT base is not a document and messaging suite |
| EU-04 OSPO network | CNP-BJ open-source promotion centres | weak | Functional similarity (advice, assessment), no network |

**Pairing is impossible** for: the Interoperable Europe Act (no Chinese interoperability-sharing law found), CAD art. 69 and ENI-style mandatory publication (the earlier OFE-based finding of no formal public-administration reuse policy still holds at national level), the Collaborative Workspace flagship (E5, no equivalent, as in the memo), NGI-type micro-grants (nothing comparable found), CRA stewards (no Chinese legal category found).

## (d) Bridge opportunities at operational level

All are research or evidence exchanges. None implies funding or endorsement, and each is subject to the constraints in memo §8.

| # | Bridge | Level | Actors | Why feasible |
|---|---|---|---|---|
| 1 | Procurement and SBOM comparison note | EU-national / CN-provincial | Beijing EITB, NL BZK OSPO, Italy AgID | Beijing's text is public and quantifiable; NL and IT have written duties. A desk comparison needs no agreement |
| 2 | Maintenance-funding design comparison | EU / CN-provincial | EU-STF pilot, Sovereign Tech Agency, Hangzhou, Guangdong, OpenAtom | Both sides publish caps/rates; compare grant, cost-share and venture designs and what each leaves unfunded |
| 3 | Public-body OpenHarmony vs open-suite deployments: lessons on adoption barriers | EU-national / CN-provincial | DINUM, ZenDiS, Longgang, Wuhan | Shared problem (moving administrations off proprietary stacks); Cour des comptes critique and Longgang pilot give contrasting evidence. Not a technical exchange |
| 4 | Shared vocabulary for "digital commons" and ownership/non-capture rules | EU / CN-provincial | DC-EDIC (E3), Shanghai Open Source Association, KAIYUANSHE | Shanghai's association already uses digital-commons language; start from the declaration text once obtained. INFERENCE: the widening DC-EDIC membership makes the EDIC, not the Commission, the EU-side counterparty for operational exchanges |
| 5 | Common reading of state-of-open-source reports | EU / CN-central | E3 State of Digital Commons, KAIYUANSHE China Open Source Report, JRC, OSOR | Both publish; compare metrics and definitions to avoid reading Chinese figures as European-style indicators |
| 6 | Licence and compliance mapping | EU / CN-central | Interoperable Europe/EUPL, OpenAtom, Mulan, GB/T 44272 | Mulan PSL v2 is OSI-approved; EUPL compatibility analysis is a bounded legal task. First verify GB/T 44272 |
| 7 | Eclipse-OpenAtom channel as existing neutral venue | EU / CN-central | Eclipse Foundation, OpenAtom, Oniro | Agreements and sister-project mechanism already exist (S25-S28) |
| 8 | Critical-dependency and project-health metrics | EU / CN-central | E6 dependency intelligence, JRC, OpenAtom/AtomGit, X-lab | Open-data metrics are public; method comparison avoids sharing sensitive data |
| 9 | Conference-level exchange on project-count targets vs outcomes | EU-national / CN-provincial | Italy Developers Italia, Zhejiang, Shanghai | Italy's catalogue gives measured counts, Shanghai/Zhejiang give targets; compare target design and measurement |
| 10 | Education and contribution-credit practice | EU-national / CN-provincial | Austria/Bundesheer upstream contributions, Zhejiang evaluation rules, Chongqing curricula | Zhejiang credits contributions in appraisal; European public bodies could test equivalent practice |
| 11 | X-Road and similar cross-border platforms vs Chinese multi-jurisdiction platforms | EU-national / CN-provincial | NIIS, Shanghai/Hangzhou platforms | Governance of jointly run open platforms; weak evidence on the Chinese side, so scoping first |
| 12 | Open Internet Stack vs AtomGit catalogue design | EU / CN-central | Commission, OpenAtom | Both build a catalogue/hosting layer; compare openness, mirroring and exit rules (mirroring is in the EU Strategy) |

Priority for next work: 1, 2, 4. They rely on published texts, need no data sharing, and match E2, E6/E7 and E3.

## (e) Gaps and unknowns

- **Not verified or not found:** GB/T 44272-2024 (title seen only in a listing); CAC and other ministries (nothing found); national RISC-V guidance; Sichuan, Fujian, Shandong; Jiangsu fund paid-in status; Shanghai declaration text; Etalab/French legal base; German OZG; Spain after 2025; Denmark 2026; Estonia, Poland, Belgium country reports (summary only); Digital Europe and JRC (not researched); art. 68 CAD text.
- **EU budgets:** no amount for the Maintenance Instrument or Open Internet Stack; the EUR 2bn / seven years figure is secondary. EDCOM (ZenDiS, MinBZK, DINUM, STA under the DC-EDIC) has a maximum budget of EUR 5.37m of expenses, 50% covered by the Commission, over 24 months; the EU-STF pilot inside it has 1.0-1.5 FTE of STA staff and no separate fund (A). Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/documents/governance/assembly-minutes/dc-edic-assembly-minutes-2026-03-03-public-en.pdf) EU-STF start date conflicts (March vs June 2026).
- **Chinese texts read through secondary reports:** Zhejiang, Jiangsu, Guangdong, Wuhan, Hunan. Official texts would be needed for quotation.
- **Outcome evidence:** neither side offers independent results. Chinese items are almost all targets; French and German adoption figures come from the operators.
- **Structural:** Chinese public-administration reuse remains an open question; Wuhan, Longgang and Chongqing suggest OpenHarmony pilots rather than a reuse regime. Revisit the OFE finding that there is no formal policy.
- **Cautions** (memo §8): export controls, data transfer, dual-use, political sensitivity. Nothing here is an agreed position of the DC-EDIC.

## Round 2 findings (2026-11-02)

Light pass (about 15 searches/fetches). Catalogue now 56 records (added CNC-12..15, CNP-HB-WH, EU-13); notes appended to EU-01, EU-05, CNP-BJ/ZJ/HN.

- **Shanghai September 2026 declaration (priority 1): not found.** Chinese and English searches return only the Dec 2025 Shanghai open-source plan and the 12 Sep 2026 Pudong Innovation Forum. Treat the declaration, including its title, as unconfirmed until a primary text appears. Listed in data/cn_vpn_needed.txt.
- **15th FYP Outline:** Xinhua published the full text on 13 Mar 2026 (18 parts incl. Digital China); the fetched page held only the part list, so no 开源 passage could be confirmed or ruled out. *Resolved 2 Dec 2026 (review 7 Dec): the full text contains one open-source sentence; see Changes list.*
- **MIIT:** 4 Sep 2026 AI SME start-up plan 2026-28 (AtomGit, funds for open-source projects); 13 Jan 2026 industrial-internet platform plan (open-source ecosystem goal); on 20 Jul 2026 MIIT said an "AI+software" action plan is coming and 50+ projects are incubating at the national foundation. No joint MIIT/NDRC open-source document found.
- **GB/T 44272-2024: verified** on the SAMR openstd listing (current; published 2024-08-23; effective 2025-03-01). Full text not read.
- **SASAC (new):** Huanxin AI open-source community v2.0, July 2026, China Mobile-led; Feb 2026 directive to central SOEs on open-source communities. Figures are press-only. CAC, MOST, MOE: nothing found.
- **Public-administration reuse:** only secondary English reports on replacing government Windows with Kylin/UOS (openEuler/openKylin as upstreams); no official source, nothing on code sharing between agencies. The no-formal-reuse-regime finding stands.
- **Provinces:** Wuhan (4 OpenHarmony OS, 100k developers by 2027) and Hunan (doc no. 湘制造强省办〔2026〕7号, 13 Oct 2026: 100 scenes, 50k developers by 2028) now have dated targets, still secondary. Sichuan/Chengdu, Fujian, Shandong: nothing found.
- **EU:** strategy is COM(2026) 503. No official budget for the Maintenance Instrument or Open Internet Stack; EUR 350m for an EU-STF is a study/advocacy figure. DC-EDIC (FR, DE, NL, IT, LU; Paris; director from 1 Apr 2026) has no published budget; a Digital Europe EDIC Support Hub call exists (EUR 1m ceiling per an aggregator, to check). CRA: non-binding guidance C(2026) 5252 of 27 Jul 2026 covers FOSS; no separate steward act; reporting duties from 11 Sep 2026, main duties 11 Dec 2027. EU OSPO and EU-STF start date: not researched.
- **Catalogue upgrades (priority 8):** not done beyond the above, for budget reasons.

## Round 4 counts (2026-11-02)
Registry now **62 records, 41 primary (66%)**. Upgrades and additions are listed in docs/CATALOGUE-VERIFICATION-NOTES.md (Round 4).

| Level | Primary | Secondary | Unverified | Total |
|---|---|---|---|---|
| EU | 10 | 2 | 1 | 13 |
| China central | 7 | 5 | 3 | 15 |
| EU member states | 13 | 3 | 2 | 18 |
| Chinese provinces / cities | 11 | 5 | 0 | 16 |

Guangdong/Guangzhou finding: provincial and municipal bodies have shipped HarmonyOS versions of government apps (Yue Zhengyi Aug 2025, Sui Hao Ban Sep 2025; facts) and Guangzhou commits to converting government terminals by 2028 (commitment). The sources say HarmonyOS, not OpenHarmony; the open-source link is an inference.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-09
- **FACT (B).** On 28 Nov 2026, at the 2026 OpenHarmony Technical Conference in Nanjing, the city released the 'Nanjing OpenHarmony Agent Development Action Plan (2026-2028)' with nine key tasks and targets for end-2028 of 10+ benchmark OpenHarmony agent scenarios, 100+ ecosystem firms and ecosystem revenue above RMB 100bn; these are targets, and the plan text itself was not found (press report only). Source: [yzwb.net](https://www.yzwb.net/news/jiangsu/nanjing/202611/t20261128_417263.html) (archived `sources/archive/www.yzwb.net-9df0e87855.agent.html`).
- **FACT (B).** Together with the Nanjing plan (28 Nov 2026) the city published ten OpenHarmony scenario fields: metro, urban construction, industry, culture and sports, health, education, policing, water, power and smart parks. Several are public-service domains, so this is a public-sector demand lever like those in Wuhan, Longgang and Chongqing. Source: [yzwb.net](https://www.yzwb.net/news/jiangsu/nanjing/202611/t20261128_417263.html) (archived `sources/archive/www.yzwb.net-9df0e87855.agent.html`).
- **FACT (C).** In his speech at the same conference (28 Nov 2026) Nanjing's mayor said the city has 10 firms that are core contributors to the OpenHarmony main repository, more than 150 foundation-certified products and ecosystem-firm revenue of RMB 78.8bn, and announced use of a Nanjing Open Source Ecosystem Promotion Centre; these are self-reported municipal figures. Source: [m.c114.com.cn](https://m.c114.com.cn/w3542-1321814.html) (archived `sources/archive/m.c114.com.cn-f25dca4514.agent.html`).
- **FACT (A).** Annex I of the EU Open Source Strategy COM(2026) 503 (3 Jun 2026; Council doc 10220/26 ADD 1, 4 Jun 2026) sets a monitoring framework of 14 KPIs with no numeric targets. One KPI is the operational establishment of a 'European Digital Public Infrastructure Foundation' and the number of projects, Member States and contributors under its stewardship; no establishment of this foundation was found as of 9 Dec 2026. Source: [data.consilium.europa.eu](https://data.consilium.europa.eu/doc/document/ST-10220-2026-ADD-1/en/pdf) (archived `sources/archive/data.consilium.europa.eu-a55679eacd.agent.pdf`).
- **FACT (A).** Annex II of COM(2026) 503 (3 Jun 2026) states that the Next Generation Internet initiative, launched in 2018, mobilised about EUR 190 million through Horizon 2020 and Horizon Europe and funded more than 1,700 grass-root projects, and that current NGI projects will be concluded by 2027. Source: [data.consilium.europa.eu](https://data.consilium.europa.eu/doc/document/ST-10220-2026-ADD-1/en/pdf) (archived `sources/archive/data.consilium.europa.eu-a55679eacd.agent.pdf`).
- **FACT (A).** MIIT's 'AI+Software' action plan (工信部信发〔2026〕209号, 2 Sep 2026, official text) asks universities, research institutes and firms to count open-source contributions in research evaluation and talent recognition, and to explore open-source contribution as a key indicator for identifying high-quality software SMEs. It also sets a 2030 goal of 'several internationally influential open-source communities' and contains no SBOM provision. Source: [gov.cn](https://www.gov.cn/zhengce/zhengceku/202609/P020260911688449695690.pdf) (archived `sources/archive/www.gov.cn-453effa1f7.agent.txt`).
- **FACT (B).** Hangzhou's Xihu district counts open-source contributions, community influence and practical results in its talent-identification system ('community recognition, government acknowledgement'), with 50+ candidates for district F-class AI talent; the Zijingang science city lets one-person companies exchange open-source contributions for office space (report of 13 Nov 2026). Source: [hznews.hangzhou.com.cn](https://hznews.hangzhou.com.cn/jingji/content/2026-11/13/content_9371104.htm) (archived `sources/archive/hznews.hangzhou.com.cn-bb2109577c.agent.html`).
- **Not found.** National Informatization 15th FYP (中央网信委, Oct 2026): the CAC full-text PDF at a new URL (cac.gov.cn/rootimages/uploadimg/1794509046730333/1794509046730333.pdf) returned 404 on 9 Dec 2026 (residential tunnel down, not used); the cac.gov.cn release page (c_1794509044378569) and a 21st Century Business Herald explainer (m.sfccn.com, 27 Oct 2026) contain no 开源. Open-source content still unverified.
- **Not found.** Nanjing plan official text: searched (zh) for 南京市开源鸿蒙智能体发展行动计划 on news and government sites; only press reports found (yzwb, 10jqka, eastmoney, cls). nanjing.gov.cn not fetched (blocks datacenter IPs per DIRECTORY-CN; tunnel down).
- **Not found.** New Chinese central or provincial open-source documents from 2 to 9 Dec 2026: searched (zh) for MIIT notices, State Council/General Office opinions, 若干措施 by municipal general offices, and Sichuan/Shandong/Anhui/Fujian plans; none found. Checked Chongqing 渝府办发〔2026〕43号 (Aug 2026): no 开源. The Dec 2026 Central Economic Work Conference had not yet been held/reported at search time.
- **Not found.** Outcome data for Chinese municipal open-source subsidies: searched (zh) for Hangzhou and Shenzhen (深府办规〔2026〕1号) award or 拟资助 lists for open-source projects; none found (Shenzhen lists Sep-Dec 2026 contain no open-source items). Chapter statement 'targets only' stands.
- **Not found.** EU level since 2 Dec 2026: searched (en) for publication of the EU open-source solutions catalogue or procurement guidance, an Open Source Maintenance Instrument call, the CRA Art. 25 voluntary-attestation delegated act, Council conclusions of the Dec 2026 Telecom Council, and DC-EDIC news; nothing new found. The 'European Digital Public Infrastructure Foundation' appears only in the Strategy annex.
- **Not found.** EU member states since 2 Dec 2026: searched (fr/de/nl/da/it) DINUM/circulaire, openDesk/ZenDiS, Deutschland-Stack, Schleswig-Holstein, Rijksoverheid Kamerbrief, Danish Digital Ministry, AgID/Developers Italia; no new Dec 2026 primary items. Lead not verified: press (cybernews, borncity) reports the Danish Digital Ministry dropped its Collabora/LibreOffice pilot in early 2026 (Feb vs spring dates conflict); a primary source should be sought before the chapter's DK entry is updated.

### 2026-12-02
- **FACT (A).** China's 15th Five-Year Plan Outline (full text published by Xinhua on 13 Mar 2026) contains an explicit open-source sentence in the Digital China part: 'advance the construction of the open-source system and improve open-source operating mechanisms', with no target or budget attached. Source: [news.cn](https://www.news.cn/politics/20260313/085af5de5a4b4268aa7d87d90817df2f/c.html) (archived `sources/archive/www.news.cn-05805c0305.agent.html`).
- **FACT (A).** On 5 Nov 2026 the German federal government told the Bundestag (Drs. 21/9020) that EUR 3,676,484.75 was provided in 2025-2026 for conceptual, organisational and architectural work on the Deutschland-Stack; it said the Stack was not planned in 2024. Source: [dserver.bundestag.de](https://dserver.bundestag.de/btd/21/090/2109020.pdf) (archived `sources/archive/dserver.bundestag.de-a61abcd627.agent.pdf`).
- **FACT (A).** In the same answer (5 Nov 2026) the German government declined to state to what extent the Deutschland-Stack is based on open-source software, saying a complete list of components is not possible; reuse by third parties is to run through a curated market access with open source as one criterion, and code is published on openCode. Source: [dserver.bundestag.de](https://dserver.bundestag.de/btd/21/090/2109020.pdf) (archived `sources/archive/dserver.bundestag.de-a61abcd627.agent.pdf`).
- **FACT (A).** The DC-EDIC Assembly minutes of 3 Mar 2026 state that EDCOM (ZenDiS, MinBZK, DINUM and Sovereign Tech Agency under the DC-EDIC umbrella) has a maximum budget of EUR 5.37m of expenses, 50% covered by the European Commission; its timeline was shortened from 36 to 24 months. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/documents/governance/assembly-minutes/dc-edic-assembly-minutes-2026-03-03-public-en.pdf) (archived `sources/archive/digital-commons-edic.eu-e23ac18758.agent.pdf`).
- **FACT (A).** At the same 3 Mar 2026 meeting Germany proposed the EU Sovereign Tech Fund pilot as part of EDCOM; the Sovereign Tech Agency committed 1.0-1.5 FTE, and no separate Assembly decision was required. This is a staffing commitment, not a fund size. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/documents/governance/assembly-minutes/dc-edic-assembly-minutes-2026-03-03-public-en.pdf) (archived `sources/archive/digital-commons-edic.eu-e23ac18758.agent.pdf`).
- **FACT (A).** On 16 Oct 2026 (announced 27 Oct) the DC-EDIC Assembly approved Poland's accession as a full Member State effective 1 Jan 2027 and admitted Croatia and Norway as observers. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-10-27-assembly-decisions/) (archived `sources/archive/digital-commons-edic.eu-35ab140a4d.agent.html`).
- **FACT (B).** At the Digital Commons Policy Summit (Brussels, 12 Nov 2026) the Commission presented four Open Internet Stack projects (OIS REBASE, OIS HUB, INCLUDE, EURO 3C) and listed next steps of the Open Source Strategy, including a catalogue of open-source solutions, procurement guidance and a voluntary assessment framework; these are announcements, not delivered results. Source: [commons.ngi.eu](https://commons.ngi.eu/2026/11/18/digital-commons-policy-summit-2026-the-eu-now-has-everything-it-needs-to-make-open-source-the-main-show) (archived `sources/archive/commons.ngi.eu-4f1881fffe.agent.html`).
- **FACT (B).** On 10 Nov 2026, at the OSCAR open-source industry conference organised by CCSA and CAICT, CAICT set up an expert group on open-source AI infrastructure software and published new 'trusted open source' assessment results, including conformity tests against the SOSS open-source security national standard. Source: [news.cn](https://www.news.cn/tech/20261111/22f4aa8f817e49df832f72f783d01735/c.html) (archived `sources/archive/www.news.cn-6765e3be3c.agent.html`).
- **FACT (A).** As of 2 Dec 2026 the SAMR standards platform lists national standard plan 20243672-T-469 'Artificial intelligence: technical requirements for open source model platform' as published as GB/T 48110-2026 (TC28/SC42), with the OpenAtom Foundation among the drafting units; a related plan 20264767-T-469 on AI-model open-source security guidance is listed. Publication date not shown on the page read. Source: [std.samr.gov.cn](https://std.samr.gov.cn/gb/search/gbDetailed?id=2ACFE99EAA38FAE1E06397BE0A0AD0BA) (archived `sources/archive/std.samr.gov.cn-7deae4e7d2.agent.html`).
- **FACT (C).** On 30 Oct 2026 OSChina (开源中国), a major Chinese code-hosting and open-source platform firm, moved its headquarters to Zhangjiang, Pudong (Shanghai), as reported by press on 11 Nov 2026. Source: [finance.eastmoney.com](https://finance.eastmoney.com/a/202611113928245554.html) (archived `sources/archive/finance.eastmoney.com-f834319300.agent.html`).
- **Not found.** Searched (zh) for the full text of the National Informatization 15th FYP (中央网信委, Oct 2026) to check for 开源 passages: the CAC PDF URL returns 404 directly and via the residential tunnel; the official release summaries on cac.gov.cn, news.cn and secrss.com do not mention 开源. Open-source content of this plan remains unverified.
- **Not found.** Searched (zh) for new provincial open-source plans issued Oct-Nov 2026 (Sichuan, Shandong, Fujian, Anhui; OpenHarmony 实施方案 by municipal general offices): none found beyond Beijing, Shanghai, Wuhan, Chongqing, Hunan already recorded. Searched MIIT notices Nov 2026: no open-source-specific document; only standards and the 新一代通信网 plan.
- **Not found.** Tried to upgrade Wuhan (武政办〔2026〕3号) from secondary to primary: wuhan.gov.cn pages render the body by JavaScript and the jxj.wuhan.gov.cn PDF and HTML links return 404 (direct and via tunnel). Still secondary.
- **Not found.** Searched (en/de) for a Nov 2026 Deutschland-Stack or IT-Planungsrat decision and for EU-STF pilot calls or contracted dependencies: none found; the pilot has no published call or project list as of 2 Dec 2026. Shanghai Sept 2026 open-source declaration: still not found (zh search returns only the UNESCO-Shanghai innovation-cities declaration of 12 Sep 2026, which is not about open source).
