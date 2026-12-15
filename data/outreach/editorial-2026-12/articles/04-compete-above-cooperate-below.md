---
id: "04-compete-above-cooperate-below"
outlet: "openDemocracy"
outlet_status: "open (accepts unsolicited pitches; reply within 3 UK working days if interested). WARNING: fit 1 of 5. Its page says a pitch about an area outside the UK, Africa or Latin America is unlikely to be accepted; EU-China falls outside. Send only if Fabio accepts a likely refusal, and have the Green European Journal pitch ready."
language: "en"
words: 1350
ai_rule_of_outlet: "openDemocracy: \"Do not submit anything written entirely with an AI tool. If you do use generative AI or related tools to create any portion of your submission, that must be cited like any other source.\" (https://www.opendemocracy.net/write-for-us/). Green European Journal: AI policy unknown (not found on https://www.greeneuropeanjournal.eu/get-involved/)."
ai_compliance: "This draft was assembled with AI help from repository files. Fabio must rewrite every sentence by hand in his own voice, and cite any AI tool he still used, as openDemocracy requires. Do not submit this text as it stands. For GEJ the policy is unknown: ask gej@gef.eu before sending anything drafted with AI."
length_note: "This essay is written at 1,300-1,600 words (openDemocracy typical length: unknown; pitch of a few lines). The Green European Journal publishes long reads of 1,800-2,500 words and accepts pitches of at most 400 words through its online form (questions: gej@gef.eu). For GEJ, send the 400-word pitch below, not this text; if commissioned, this essay would be expanded by about 500 words (two more cases, the standards-committee detail)."
state: "draft-for-rewrite"
alternative_outlets: "Green European Journal (open; 400-word pitch first; long read 1,800-2,500 words), Interoperable Europe Portal / OSOR (ask), Internet Policy Review (open; forbids AI-authored articles), Netzpolitik.org (open; German). Do not offer the same text to two outlets at once."
author: "Fabio Pietrosanti, Associazione Hermes"
licence: "CC BY 4.0 (check the outlet's licence terms before submitting)"
date: "2026-12-15"
ticket: "#4"
---

# Compete on the product, cooperate on the code beneath it

*Standfirst:* Europe and China argue about digital sovereignty while both run on the same open kernels, libraries and standards. Sovereignty means being able to maintain and fork that code, not walling it off.

On 20 March 2026 experts from two standards committees met online for the first time. One was CEN-CLC/JTC 25, the European committee on data management, dataspaces, cloud and edge. The other was SAC/TC 609, its Chinese counterpart on data. They agreed to meet twice a year, with an eye on cooperation in ISO/IEC JTC 1/SC 38, and planned the next exchange for the fourth quarter of 2026. We found no report that it took place by 5 December.

The political channel is quieter still. A ministerial EU-China digital dialogue due in Beijing in June was cancelled by the Chinese side, the Financial Times reported, as relayed in the INE review of June; at a press conference on 11 June the Chinese foreign ministry spokesperson neither confirmed nor denied it and said both sides remained in communication. No new round was found by 5 December. The second EU-China trade and investment consultations in October carried no digital item in their annex, and the readout of the October science and technology steering committee in Beijing mentions no digital or open-source topic.

So the dialogue about digital policy has stalled, and the dialogue between engineers goes on in committee rooms. I think the second is where the work is, and that it can reach further than the first.

## The layer beneath the products

Europe and China run on the same open foundations: kernels, cryptographic libraries, compilers, open instruction sets and open standards. Our manifesto says that digital commons are infrastructure and not a battlefield. In practice that means a division of labour. Products and markets are for competition. The shared layer underneath is best maintained together, because neither side can secure alone the code that both depend on.

The catalogue of the Europe-China Digital Commons Observatory, our open research project, lets us show what each layer looks like in documents rather than slogans. At the top sit products: openDesk, the suite that Germany's federal government has commissioned for its administration, and La Suite numérique from the French digital directorate. A province in China, Fujian, lists three server operating systems on its government-cloud form (openEuler, NeoKylin and Kylin) and marks openEuler as the default. These compete with each other and with proprietary suppliers, and they should.

Below them are open platforms held by foundations. openEuler and OpenHarmony belong to the OpenAtom Foundation in Beijing. The Matrix protocol carries the secure messengers of the French state (Tchap) and the German armed forces (BwMessenger). Below those come the open designs and standards: RISC-V, the open instruction set, has been run by an association incorporated in Switzerland since March 2020, and its official FAQ says the move was meant to ensure continued growth of an open standard. A European public programme (DARE, with up to 120 million euros of EU funding) and a Chinese research processor (XiangShan) both build on it.

At the very bottom are the kernels, compilers and cryptographic libraries that the manifesto names. Our catalogue does not yet carry verified evidence for them, and the figure says so.

What cooperation below means needs saying plainly, because the phrase is easily misread. It does not mean joint products, a shared market or the transfer of anyone's technology. It means the dull work that keeps a common layer healthy: reading each other's patches, reporting flaws where the maintainers will see them, agreeing the text of a standard so that two systems can exchange the same data. Each administration or firm that does this stays free to build a rival product on top. The argument is about where effort is wasted. When two large public sectors each audit and patch the same library in isolation, they pay twice for the same assurance and may fix different things.


## Figure

*(Figure 04-compete-above-cooperate-below.svg is placed here; see the Figure section below.)*

## Sovereignty without walls

The word sovereignty has two meanings in this argument. One is isolation: build your own stack and trust nobody else's. The other is competence: being able to understand, maintain, adapt and fork the code you rely on. Only the second is available to anyone for long, because no administration can write and maintain a whole stack. Schleswig-Holstein says it is on the path to digital independence and budgets 9 million euros in 2026 for migration and further development of its open-source tools. That is a sovereign act of the second kind: the state keeps the code under its own control and pays to improve it. Fujian's form lists a default and alternatives on a shared platform, which is another way of keeping a choice.

The ability to fork matters even if nobody uses it. It is what disciplines a supplier, and it exists only where code is open. But a right to fork costs money and skill to exercise. The more of the maintenance work sits in shared projects, the less each administration must do alone. That is the economic case for cooperation below the products, and it holds for a Chinese province and a German state alike. It is our argument, not something these documents say.

## What this does not solve

A reasonable reader will object that dependence on shared code is exactly what sovereignty policies try to reduce. That is fair. A shared layer is a shared exposure, and openness helps only if someone is reading and maintaining the code. Sharing a licence is not the same as sharing the work: we found no documentation of European contributors to openEuler, and none of Chinese participants in DARE.

The one open-source bridge between the two sides that we could document is Oniro, a project of the Eclipse Foundation in Brussels that builds on OpenHarmony and was established with OpenAtom. Eclipse describes it as a dual-foundation model in which Oniro stays compatible with OpenHarmony under European governance. A committee of the US House of Representatives wrote to the Eclipse Foundation on 4 June 2025 to express concern about the collaboration. On the research side, the EU Delegation to China states that China's participation in innovation activities under Horizon Europe is restricted because of insufficient progress on reciprocity. Governments on both sides have reasons for caution, and the manifesto does not ask them to drop it. It asks for evidence: transparent funding and governance, security screening, respect for the law on both sides.

## The opening now

Three places already exist, none needing a new treaty.

The first is the standards committees. The JTC 25 and SAC/TC 609 exchange is facilitated by SESEC, the European standardisation expert in China, which has operated since 2006. A chair of CEN-CENELEC JTC 21, the AI committee, spoke at WAIC in Shanghai in July 2026, and CEN-CENELEC says the committee will keep engaging with China.

The second is Oniro and OpenHarmony. In May 2026 an OpenHarmony Tech Forum took place in Paris alongside GOSIM, with speakers from Huawei, the OpenAtom OpenHarmony technical steering committee, the Eclipse Oniro project and Shanghai Jiao Tong University. Meetings in Europe lower the cost of taking part for European developers.

The third is the digital dialogue itself, once it resumes. Our proposal: when it does, one standing agenda line on shared open-source infrastructure, kept apart from trade and market-access issues.

None of this requires either side to trust the other's products. It asks them to look at the same code and standards and say who maintains it.

A first step costs one line on one agenda. If the JTC 25 and SAC/TC 609 experts meet again, they could ask which open reference implementations their data standards rely on, and who maintains them today. The answer would be the start of an inventory of the shared layer, and the Observatory will publish whatever it is given, with corrections.

*Disclosure: the author is with Associazione Hermes and writes the Europe-China Digital Commons Observatory, an independent open research project that favours EU-China cooperation on open source. [Fabio to add any funding or other interest relevant to the topic.]*

## Figure

- File: `04-compete-above-cooperate-below.svg` (PNG: `04-compete-above-cooperate-below.png`)
- Alt text: A diagram of four stacked horizontal layers. The top layer, labelled "compete", holds products: openDesk (Germany), La Suite numérique (France), and Kylin and NeoKylin server systems offered beside openEuler in Fujian's cloud. A black line separates it from three layers labelled "cooperate". The second holds open platforms under foundations: openEuler, OpenHarmony with Eclipse Oniro (marked as the one documented EU-China open-source bridge), and the Matrix protocol. The third holds standards and open designs: the RISC-V instruction set under a Swiss association, with the EU's DARE and China's XiangShan built on it, and the CEN-CLC/JTC 25 and SAC/TC 609 data-standards exchange of 20 March 2026. The bottom layer, drawn with a dashed border, holds kernels, compilers and cryptographic libraries, marked as not yet catalogued with evidence. Border colours distinguish EU cases, China cases and EU-China links.
- Caption: Competition above, cooperation below: where the Observatory's catalogue finds each layer. Sharing a licence is not yet sharing maintenance; only the green boxes are documented EU-China links. Source: Europe-China Digital Commons Observatory catalogue and cooperation map (update of 11 Dec 2026).

## Bio line

Fabio Pietrosanti is with Associazione Hermes and writes the Europe-China Digital Commons Observatory, an open research project on EU-China cooperation on digital commons. *(To be confirmed by Fabio.)*

## Fact sheet

| claim | value | source URL | level | file in repo |
|---|---|---|---|---|
| CEN-CLC/JTC 25 and SAC/TC 609 first joint online exchange | 20 Mar 2026; SESEC facilitating; agreed to meet twice a year; next planned Q4 2026 (a plan); view to ISO/IEC JTC 1/SC 38 | https://www.cencenelec.eu/news-events/news/2026/brief-news/2026-03-24-sac-tc-609-exchange-on-data-standardization/ | A | docs/EU-CN-COOPERATION-MAP.md (updates 2026-12-11) |
| No report of the Q4 2026 exchange found | not found on cencenelec.eu or sesec.eu by 5 Dec 2026 | same | absence in our search | docs/EU-CN-COOPERATION-MAP.md |
| Ministerial EU-China digital dialogue due Beijing June 2026 cancelled by the Chinese side | reported by FT, relayed by INE; Commission said it was being rescheduled; no new round found by 5 Dec 2026 | https://ine.org.pl/en/eu-china-affairs-review-june-2026/ | C (reported) | docs/EU-CN-COOPERATION-MAP.md |
| MFA spokesperson 11 Jun 2026: neither confirmed nor denied; both sides remain in communication; transcript does not name the digital dialogue | as stated | https://www.mfa.gov.cn/web/fyrbt_673021/202606/t20260611_11942454.shtml | A | docs/EU-CN-COOPERATION-MAP.md |
| 2nd TiC ministerial (Oct 2026): annex without digital, data-flow or standards item | as stated | https://europa.eu/newsroom/ecpc-failover/pdf/statement-26-2122_en.pdf | A | docs/EU-CN-COOPERATION-MAP.md |
| 17th JSC on S&T (Beijing, 13 Oct 2026): readout without digital or open-source item | as stated | https://www.eeas.europa.eu/delegations/china/17th-eu-china-joint-steering-committee-meeting-science-and-technology-held-beijing_en | A | docs/EU-CN-COOPERATION-MAP.md |
| openDesk: operated by ZenDiS for federal administration, commissioned by the digital ministry | opendesk.eu/BMDS pages (the 100,000-workstation press figure is NOT used) | https://www.opendesk.eu/en/about | A | data/catalogue-verified.json (eu-opendesk) |
| La Suite numerique (DINUM) | state suite for agents, code on GitHub under MIT/AGPL | https://lasuite.numerique.gouv.fr/produits/tchap | A-v | data/catalogue-verified.json (eu-lasuite) |
| Fujian e-government cloud form lists openEuler-20.03 as default, with NeoKylin V7.0 and Kylin Advanced Server V10 | form dated 9 May 2025 | https://xxzx.fujian.gov.cn/bsfw/yjspt/202311/P020250509556759188404.pdf | A (read by us) | data/catalogue-verified.json (cn-fujian-egov-cloud-openeuler) |
| openEuler and OpenHarmony hosted by OpenAtom Foundation (Beijing, founded June 2020) | foundation page | https://www.openatom.org/ | A | data/catalogue-verified.json (cn-openatom, cn-openeuler) |
| Matrix carries Tchap (FR) and BwMessenger (DE) | catalogue entries | https://tchap.numerique.gouv.fr/ ; https://messenger.bwi.de/bwmessenger | A | data/catalogue-verified.json (eu-tchap, eu-bwmessenger) |
| RISC-V International moved incorporation to Switzerland in March 2020; FAQ says the move was to ensure continued growth of the open standard | FAQ read by us on 15 Dec 2026 | https://riscv.org/about/faq/ | A (read by us; catalogue entry has no level letter) | data/catalogue-verified.json (xx-riscv-international-swiss) |
| DARE: EuroHPC project, up to EUR 120m EU share; Chinese participants none documented | official page gives EUR 120m; the EUR 240m total is secondary and NOT used | https://eurohpc-ju.europa.eu/advancing-european-sovereignty-hpc-risc-v-2025-03-06_en | A | data/catalogue-verified.json (eu-dare-riscv) |
| XiangShan open RISC-V CPU, Mulan PSL v2; ICT-CAS and BOSC | GitHub repository | https://github.com/OpenXiangShan/XiangShan | A | data/catalogue-verified.json (cn-xiangshan) |
| Schleswig-Holstein: "path to digital independence ... possible and already economical"; EUR 9m one-off investment in 2026 for migration and further development of open-source tools | state press release 4 Dec 2025 (archived copy read by us; our translation of the German) | https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/Presse/PI/2025/cds/251204_cds_open-source | A (state's own statement) | sources/archive/www.schleswig-holstein.de-*.html |
| Eclipse Oniro: project of the Eclipse Foundation, established through collaboration with OpenAtom, builds on OpenHarmony | project page read by us | https://oniroproject.org/ | A | data/catalogue-verified.json (eu-eclipse-oniro) |
| Eclipse: formal OpenAtom-Eclipse partnership; dual-foundation model; Oniro compatible with OpenHarmony under European governance; no signing date or agreement text | Eclipse newsroom 30 Oct 2025 (archived copy read by us) | https://newsroom.eclipse.org/node/43020 | A (Eclipse's own description) | docs/EU-CN-COOPERATION-MAP.md |
| US House Select Committee letter to Eclipse Foundation, 4 Jun 2025, expressing concern about the OpenAtom collaboration | letter read by us | https://democrats-selectcommitteeontheccp.house.gov/sites/evo-subsites/democrats-selectcommitteeontheccp.house.gov/files/evo-media-document/20250604-sccletter-eclipsefoundation-harmonyos_0.pdf | A | data/catalogue-verified.json (xx-eclipse-oniro-openharmony) |
| EU Delegation: China's participation in innovation activities under Horizon Europe restricted for insufficient progress on reciprocity (page updated 30 Oct 2026) | as stated | https://www.eeas.europa.eu/node/410655_zh | A | docs/EU-CN-COOPERATION-MAP.md |
| No documented European contributors to openEuler | catalogue note: "Overseas contributors: not stated on the page" | https://www.openeuler.org/en/ | absence of evidence | data/catalogue-verified.json (cn-openeuler) |
| SESEC operating since May 2006, co-funded by CEN, CENELEC, ETSI, EC, EFTA | map entry | https://sesec.eu/ | A | docs/EU-CN-COOPERATION-MAP.md |
| CEN-CENELEC JTC 21 chair spoke at WAIC (Shanghai, 17-20 Jul 2026); JTC 21 will continue to engage with China | CEN-CENELEC | https://www.cencenelec.eu/news-events/news/ (2026 brief news item cited in the map) | A | docs/EU-CN-COOPERATION-MAP.md (2026-12-11 entries) |
| OpenHarmony Tech Forum, Paris, with GOSIM, May 2026; speakers from Huawei, OpenAtom TSC, Eclipse Oniro, Shanghai Jiao Tong; Oniro presented as route for Western device makers | Eclipse blog (archived copy read by us) | https://blogs.eclipse.org/node/9093 | A | docs/EU-CN-COOPERATION-MAP.md |
| Manifesto principles: compete above, cooperate below; sovereignty = understand, maintain, adapt, fork; trust from evidence | manifesto text | https://eu-china-commons.eu/manifesto/ | own position | docs/MANIFESTO.md |
| Economic case for shared maintenance | our argument | n/a | argument, not a source claim | n/a |
| Policy proposals (standing agenda line; inventory of reference implementations) | our proposal | n/a | our proposal | n/a |

## Pitch e-mail

*openDemocracy (a few lines; send via https://www.opendemocracy.net/write-for-us/):*

Subject: Pitch: the code both Europe and China depend on

Hello, I would like to propose a 1,500-word essay on a layer of digital infrastructure that European and Chinese public bodies both rely on: open standards, instruction sets and platforms. Cooperation between engineers continues in standards committees while the digital dialogue between governments has stalled. The piece names the obstacles, including reciprocity and security concerns, and ends on one concrete step. I know EU-China is outside your usual geography; it speaks to your interest in geopolitics and technology. I am with Associazione Hermes and write an independent open research project on this topic. No AI-written text. Fabio Pietrosanti, Associazione Hermes

*Green European Journal (pitch of at most 400 words, via the online form on https://www.greeneuropeanjournal.eu/get-involved/; written for an English-speaking editor):*

Subject: Pitch: competition above, cooperation below, the open code Europe and China share

The EU and China treat digital sovereignty as a matter of walls and dependence. A narrower, more practical idea is available. Both run public and industrial systems on the same open foundations: instruction sets such as RISC-V, kernels, compilers, cryptographic libraries, standards. Competition belongs on top, in products and markets. The layer underneath is cheaper and safer to maintain together.

I propose a long read of about 2,000 words that starts from a specific meeting: on 20 March 2026 the European data-standards committee CEN-CLC/JTC 25 and its Chinese counterpart SAC/TC 609 held their first joint technical exchange. It continued while the ministerial digital dialogue stalled. From there the piece maps, with documents rather than assertions, what each layer looks like: German and French public suites, a Chinese provincial government cloud with an open default, Matrix-based state messengers, the RISC-V association in Switzerland, and the one open-source bridge we could document, the Oniro project of the Eclipse Foundation and the OpenAtom Foundation.

It argues that sovereignty means being able to understand, maintain, adapt and fork code, not isolation, and it states the limits: security screening, reciprocity restrictions in research funding, a US congressional committee's concern about the Oniro collaboration, and the gap between sharing a licence and sharing maintenance.

It ends on a concrete step, one agenda line on open reference implementations for the next standards exchange.

I am with Associazione Hermes and write the Europe-China Digital Commons Observatory, an independent open research project. Every claim is sourced and the data is open. Fabio Pietrosanti, Associazione Hermes

## Open points for Fabio

1. openDemocracy is a poor geographic fit by its own rule. Decide whether to pitch it at all, or go to GEJ (fit 2) or an open-source/policy outlet first. This essay should not go to two outlets at once.
2. Rewrite by hand and cite any AI use (openDemocracy rule). GEJ's AI policy is unknown: ask gej@gef.eu.
3. The sentence "I think the second is where the work is, and that it can reach further than the first" is a judgement for you to own or remove.
4. The FT report of the cancelled June dialogue is level C (relayed by INE). The draft says "reported". Keep it that way or remove it.
5. The Schleswig-Holstein EUR 9m is the state's figure for "migration and further development of open-source" in 2026; check the German original once more before keeping the wording.
6. Dropped as not allowed by the evidence rules or not verifiable: Huawei ranking and "over 20%" of Linux kernel patches (partly verified, no level, secondary), OpenHarmony and openEuler installed-base and contributor figures (company or press claims), openDesk 100,000 workstations (press only), DARE EUR 240m total (secondary), Guangdong/Guangzhou HarmonyOS apps (not stated as OpenHarmony), Danish ministry LibreOffice (level C), Nanjing mayor's figures (level C). No claim is made that any institution endorses the Observatory.
7. The "Not yet catalogued" bottom layer is honest but weak. If you want kernels, compilers and crypto libraries named with evidence, run a short research round first (a ticket) before submission.
8. "Dual-foundation model ... under European governance" is Eclipse's own description of Oniro, quoted as such. Do not present it as independently assessed.
9. Figure: the green box for RISC-V uses the official FAQ (read by us) because the catalogue entry has no evidence letter; add one to the catalogue if you keep it.
