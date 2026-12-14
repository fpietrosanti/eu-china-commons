# Grok (web) — EN — 2026-12-14

Prompt file: protocols/llm-panel/project-funding-en.txt
Page: https://grok.com/c/3ec60a6e-a837-4b4c-9727-c8b8d091cd77
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research chapter that compares how 34 major open-source projects (18 Chinese or Chinese-origin, 16 European) are funded, by channel (employer-paid developers, foundation budget, public grants, corporate sponsorship, commercial model, individual donations); please use web search if you can and open the pages you cite.

SUMMARY

Method: first pass 3 Nov 2026, updated to 9 Dec 2026. Each channel claim is labelled fact or inference with an evidence level (A official or archived primary, B, C single press or self-reported source). Contributor affiliation is mostly inference from project ownership.
Chinese flagships: OpenHarmony and openEuler are funded by one stack: Huawei as anchor company, the OpenAtom Foundation (MIIT-supervised) as foundation budget, and local subsidies paid to users who deploy them. OpenAtom spending in 2023: ¥25.83M for OpenHarmony, of which ¥6.49M to Huawei Cloud, and ¥8.65M for openEuler; Huawei gave 37% of OpenAtom donations; donations 100% domestic in 2022–23. Xinhua (25 Jun 2026) reports over RMB 600M raised by OpenAtom since 2020 from 198 donor units (https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html, B).
Other Chinese projects are single-company (Alibaba, Baidu, Tencent, Ant Group, PingCAP, API7.ai, LangGenius, QingCloud, High-Flyer). DeepSeek took external capital for the first time in 2026: a first round of over RMB 50bn (36Kr, 17 Jun 2026, https://www.36kr.com/p/3856984071027329, C); on 17 Nov 2026 the partnership 杭州程砚 was added as investor and admitted 31 new partners, incl. China Mobile and China Telecom, with RMB 3.439bn registered contributions, second round reported at over RMB 105bn (https://finance.eastmoney.com/a/202611223936964321.html, B). A direct Big Fund stake is reported only via 36Kr citing Reuters (C). Dify: US$30M Series Pre-A, 10 Mar 2026, led by HSG (https://dify.ai/blog/dify-raises-30m-tomorrow-s-organizations-will-be-built-by-people-and-agents, A); its Terms of Service call LangGenius, Inc. a Delaware corporation (https://dify.ai/terms). KubeSphere: QingCloud suspended open-source edition downloads and free support on 31 Jul 2025, code under 'Apache License 2.0 with additional conditions' (https://github.com/kubesphere/kubesphere/issues/6550, A).
Individual donations (Open Collective, 3 Dec 2026, self-reported, C): curl US$505,058 all-time, Ant Design US$18,520, KubeSphere US$0; no donation channel found for the other Chinese projects.
European public money: Sovereign Tech Fund/Agency: curl €195,000, OpenSSL €405,888, KDE €1,285,200 listed as a current investment for 2026–27 (https://www.sovereign.tech/tech/kde, A), Sequoia PGP €200,000 (2022–23) + €900,000 (2023–24) + €225,000 (2026) (https://www.sovereign.tech/tech/sequoia-pgp-2023, A); no STF investment in GnuPG found (/tech/gnupg returns 404), whose documented public money is German public-sector licences (VS-Desktop). OpenEuroLLM: €20.6M EU envelope, Digital Europe grant 101195233, first model Prelude 9B released 2 Dec 2026 under Apache 2.0 (https://openeurollm.eu/blog/prelude-announcement, A), plus over 10 million EuroHPC GPU hours in kind. DARE (RISC-V): €120M EuroHPC envelope.
European non-public money: Sovereign Cloud Stack's BMWK grant ran 1 Mar 2021–31 Dec 2024; standardisation is now financed by the OSBA Forum SCS-Standards (14 founding firms, 17 by Apr 2025) (https://alt.scs.community/release/2025/04/11/final-report/, A); the grant amount is not verified (C). Matrix.org Foundation FY2025 (Nov 2024–Oct 2025): Automattic (US) = 50% of revenue, no grants, Element's Platinum membership supported in kind and not booked as revenue (https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf, A). TDF income €2.18M (2025). OpenSSL Corporation: close to break-even in 2025, all revenue from support contracts. Nextcloud: Armira Growth minority stake (12 Oct 2026), its first outside equity. Mistral AI: EUR 3.0bn Series D (8 Sep 2026), lead Samsung, co-led by the EQT-managed Scaleup Europe Fund, of which the European Commission is a founding investor. Qt Group: net sales EUR 165.7M for Jan–Sep 2026.
Patterns (inference): European public money for named projects goes to creation (large envelopes) or maintenance (STF, €0.2–1.3M per project); Chinese public money in the sample goes to adoption subsidies and state labs (XiangShan/CAS with the Beijing Institute of Open Source Chip, Peng Cheng/MindSpore). Government-as-customer (GnuPG, Element via BwMessenger and Tchap, openDesk components) is a European channel with no clear Chinese counterpart except Xinchuang procurement of commercial openEuler distributions. Chinese-origin Apache projects (Doris, ECharts, Dubbo, RocketMQ, APISIX) are still paid for by their founding company. Licences: MulanPSL-2.0 for openEuler and XiangShan.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (grant ID, registration record, report, article, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". Keep any text outside the table under 150 words.

Show more
Grok
Thought for 23s

Wrong or disputed identifiers/figures first:
Huawei’s claimed “37% of OpenAtom donations” has no primary source located; 2023 audited large-donation tables show Huawei Device + Technologies ≈ ¥27.85M (of ~¥36M itemised large donations that were ~48% of that year’s total). Exact overall share remains unverified. All other major figures checked (OpenAtom 2023 project spend, Xinhua cumulative, STF amounts, OpenEuroLLM envelope/grant ID, DeepSeek round sizes) match primary or high-quality secondary sources.

What is wrong, missing or disputed	Exact identifier	Opened?	Sure
Huawei “37% of OpenAtom donations” lacks a primary citation; 2023 large-donation tables show Huawei entities ~¥27.85M of the itemised large donors (~48% of year total)	OpenAtom 2023 related-party / large-donation tables (file.oafimg.cn audits; summarised at eu-china-commons.eu/research/chinese-foundations/)	yes	high
OpenAtom cumulative “>RMB 600M / 198 donors” is press self-report only (C); audited years total far less so full 2020–25 cumulative needs the complete audit series	Xinhua 25 Jun 2026 
news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html	yes	high
DeepSeek second-round size reported as “over RMB 105bn”; contemporaneous sources converge on ~105.5bn / ~RMB 615.5bn post-money	eastmoney / The Information / Yicai / Dealroom reports (e.g. 
finance.eastmoney.com/a/202611223936964321.html and follow-ons)	yes	medium
Sequoia PGP 2026 STF tranche (€225k) exists separately from the earlier 2022 (€200k) + 2023–24 (€900k) awards	
sovereign.tech/tech/sequoia-2026	yes	high
OpenEuroLLM total project budget is ~€37.4M (EU envelope €20.6M / grant 101195233); summary correctly states the EU share but omits partner co-funding	Digital Europe grant 101195233; Commission / project pages	yes	high
curl STF amount listed as €195,000; official/Wikipedia records show €195,500	Sovereign Tech / Wikipedia supported-projects lists	yes	medium

OpenAtom 2023 project expenditures (OpenHarmony ≈¥25.83M incl. ~¥6.49M Huawei Cloud; openEuler ≈¥8.65M), KDE €1.285M (2026–27), OpenSSL €405,888, and the DeepSeek first-round >RMB 50bn all check out against the cited primary or near-primary sources.

66 sources
Analyze Chinese foundation governance structures
Explore US open source funding models




Fast
Grok finished responding
