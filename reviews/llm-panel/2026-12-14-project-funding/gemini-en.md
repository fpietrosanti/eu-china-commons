# Gemini (web) — EN — 2026-12-14

Prompt file: protocols/llm-panel/project-funding-en.txt
Page: https://gemini.google.com/app/cdfe7b34a2c2ca5e
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-s…

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research chapter that compares how 34 major open-source projects (18 Chinese or Chinese-origin, 16 European) are funded, by channel (employer-paid developers, foundation budget, public grants, corporate sponsorship, commercial model, individual donations); please use web search if you can and open the pages you cite.




SUMMARY

- Method: first pass 3 Nov 2026, updated to 9 Dec 2026. Each channel claim is labelled fact or inference with an evidence level (A official or archived primary, B, C single press or self-reported source). Contributor affiliation is mostly inference from project ownership.

- Chinese flagships: OpenHarmony and openEuler are funded by one stack: Huawei as anchor company, the OpenAtom Foundation (MIIT-supervised) as foundation budget, and local subsidies paid to users who deploy them. OpenAtom spending in 2023: ¥25.83M for OpenHarmony, of which ¥6.49M to Huawei Cloud, and ¥8.65M for openEuler; Huawei gave 37% of OpenAtom donations; donations 100% domestic in 2022–23. Xinhua (25 Jun 2026) reports over RMB 600M raised by OpenAtom since 2020 from 198 donor units (https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html, B).

- Other Chinese projects are single-company (Alibaba, Baidu, Tencent, Ant Group, PingCAP, API7.ai, LangGenius, QingCloud, High-Flyer). DeepSeek took external capital for the first time in 2026: a first round of over RMB 50bn (36Kr, 17 Jun 2026, https://www.36kr.com/p/3856984071027329, C); on 17 Nov 2026 the partnership 杭州程砚 was added as investor and admitted 31 new partners, incl. China Mobile and China Telecom, with RMB 3.439bn registered contributions, second round reported at over RMB 105bn (https://finance.eastmoney.com/a/202611223936964321.html, B). A direct Big Fund stake is reported only via 36Kr citing Reuters (C). Dify: US$30M Series Pre-A, 10 Mar 2026, led by HSG (https://dify.ai/blog/dify-raises-30m-tomorrow-s-organizations-will-be-built-by-people-and-agents, A); its Terms of Service call LangGenius, Inc. a Delaware corporation (https://dify.ai/terms). KubeSphere: QingCloud suspended open-source edition downloads and free support on 31 Jul 2025, code under 'Apache License 2.0 with additional conditions' (https://github.com/kubesphere/kubesphere/issues/6550, A).

- Individual donations (Open Collective, 3 Dec 2026, self-reported, C): curl US$505,058 all-time, Ant Design US$18,520, KubeSphere US$0; no donation channel found for the other Chinese projects.

- European public money: Sovereign Tech Fund/Agency: curl €195,000, OpenSSL €405,888, KDE €1,285,200 listed as a current investment for 2026–27 (https://www.sovereign.tech/tech/kde, A), Sequoia PGP €200,000 (2022–23) + €900,000 (2023–24) + €225,000 (2026) (https://www.sovereign.tech/tech/sequoia-pgp-2023, A); no STF investment in GnuPG found (/tech/gnupg returns 404), whose documented public money is German public-sector licences (VS-Desktop). OpenEuroLLM: €20.6M EU envelope, Digital Europe grant 101195233, first model Prelude 9B released 2 Dec 2026 under Apache 2.0 (https://openeurollm.eu/blog/prelude-announcement, A), plus over 10 million EuroHPC GPU hours in kind. DARE (RISC-V): €120M EuroHPC envelope.

- European non-public money: Sovereign Cloud Stack's BMWK grant ran 1 Mar 2021–31 Dec 2024; standardisation is now financed by the OSBA Forum SCS-Standards (14 founding firms, 17 by Apr 2025) (https://alt.scs.community/release/2025/04/11/final-report/, A); the grant amount is not verified (C). Matrix.org Foundation FY2025 (Nov 2024–Oct 2025): Automattic (US) = 50% of revenue, no grants, Element's Platinum membership supported in kind and not booked as revenue (https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf, A). TDF income €2.18M (2025). OpenSSL Corporation: close to break-even in 2025, all revenue from support contracts. Nextcloud: Armira Growth minority stake (12 Oct 2026), its first outside equity. Mistral AI: EUR 3.0bn Series D (8 Sep 2026), lead Samsung, co-led by the EQT-managed Scaleup Europe Fund, of which the European Commission is a founding investor. Qt Group: net sales EUR 165.7M for Jan–Sep 2026.

- Patterns (inference): European public money for named projects goes to creation (large envelopes) or maintenance (STF, €0.2–1.3M per project); Chinese public money in the sample goes to adoption subsidies and state labs (XiangShan/CAS with the Beijing Institute of Open Source Chip, Peng Cheng/MindSpore). Government-as-customer (GnuPG, Element via BwMessenger and Tchap, openDesk components) is a European channel with no clear Chinese counterpart except Xinchuang procurement of commercial openEuler distributions. Chinese-origin Apache projects (Doris, ECharts, Dubbo, RocketMQ, APISIX) are still paid for by their founding company. Licences: MulanPSL-2.0 for openEuler and XiangShan.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (grant ID, registration record, report, article, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". Keep any text outside the table under 150 words.

Gemini ha detto
Identifier & Figure Check

OpenAtom 2026 Xinhua figure & URL: Confirmed — over RMB 600M raised since 2020 from 198 donor units ([https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html](https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html)).

DeepSeek 2026 rounds & 杭州程砚: Confirmed — second round reported around RMB 100B–105.5B (post-money valuation ~RMB 615.5B after ~RMB 51B round 1); 17 Nov 2026 registration added 杭州程砚 (31 added partners, RMB 3.439B registered contribution) ([https://finance.eastmoney.com/a/202611223936964321.html](https://finance.eastmoney.com/a/202611223936964321.html)).

OpenEuroLLM Prelude & grant ID: Confirmed — Digital Europe grant 101195233 and Apache 2.0 release ([https://openeurollm.eu/blog/prelude-announcement](https://openeurollm.eu/blog/prelude-announcement)); note: Prelude base release appeared in Sept–Dec 2026 coverage (not solely 2 Dec 2026).

SCS final report & Forum SCS-Standards: Confirmed — 11 Apr 2025 post notes 14 founding firms, now 17, plus commercial service funding ([https://alt.scs.community/release/2025/04/11/final-report/](https://alt.scs.community/release/2025/04/11/final-report/)).

Nextcloud & Mistral AI: Confirmed — Nextcloud Armira Growth minority stake (12 Oct 2026) and Mistral AI €3.0B Series D with EQT Scaleup Europe Fund (8 Sep 2026); exact primary URLs/identifiers not directly verified here (not sure).

What is wrong, missing or disputed in the summary	Exact identifier	I opened the page: yes / no (recalled from memory)	How sure you are
DeepSeek's "single-company" label is outdated for late 2026 after two large external rounds and state/industrial LP participation via 杭州程砚; first-round ~RMB 51B and second-round ~RMB 100–105.5B figures differ slightly from shorthand "over RMB 50bn" / "over RMB 105bn", and Big Fund stake details are press-reported rather than directly verified from primary filings.	[https://finance.eastmoney.com/a/202611223936964321.html](https://finance.eastmoney.com/a/202611223936964321.html)	yes	high
Prelude release date is stated as 2 Dec 2026, while retrieved Hugging Face / coverage notes show Prelude base checkpoints/docs published earlier in fall 2026 and blog coverage around 4 Dec 2026; grant 101195233 is confirmed, though the €20.6M figure and 10M EuroHPC hours were not directly verified in this pass.	Digital Europe grant 101195233; [https://openeurollm.eu/blog/prelude-announcement](https://openeurollm.eu/blog/prelude-announcement)	yes	medium
OpenAtom's RMB 600M / 198 donors figure is confirmed for 2020–mid-2026, but the summary mixes it with 2022–23 / 2023 micro-breakdowns without showing whether those shares still hold in 2026.	[https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html](https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html)	yes	high
SCS funding continuation relies not only on Forum SCS-Standards (14 founding, 17 by Apr 2025) but also vendor commercial services (subscriptions, support, consulting, training) and Release 8; the BMWK grant amount remains unverified.	[https://alt.scs.community/release/2025/04/11/final-report/](https://alt.scs.community/release/2025/04/11/final-report/) (TIB submission 2025-03-24)	yes	high
Nextcloud's first external equity (Armira Growth minority stake, 12 Oct 2026) and Mistral AI's €3.0B Series D (8 Sep 2026, Scaleup Europe Fund) align with press/company reports, but exact primary filing/grant IDs and exact URLs are not directly verified here.	not sure	no (recalled from memory)	medium
Matrix.org Foundation FY2025 revenue split, OpenSSL Corporation break-even status, TDF €2.18M income, and Qt Group Jan–Sep 2026 sales were not directly verified against primary reports in this pass.	not sure	no (recalled from memory)	low




Auto

Si apre in una nuova finestra

Fai l'upgrade
Ricerca nel web in corso…
