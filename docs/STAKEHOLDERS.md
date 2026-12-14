# STAKEHOLDERS — outreach map

Source of truth: [../data/stakeholders.json](../data/stakeholders.json) (133 entries; 111 in the first draft, 22 added on 2 Nov 2026). Built from the audience map (METHODOLOGY Part II) plus the brief; **no invitations are sent**.

**Status: first draft, partly checked.** 15 of 133 entries are `verified: true` (official page fetched on 2026-11-02 and organisation name matched; fields `verified_source`, `verified_date`); all others remain `false`. Websites and contact pages come from prior knowledge and have not yet been checked entry by entry (`verified: false`). Entries marked "to confirm" (APELL, China Chamber to the EU) needed identity checks. Both identities were confirmed on 2026-12-03 (A, see Updates): APELL is 'The European Open Source Software Business Association' ([apell.info](https://apell.info/)); the China Chamber of Commerce to the EU (CCCEU) is registered in Brussels under enterprise number 0702.779.549 ([CBE register](https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?ondernemingsnummer=0702779549&lang=en)). The JSON entries fd-apell and dp-ccceu still carry the old name and websites until the data file is edited. The CCCEU website is still unknown (all candidate domains timed out on 2026-12-03); it is for the China VPN queue. Run a link check before any outreach.

## Counts
| side | n |
|---|---|
| EU | 75 |
| CN | 52 |
| global | 6 |

| level | n |
|---|---|
| EU | 11 |
| diplomacy | 10 |
| member-state | 33 |
| region | 3 |
| CN-central | 9 |
| CN-provincial | 11 |
| foundation | 17 |
| community | 9 |
| media | 1 |
| company | 20 |
| academia | 9 |

Priority 1: 31, priority 2: 34, priority 3: 68.

## First wave (priority 1)
| id | name | level | country | lang |
|---|---|---|---|---|
| eu-cnect | DG CNECT (Commission, Communications Networks, Content and Technology) | EU | EU | EN |
| eu-digit-ospo | European Commission OSPO / DG DIGIT | EU | EU | EN |
| eu-interop | Interoperable Europe / OSOR | EU | EU | EN |
| eu-dcedic | Digital Commons EDIC (Director and Advisory Board) | EU | EU | EN |
| eu-ngi | Next Generation Internet (NGI) / NLnet | EU | EU | EN |
| ms-fr-dinum | DINUM (Interministerial Digital Directorate) | member-state | FR | FR/EN |
| ms-de-zendis | ZenDiS (Centre for Digital Sovereignty) | member-state | DE | EN/DE |
| ms-de-sta | Sovereign Tech Agency | member-state | DE | EN |
| ms-nl-minbzk | Dutch Ministry of Interior (Open Source Programme Office / Digital Government) | member-state | NL | EN/NL |
| ms-it-agid | AgID (Agency for Digital Italy) | member-state | IT | IT/EN |
| ms-it-dtd | Department for Digital Transformation | member-state | IT | IT/EN |
| reg-sh | Schleswig-Holstein (Digital Ministry) | region | DE-SH | DE/EN |
| reg-bcn | Barcelona City Council (Digital Commons) | region | ES-CT | EN |
| cn-miit | Ministry of Industry and Information Technology | CN-central | CN | ZH |
| cn-cesi | China Electronics Standardization Institute | CN-central | CN | ZH |
| cn-caict | China Academy of Information and Communications Technology | CN-central | CN | ZH |
| cn-sh | Shanghai Municipal Commission of Economy and Informatisation | CN-provincial | Shanghai | ZH |
| cn-gd | Guangdong Department of Industry and Information Technology | CN-provincial | Guangdong | ZH |
| fd-eclipse | Eclipse Foundation | foundation | EU (BE) | EN |
| fd-lfe | Linux Foundation Europe | foundation | EU | EN |
| fd-ofe | OpenForum Europe | foundation | EU | EN |
| cm-openatom | OpenAtom Foundation | foundation | CN | ZH/EN |
| cm-kaiyuanshe | KAIYUANSHE (Open Source Society of China) | community | CN | ZH/EN |
| cm-ccf-odc | CCF Open Source Development Committee | community | CN | ZH |
| cm-oschina | OSChina | media | CN | ZH |
| cm-gitee | Gitee and OSS-Compass | community | CN | ZH |
| co-bitergia | Bitergia | company | ES | EN |
| co-huawei | Huawei (open-source office) | company | CN | EN/ZH |
| ac-merics | MERICS | academia | DE | EN |
| ac-ofa | OpenForum Academy | academia | EU | EN |
| ac-xlab | ECNU X-lab (Open Source) | academia | CN | ZH/EN |

## Outreach notes
- **Need Chinese (ZH) materials:** 36 entries (CN-central, CN-provincial, CN communities, most CN companies). Use the ZH brief in official register for ministries, community register for KAIYUANSHE, OSChina, Gitee.
- **Need an intermediary (do not cold-contact):** Chinese ministries and provincial bureaus (MIIT, CAC, NDRC, MOST, MOFCOM, SASAC, provincial bureaus): go via KAIYUANSHE, CCF ODC, CAICT, ECNU X-lab, OpenAtom, or the EU Delegation / Chinese Mission. Chinese embassies and the mission: via EEAS or national contacts. Chinese state websites mostly list no generic email; contact_channel is the site's own contact or home page, to be completed by a trusted partner.
- **EU institutions:** official contact forms; for DC-EDIC and EDCOM go through DG CNECT and the Advisory Board secretariat. DC-EDIC has its own website with a contact page ([digital-commons-edic.eu/contact](https://digital-commons-edic.eu/contact/), seat in Paris; A, fetched 2026-12-03).
- **EDCOM cluster:** EDCOM is the EU-co-funded project in which the EU Sovereign Tech Fund pilot is implemented; its consortium partners are the Sovereign Tech Agency, DC-EDIC, ZenDiS, DINUM and MinBZK (A, [digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-11-10-eu-sovereign-tech-fund-survey/)). All five are first-wave entries (ms-de-sta, eu-dcedic, ms-de-zendis, ms-fr-dinum, ms-nl-minbzk). Approach them together as one cluster, not separately.
- **DC-EDIC Advisory Board:** the Assembly of 16 October 2026 appointed an eleven-member Advisory Board (A, [digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-10-27-assembly-decisions/)). Several members come from organisations already in the map (NLnet, Eclipse Foundation, Matrix.org/Element, Wikimedia Deutschland, DPGA, Apache Software Foundation). Inference: they are possible warm intermediaries. Names and roles are in the public source; record them only as role + name, per the GDPR section.
- **Member states:** prefer OSPO or digital-agency generic channels; pair each with the matching provincial case ("Beijing <-> Netherlands"). All 27 member states are now covered (BG, HR, CY, GR, HU, IE, LV, LT, MT, RO, SK, SI added 2 Nov 2026; SI: the digital portfolio now sits in the Ministry of the Interior and Public Administration; confirmed on 2026-12-03, when the old Ministry of Digital Transformation URL redirected to [that ministry's page](https://www.gov.si/en/state-administration/ministries/ministry-of-the-interior-and-public-administration/) (A); the JSON entry ms-si-mnzjt still uses the old URL).
- **Companies:** use corporate open-source offices, not sales contacts.

## GDPR and approvals
Only institutional channels (generic pages, forms, press offices) are stored. No personal emails, phone numbers, or private social accounts. Named office-holders may be added later only as role + name with a public source. **Every invitation requires Fabio's explicit approval before sending.**

## Link check (automated, 2 Nov 2026)
Home pages reached with HTTP 2xx/3xx: 39 of 111 (field `web_http` in the JSON). Failures are mostly timeouts or bot-blocking from a bulk check (code 0), plus a few 403/404/412 (eu-digit-ospo, eu-itre, ms-fi-dvv, cn-caict, cn-js). They are **not** proof the sites are wrong. Re-check from a normal browser, and from the server for the Chinese sites (see CN-VPN-QUEUE), before any outreach. Pages in contact_channel were not individually fetched.

## Link check (2026-11-02, from the EU server, no tokens)
214 URLs checked (tools/linkcheck.sh): **160 OK (200)**, 22 not found (404), 19 unreachable (timeout or geo-block), 9 blocked (403), 4 other. Failures are in data/stakeholders_linkcheck_fail.tsv. The 404s need the URL corrected; the timeouts on Chinese sites go to the China VPN queue. **A reachable URL does not mean the entry is verified:** organisation, role and contact channel still have to be checked before any outreach.

## Second pass (2026-11-02)
- **404 fixes:** 21 contact or home URLs corrected (EC DIGIT, EEAS, EU Delegation China, ENISA, CoR, ZenDiS, BMDS, Sovereign Tech, Digital Austria, Digst, DIGG, Schleswig-Holstein, LF Europe, TDF, Wikimedia Europe, OSChina, Element, XWiki, IONOS, OVHcloud, Bruegel, EU Chamber). Where no dedicated contact page was found the home page is used.
- **needs_vpn (10):** cn-cesi, cn-caict (412), cn-zj, cn-cq, cn-hn, cm-chance, cm-sh-osa, cm-copu, cn-sz, cn-hz. See CN-VPN-QUEUE.
- **403 kept (site exists, bot-blocked):** digital-strategy.ec.europa.eu, JRC, digital.gouv.lu, dvv.fi, Barcelona, FSFE, OSI; new entries ms-gr-mindigital, ms-lt-vssa, ms-mt-mita, ms-ie-ogcio, ms-bg-meu are likewise unverified because the check was blocked.
- **Unreachable, no fix found (field `link_note`):** apell.eu, cccceu.eu, digitalnicesko.gov.cz.
- **Cross-reference additions (from initiatives.json and catalogue-verified.json):** Federal Ministry of Defence DE, SPRIND, Danish Ministry of Digital Affairs, Spanish territorial ministry, Decidim Association, SAMR/SAC, Shenzhen, Hangzhou, Wuhan, China Mobile.
- **Verified (15):** ms-hr-mpudt, ms-cy-dmrid, ms-hu-dke, ms-lv-varam, ms-ro-adr, ms-sk-mirri, ms-si-mnzjt, ms-de-bmvg, fd-sprind, ms-dk-digmin, ms-es-mptfp, co-decidim, cn-samr, cn-wh, co-chinamobile. Verification = official home page returned 200 and contained the organisation's name; the contact page itself was not always fetched.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-14
- **FACT (A).** OpenAtom's official notice (published 3 December 2026) states that, with the consent of MIIT and the approval of the Ministry of Civil Affairs, the 开放原子开源基金会 was renamed 开放原子国际开源基金会 (OpenAtom International Foundation), with the new name in use since 2 December 2026. This confirms the approving bodies and the effective date, which the 7 Dec review left open. Source: [openatom.cn](https://openatom.cn/journalism/detail/xKVoybb6JCu9) (archived `sources/archive/openatom.cn-f18dd70d00.agent.html`).
- **FACT (C).** In a speech at the 2026 Tongminghu Forum (Beijing Yizhuang, 3 December 2026), OpenAtom's chair said 84 projects had passed TOC review, 64 were in incubation and 2 had graduated, and that the foundation has an open-source security committee in its governance structure. These are self-reported figures. Source: [openatom.cn](https://openatom.cn/journalism/detail/PYnUkeOubwB0) (archived `sources/archive/openatom.cn-7b1938cf4d.agent.html`).
- **FACT (C).** On 2026-12-14 OpenAtom's home page listed, among its 'application cases', a 'Gaia Mission' database deployment based on OpenTenBase whose user is given as the European Space Agency (欧洲航天局). This is OpenAtom's own claim; no ESA source was fetched. Source: [openatom.cn](https://www.openatom.cn/) (archived `sources/archive/www.openatom.cn-99117da6bf.agent.html`).
- **FACT (A).** On 11 December 2026 in Brussels, the China Chamber of Commerce to the EU (CCCEU, map entry dp-ccceu) and Roland Berger launched the CCCEU flagship report 'Towards a Higher Equilibrium, Tackling Challenges in Partnership: Development of Chinese Enterprises in the EU 2026/2027'. It is based on about 300 Chinese companies and organisations and makes 503 recommendations. The CCCEU reports that 72% of respondents see the EU business environment as more politicised (self-reported survey). Source: [en.ccceu.eu](http://en.ccceu.eu/2026-12/11/c_5205.htm) (archived `sources/archive/en.ccceu.eu-30d7c1367a.agent.html`).
- **FACT (B).** Global Times (11 December 2026) reports the same CCCEU–Roland Berger survey: Chinese companies' overall rating of the EU business environment fell from 61 to 60, the seventh consecutive annual decline. It also names the proposed revision of the EU Cybersecurity Act as a possible additional barrier. Source: [globaltimes.cn](https://www.globaltimes.cn/page/202612/1376083.shtml) (archived `sources/archive/www.globaltimes.cn-3d9e0d6f8a.agent.html`).
- **FACT (A).** On 9 December 2026 the European Commission adopted the DiversifyEU package: a Diversification Instrument, faster trade defence and the ReadyEU rapid-response tool. It also amends the Motor Vehicle Type-Approval Regulation to prevent remote access to and control of connected vehicles from certain jurisdictions. These are legislative proposals, not adopted law. Source: [europa.eu](https://europa.eu/newsroom/ecpc-failover/pdf/ip-26-2720_en.pdf) (archived `sources/archive/europa.eu-f0a2d2cbe6.agent.pdf`).
- **FACT (A).** In a statement dated 9 December 2026 the CCCEU expressed disappointment with the DiversifyEU package. It opposed measures that target companies by nationality or by the origin of products, imports or exports. Source: [en.ccceu.eu](http://en.ccceu.eu/2026-12/10/c_5201.htm) (archived `sources/archive/en.ccceu.eu-6bc93fc4bd.agent.html`).
- **FACT (A).** On 30 September 2026 the Eclipse Foundation (first-wave entry fd-eclipse) launched the Sovereign AI Foundation, a vendor-neutral initiative with 17 initial participants: CEA LIST, EclipseSource, Engineering, Ericsson, Eurotech, Infosys, Kentyou, KU Leuven, Open Elements, Red Hat, Renesas, Bosch, Thales, The IO Foundation, TypeFox, University of York and Vector. No Chinese organisation is among them. Source: [newsroom.eclipse.org](https://newsroom.eclipse.org/news/announcements/eclipse-foundation-launches-sovereign-ai-foundation) (archived `sources/archive/newsroom.eclipse.org-50e2ee3735.agent.html`).
- **FACT (A).** On 8 December 2026 the Eclipse Foundation announced the beta launch of AI Registry, an open-source, vendor-neutral registry for discovering AI agent components (MCP servers, agent skills, plugins, A2A agents) and recording their provenance and approval decisions. It is a beta, not a production service. Source: [newsroom.eclipse.org](https://newsroom.eclipse.org/news/announcements/eclipse-foundation-launches-vendor-neutral-ai-registry-bring-transparency-and) (archived `sources/archive/newsroom.eclipse.org-d8d7cbea91.agent.html`).
- **FACT (B).** ChannelPartner (13 October 2026) reports that ZenDiS (first-wave entry ms-de-zendis) launched an openDesk partner programme at the end of September 2026. Within three weeks it had signed StackIT (Schwarz Digits) as first Approved Sovereign Service Provider and B1 Systems and Dachs IT as Approved System Integrators. Productive SaaS start is planned for early 2027 (a target, not a result). Source: [channelpartner.de](https://www.channelpartner.de/article/4234445/zendis-schafft-den-sprung-in-die-privatwirtschaft.html) (archived `sources/archive/www.channelpartner.de-1d316ba7c9.agent.html`).
- **Not found.** KAIYUANSHE (cm-kaiyuanshe): www.kaiyuanshe.cn did not answer via the residential tunnel on 2026-12-14 (tunnel reported active), as on 2026-12-09. A WebSearch (zh) for KAIYUANSHE board or Dec 2026 news returned only OSI results. The entry remains unverified.
- **Not found.** DC-EDIC news index (digital-commons-edic.eu/news/, fetched 2026-12-14): no item after 2026-11-10. LF Europe newsroom (fetched 2026-12-14) and a WebSearch found no LF Europe item dated December 2026. A WebSearch found no Sovereign Tech Agency item after 2 Dec 2026.
- **Not found.** No December 2026 items found for: EU Chamber of Commerce in China (WebSearch en; only the CCCEU report appeared), a CAICT open-source publication (WebSearch zh; last item OSCAR conference 10 Nov 2026), an EU–China digital dialogue (WebSearch en), or OSOR/Interoperable Europe (the OSOR news URL returned 404; WebSearch showed no Dec 2026 items). The first page of OpenAtom's news index (items 25 Nov–7 Dec 2026) still has no primary release on the Zhengzhou 'City of Open Source' agreement, so those facts stay at level B.

### 2026-12-09
- **FACT (A).** On 9 October 2026 the Digital Commons EDIC inaugurated its offices at Campus Cyber in Puteaux (Paris region); the press release then counted five member countries (FR, DE, NL, IT, LU) and seven observers. The contact page (fetched 2026-12-03) gives the seat as 20 avenue de Ségur, Paris, so the working office and the registered seat differ. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-10-09-campus-cyber/) (archived `sources/archive/digital-commons-edic.eu-3791db3f72.agent.html`).
- **FACT (A).** At its Paris kick-off on 19 June 2026 (about 100 participants), the Digital Commons EDIC organised work around 'connect, deploy, maintain' and announced 100-day challenges (including cross-border Matrix messaging), a European Sovereign Tech Fund pilot and a planned training for procurement officers; these are plans, not delivered results. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-06-19-edcom-kickoff/) (archived `sources/archive/digital-commons-edic.eu-b14f89afcd.agent.html`).
- **FACT (A).** OpenForum Europe will hold the EU Open Source Policy Summit 2027 on 29 January 2027 in Brussels and online, on implementing the Commission's Open Source Strategy, with three priorities: public procurement, EU funding/maintenance instruments, and open hardware. Source: [openforumeurope.org](https://openforumeurope.org/events/eu-open-source-policy-summit-2027/) (archived `sources/archive/openforumeurope.org-6d1d6c1497.agent.html`).
- **FACT (A).** OpenForum Europe states that in 2025 the OpenForum Academy (map entry ac-ofa, priority 1) evolved into Open Technology Research (OTR), a collaborative initiative with partner organisations; the first OTR Symposium was held in 2026 at the University of Barcelona. Source: [openforumeurope.org](https://openforumeurope.org/basil-cousins-award/) (archived `sources/archive/openforumeurope.org-767fe433b5.agent.html`).
- **FACT (A).** Open Technology Research's own site (fetched 2026-12-09) presents it as a platform launched by the Open Knowledge Foundation, Open Source Initiative, Digital Infrastructure Insights Fund and OpenForum Europe, housing the OTR Network and the OTR Symposium. Source: [opentechresearch.org](https://opentechresearch.org/) (archived `sources/archive/opentechresearch.org-d832c768c7.agent.html`).
- **FACT (A).** On 2026-12-09 bitergia.com (official_website of first-wave entry co-bitergia) answered with a 301 redirect to bitergiacom.wpcomstaging.com, a login-protected 'Private Site'; the company's public website was not reachable from the EU server. This is an observation of the site state, not evidence about the company. Source: [bitergia.com](https://bitergia.com) (archived `sources/archive/bitergia.com-bddca503d5.agent.html`).
- **FACT (A).** On 2026-12-09 the map URL for DINUM (numerique.gouv.fr/dinum/) redirected to numerique.gouv.fr/numerique-etat/dinum/, a page titled 'La direction interministérielle du numérique (DINUM)'. Source: [numerique.gouv.fr](https://www.numerique.gouv.fr/dinum/) (archived `sources/archive/www.numerique.gouv.fr-7bc03b3911.agent.html`).
- **FACT (A).** On 2 December 2026 the Sovereign Tech Agency published the English version of an op-ed by its Sovereign Tech Fund Lead arguing that AI sovereignty depends on funding open-source maintainers (German original in Tagesspiegel Background, 12 October 2026); it is a position statement, not a funding decision. Source: [sovereign.tech](https://www.sovereign.tech/news/ai-sovereignty-open-source-maintainers) (archived `sources/archive/www.sovereign.tech-7ba81e7652.agent.html`).
- **Not found.** KAIYUANSHE (cm-kaiyuanshe, first wave): kaiyuanshe.cn and www.kaiyuanshe.cn did not respond on 2026-12-09, both from the EU server and via the residential tunnel (tunnel reported up); CCF ODC (ccf.org.cn/odc) returned a WAF challenge page, not solved. Both entries stay unverified; keep in CN-VPN-QUEUE.
- **Not found.** No new primary sources after 2026-12-03 found for: DC-EDIC (news index lists nothing after 10 Nov 2026), an OpenAtom primary release on the Zhengzhou 'City of Open Source' project (WebSearch zh; only media), CAICT open-source white paper Dec 2026 (WebSearch zh), EU Chamber of Commerce in China or CCCEU digital/open-source statements (WebSearch en), Linux Foundation Europe December 2026 news (WebSearch en), and an EU–China digital dialogue in Dec 2026 (WebSearch en).

### 2026-12-03
- **FACT (A).** APELL, listed in the map as 'Association for Promotion of Open Source Entrepreneurship' (name to confirm) at apell.eu, describes itself on its own site apell.info (fetched 2026-12-03) as 'The European Open Source Software Business Association', an umbrella organisation of national open-source business associations founded in 2020. Source: [apell.info](https://apell.info/) (archived `sources/archive/apell.info-ab726dd994.agent.html`).
- **FACT (A).** The Belgian Crossroads Bank for Enterprises (fetched 2026-12-03) records 'China Chamber of Commerce to the EU' (abbreviation CCCEU), enterprise number 0702.779.549, as an active non-profit organisation since 4 September 2018 with its seat at Rond-point Robert Schuman 6, 1040 Brussels; the register lists no web address. Source: [kbopub.economie.fgov.be](https://kbopub.economie.fgov.be/kbopub/toonondernemingps.html?ondernemingsnummer=0702779549&lang=en) (archived `sources/archive/kbopub.economie.fgov.be-dc500ad103.agent.html`).
- **FACT (A).** As of 2026-12-03 the gov.si URL for the former Slovenian Ministry of Digital Transformation, which the map uses as official_website for ms-si-mnzjt, redirects to the page of the Ministry of the Interior and Public Administration (/en/state-administration/ministries/ministry-of-the-interior-and-public-administration/), confirming that the digital portfolio sits in that ministry. Source: [gov.si](https://www.gov.si/en/state-authorities/ministries/ministry-of-digital-transformation/) (archived `sources/archive/www.gov.si-c19a1edcd4.agent.html`).
- **FACT (A).** The Digital Commons EDIC members page (fetched 2026-12-03) lists six Member States (France/DINUM, Germany/BMDS, Italy/Presidenza del Consiglio, Luxembourg/Ministry for Digitalisation, the Netherlands/MinBZK, and Poland from 1 January 2027) and eight observers: Austria, Croatia, Denmark, Finland, Flanders, Hungary, Norway and Slovenia. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/members/) (archived `sources/archive/digital-commons-edic.eu-97c4635d94.agent.html`).
- **FACT (A).** On 10 November 2026 the Digital Commons EDIC opened a survey (closing 30 November 2026) to shape the EU Sovereign Tech Fund pilot led by the Sovereign Tech Agency; it states that the pilot is implemented within the EU-co-funded EDCOM project, whose consortium partners are the Sovereign Tech Agency, DC-EDIC, ZenDiS, DINUM and MinBZK. This is a pilot being designed, not a delivered fund. Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/news/2026-11-10-eu-sovereign-tech-fund-survey/) (archived `sources/archive/digital-commons-edic.eu-cae7df8a1c.agent.html`).
- **FACT (A).** The Digital Commons EDIC has its own website (digital-commons-edic.eu) with a contact page giving its seat as 20 avenue de Ségur, 75007 Paris (fetched 2026-12-03). Source: [digital-commons-edic.eu](https://digital-commons-edic.eu/contact/) (archived `sources/archive/digital-commons-edic.eu-f28be47745.agent.html`).
- **FACT (B).** At the 2026 OpenAtom Developer Conference (Zhengzhou, 20–21 November 2026), Zhengzhou municipality and the OpenAtom Foundation launched a joint 'City of Open Source' (开源之城) project; China News Service reports that a deputy director-general of MIIT's Department of Information Technology Development spoke and claimed China contributes more than 2.6 million active developers worldwide (an official claim, not independently verified). Source: [chinanews.com.cn](https://www.chinanews.com.cn/cj/2026/11-21/10735793.shtml) (archived `sources/archive/www.chinanews.com.cn-fbc6e05c8b.agent.html`).
- **FACT (B).** According to Guangming Online (23 November 2026), under the Zhengzhou–OpenAtom arrangement the two sides plan a regular cooperation mechanism and services such as training and certification, compatibility testing and corporate open-source governance; five projects were donated into OpenAtom incubation at the conference. These are announced plans, not results. Source: [tech.gmw.cn](https://tech.gmw.cn/2026-11/23/content_39115173.htm) (archived `sources/archive/tech.gmw.cn-09d63c4b9b.agent.html`).
- **Not found.** DC-EDIC Director: searched 'Digital Commons EDIC director appointed 2026' (web search) — results were unrelated; the director appointment (April 2026) is already archived in the project via commons.ngi.eu and sovereign.tech; no newer personnel change found.
- **Not found.** CCCEU website: en.ccceu.eu, www.ccceu.eu and www.cccceu.eu all timed out from the EU server on 2026-12-03; the residential tunnel was not used. To recheck via the China VPN queue or a browser.
- **Not found.** MIIT open-source policy: searched '工业和信息化部 开源 2026年11月 发布'; found only standards notices (公告2026年第29/30号) and the 《新一代通信网建设实施方案》 (26 Nov 2026), no new open-source-specific policy document or change to MIIT units in the map. OpenAtom's own site (openatom.cn, fetched 2026-12-03) had no news item after 21 Sep 2026 on its home page, so the Zhengzhou conference facts rest on media (level B) pending an OpenAtom primary release.
- **Not found.** EU–China open-source cooperation Nov 2026: searched in English; found no new bilateral agreement or institution. KAIYUANSHE COSCon'26 (Hangzhou, 14–15 Nov 2026) is already archived in the project (caiwennews.com, tidenews), as is the 17th EU–China S&T Joint Steering Committee (EEAS), so these were not re-added.
