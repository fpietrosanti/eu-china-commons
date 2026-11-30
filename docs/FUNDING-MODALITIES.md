# How China and Europe fund open source for sovereignty — qualitative analysis

*Draft frame, 3 Nov 2026. Filled from data/funding/{eu,cn}.json (qualitative fields) and the catalogue. Claims labelled fact / commitment / inference / proposal.*

> Open-source research from public sources; incomplete and correctable. Contribute: GitHub issues (label `funding-data`) or contact@eu-china-commons.eu.

## 1. Questions
1. **Who decides and who manages the money?** (ministry, agency, foundation, SOE, local bureau, EDIC)
2. **Through which instruments?** direct spending, grants, adoption subsidies, tax credits, procurement, donations via foundations.
3. **What is funded: creation, adoption or maintenance?**
4. **With which strings?** national stack, local registration, licence, security review, upstream contribution.
5. **With which sovereignty narrative?** 自主可控 / 安全可靠 / 信创 / 国产替代 vs digital sovereignty / strategic autonomy / public money public code.
6. **How open to the other side?** foreign contributors, foreign firms, international upstreams.
7. **How accountable?** published budgets, disbursement data, evaluation.

## 2. Comparison grid (first fill, 3 Nov 2026: 24 EU + 21 CN records)
| Dimension | China | EU (institutions) | EU member states |
|---|---|---|---|
| Main funders | Local industry bureaus and development-zone committees (Shenzhen, Shanghai, Wuhan East Lake, Hangzhou, Guangdong, Jiangsu); centre acts via OpenAtom (MIIT-supervised, funded by corporate donations, 100% domestic 2022–23), **no central open-source budget line found** | Commission programmes and joint undertakings: Horizon/NGI, Digital Europe, Chips JU, EuroHPC; DC-EDIC (small, mostly in kind) | Germany (Sovereign Tech Agency, ZenDiS, Prototype Fund) and France (DINUM, BlueHats) only; 23 states: nothing found (light search) |
| Dominant instrument | Prize-style grants paid after results; **adoption subsidies as % of investment** (Shenzhen 15% + 5% RISC-V; Wuhan 50% of R&D); per-device rates; venture-style fund matrices (Jiangsu) | Competitive grants, cascade funding through intermediaries (NLnet small grants) | Agency contracts for maintenance (DE); in-house development (DE openDesk, FR La Suite); small prizes (FR) |
| Stage funded | **Adoption and commercialisation** (distributions, native apps, devices); some creation (Shanghai tools, Hangzhou incubation); maintenance only in Guangdong (30% of community operating costs) | **Creation** of strategic tech (RISC-V/DARE, OpenEuroLLM) and small new projects (NGI) | **Adoption by public bodies** (openDesk, La Suite) and **maintenance** (Sovereign Tech Fund, unique in Europe) |
| Selection | Yearly local calls with review panels; awards after certification/sales/deployment | Open competitive calls; NLnet rolling open calls | Agency selection of critical projects (STA); open calls (Prototype Fund) |
| Conditions | Local registration; use of a named domestic stack (OpenHarmony, RISC-V, OpenAtom-hosted / "national open-source organisation"); payment tied to results | Open licence (NGI); co-funding (DARE, Chips JU) | Open licence; no domestic-firm requirement found |
| Sovereignty frame | Not explicit in the texts read (no 自主可控 quote found yet) — **to check** | "strategic autonomy", "digital sovereignty" in programme texts (to quote) | "digital sovereignty" (ZenDiS, STA) — to quote; "public money, public code" not found in sources |
| Openness to foreign participants | Never stated; local-registration and domestic-stack conditions exclude foreign firms in practice (inference) | Mostly unclear; NGI open to applicants worldwide (to verify) | Unclear; STA funds global upstream projects regardless of maintainers' nationality (to verify) |
| Transparency of amounts | **Only caps and rates published**; no adopted budget or disbursement found; award notices (拟资助名单) not yet collected | Envelopes published (CORDIS, calls) | Annual budgets published (DE), cumulative figures (FR) |

## 2b. First reading of the hypotheses (inference, 3 Nov)
- H1 (CN adoption vs EU creation/maintenance): **supported** by the first fill.
- H2 (CN foundations + local policy vs EU agencies): **supported**; the absence of any central budget line in China is notable.
- H3 (CN tied to named stacks, EU stack-neutral): **supported**.
- H4 (transparency asymmetry): **strongly supported**: 0 summable CN records vs 5 EU.
- H5 (different sovereignty goals): **not yet testable** — the sovereignty phrases still have to be quoted from the texts on both sides.
- Caveat: the EU side is dominated by DE and FR; 23 member states and the national budgets were not read; Chinese portals were not swept one by one.

## 3. Working hypotheses (inference, to test against the data)
- H1. China funds **adoption** of a few national stacks (openEuler, OpenHarmony, RISC-V) through local industrial subsidies and caps; Europe funds **creation and maintenance** of many independent projects through grants (NGI, Sovereign Tech Agency).
- H2. In China the money flows through **foundation donations from large firms** (OpenAtom: 100% domestic donations, 2022–2023) plus **local government industrial policy**; in Europe through **public agencies and EU programmes**.
- H3. Chinese instruments are tied to **named domestic stacks**; European ones are mostly **stack-neutral** but tied to licence/openness conditions.
- H4. Transparency is asymmetric: European budgets are published; Chinese support is mostly visible as **rates and caps**, not totals.
- H5. Both sides use **sovereignty** language, but with different goals: replacement of foreign technology (China) vs reducing dependency while staying in global upstreams (EU).

## 4. Implications for cooperation (proposal, after the data)

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-01
- **FACT (A).** China's 15th Five-Year Plan outline (published in full by Xinhua on 13 Mar 2026) commits in Chapter 13 §1 to 'advance the construction of the open-source system and improve open-source operating mechanisms', without any budget line or quantified target for open source. Source: [news.cn](https://www.news.cn/politics/20260313/085af5de5a4b4268aa7d87d90817df2f/c.html) (archived `sources/archive/www.news.cn-05805c0305.agent.html`).
- **FACT (A).** The 15th Five-Year Plan outline (13 Mar 2026) uses sovereignty language for the computing stack, not in its open-source sentence: in the compute-supply chapter it calls for 'accelerating the cultivation of an autonomous and controllable (自主可控), collaboratively operating software and hardware ecosystem'. Source: [news.cn](https://www.news.cn/politics/20260313/085af5de5a4b4268aa7d87d90817df2f/c.html) (archived `sources/archive/www.news.cn-05805c0305.agent.html`).
- **FACT (A-v).** MIIT's 'AI+Software' special action implementation plan (工信部信发〔2026〕209号, reported 11 Sep 2026) sets as a 2028 target the incubation of at least five high-quality open-source projects, and by 2030 several internationally influential open-source communities (targets, not results). Source: [bjnews.com.cn](https://www.bjnews.com.cn/detail/1789085225129692.html) (archived `sources/archive/www.bjnews.com.cn-5c21c8a6da.agent.html`).
- **FACT (A-v).** The same MIIT plan (Sep 2026) adds a non-monetary incentive: universities, research institutes and companies are to count open-source contributions in research evaluation and talent certification. It also routes OSS work through the national open-source foundation and promotes 'self-developed open-source licences' (自主开源许可协议). Source: [bjnews.com.cn](https://www.bjnews.com.cn/detail/1789085225129692.html) (archived `sources/archive/www.bjnews.com.cn-5c21c8a6da.agent.html`).
- **FACT (A-v).** The MIIT 'AI+Software' plan (Sep 2026) names no dedicated open-source budget. Its safeguards section refers only generically to using fiscal special funds for key technology R&D, infrastructure and application scenarios, plus coordination of existing funding channels and first-version software certification. Source: [bjnews.com.cn](https://www.bjnews.com.cn/detail/1789085225129692.html) (archived `sources/archive/www.bjnews.com.cn-5c21c8a6da.agent.html`).
- **FACT (B).** At the 2026 OpenAtom Open Source Ecosystem Conference (Beijing, 25 Jun 2026), MIIT Vice-Minister Xiong Jijun said China would encourage domestic firms to take part in international open-source governance and 'support the world's top open-source projects and developers to come to China to develop'. At the same event seven projects, incl. 龙蜥/Anolis and a LoongArch binary translator, signed donation agreements with the OpenAtom Foundation (reported by Xinhua). Source: [news.cn](https://www.news.cn/fortune/20260625/1a13799c33a745c9857888e16149105c/c.html) (archived `sources/archive/www.news.cn-b8eb6647a5.agent.html`).
- **FACT (A).** On 24 Nov 2026 the Bundestag adopted, in second reading and in the committee version, Einzelplan 24 (Federal Ministry for Digital and State Modernisation) for 2027. It totals €1.52 bn, about €160M more than 2026. The title 'Digitale Souveränität und Ökosysteme digitaler Innovationen', which includes the Sovereign Tech Agency, falls slightly to about €28.3M (2026: €28.65M). This is a budget appropriation, not disbursement. Source: [bundestag.de](https://www.bundestag.de/dokumente/textarchiv/2026/kw48-de-digitales-1232312) (archived `sources/archive/www.bundestag.de-7da5b6faeb.agent.html`).
- **FACT (A).** The Dutch State Secretary for Digital Economy and Sovereignty's letter to the Eerste Kamer (21 Sep 2026) lists open-source actions that come with no euro amount: support for the Commission's Tech Sovereignty Package, exploration of a national OSPO, an invitation to organisations to set up OSPOs, and development of digital commons via the Digital Commons EDIC, which the Netherlands chairs. Source: [eerstekamer.nl](https://www.eerstekamer.nl/behandeling/20260921/brief_van_de_staatssecretaris_van/document3/f=/vn18lk58uobh.pdf) (archived `sources/archive/www.eerstekamer.nl-544043f865.agent.txt`).
- **FACT (A).** NLnet's Restack fund (Horizon Europe grant agreement No. 101299072, part of the Commission's Open Internet Stack initiative) opened its second call on 3 Nov 2026 (deadline 3 Jan 2027). It will award €7M in grants of €5,000–50,000 until 2030 (committed envelope, not disbursed), and is framed explicitly as 'no digital sovereignty without putting in the actual work'. Source: [nlnet.nl](https://nlnet.nl/restack/) (archived `sources/archive/nlnet.nl-c20b4cbda5.agent.txt`).
- **FACT (A).** Chongqing's work plan for an OpenHarmony application ecosystem (渝满天星专班办〔2026〕1号, 10 Apr 2026) presents OpenHarmony and other domestic operating systems as an 'engine of autonomous innovation'. It targets 20,000 OpenHarmony developers and 10 typical application scenarios by 2027, but sets no amount: municipal departments are only to 'make coordinated use of various special funds'. Source: [jjxxw.cq.gov.cn](https://jjxxw.cq.gov.cn/zwgk_213/zcwj/qtwj/202604/W020260414558931976587.doc) (archived `sources/archive/jjxxw.cq.gov.cn-49b1f0e224.agent.txt`).
- **Not found.** Searched (zh, WebSearch + sz.gov.cn via tunnel) for Shenzhen 2025/2026 重大开源项目 拟资助项目公示 and other city award lists published after 3 Nov 2026: none found. The only recent Shenzhen MIIT award notice checked (post_13042171, 27 Oct 2026) concerns green technical renovation, not open source.
- **Not found.** Searched for OpenAtom Foundation 2024/2025 annual work report or audit report with donation income (WebSearch zh): not found. The only 2026 figure is a cumulative count of 198 donors in a June 2026 Sina report, which is already archived.
- **Not found.** Searched for the MIIT original of the 'AI+Software' plan (工信部信发〔2026〕209号) on miit.gov.cn: not retrieved. Facts rely on the full-text reprint by Beijing News (A-v), so a direct re-fetch is needed.
- **Not found.** Searched (fr) for PLF 2027 credits for DINUM / La Suite numérique / free software: no figure found in results (Assemblée/Sénat PLF 2027 documents not itemising OSS).
- **Not found.** Searched for a budget, legal basis or launch date of the EU 'Open Source Maintenance Instrument' and the EU-STF pilot after Nov 2026: none found beyond the Strategy text.
- **Not found.** Searched for a Digital Commons EDIC 2026/2027 budget or work programme (en): nothing after April 2026 found.
