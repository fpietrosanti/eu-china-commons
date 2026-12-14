# Mistral Le Chat (web) — EN — 2026-12-14

Prompt file: protocols/llm-panel/project-funding-en.txt
Page: https://chat.mistral.ai/work/4365a383-afc5-40f8-be19-bfd9e6650ec3
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research chapter that compares how 34 major open-source projects (18 Chinese or Chinese-origin, 16 European) are funded, by channel (employer-paid developers, foundation budget, public grants, corporate sponsorship, commercial model, individual donations); please use web search if you can and open the pages you cite.




SUMMARY

\- Method: first pass 3 Nov 2026, updated to 9 Dec 2026. Each channel claim is labelled fact or inference with an evidence level (A official or archived primary, B, C single press or self-reported source). Contributor affiliation is mostly inference from project ownership.

\- Chinese flagships: OpenHarmony and openEuler are funded by one stack: Huawei as anchor company, the OpenAtom Foundation (MIIT-supervised) as foundation budget, and local subsidies paid to users who deploy them. OpenAtom spending in 2023: ¥25.83M for OpenHarmony, of which ¥6.49M to Huawei Cloud, and ¥8.65M for openEuler; Huawei gave 37% of OpenAtom donations; donations 100% domestic in 2022–23. Xinhua (25 Jun 2026) reports over RMB 600M raised by OpenAtom since 2020 from 198 donor units (https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html, B).

\- Other Chinese projects are single-company (Alibaba, Baidu, Tencent, Ant Group, PingCAP, API7.ai, LangGenius, QingCloud, High-Flyer). DeepSeek took external capital for the first time in 2026: a first round of over RMB 50bn (36Kr, 17 Jun 2026, https://www.36kr.com/p/3856984071027329, C); on 17 Nov 2026 the partnership 杭州程砚 was added as investor and admitted 31 new partners, incl. China Mobile and China Telecom, with RMB 3.439bn registered contributions, second round reported at over RMB 105bn (https://finance.eastmoney.com/a/202611223936964321.html, B). A direct Big Fund stake is reported only via 36Kr citing Reuters (C). Dify: US$30M Series Pre-A, 10 Mar 2026, led by HSG (https://dify.ai/blog/dify-raises-30m-tomorrow-s-organizations-will-be-built-by-people-and-agents, A); its Terms of Service call LangGenius, Inc. a Delaware corporation (https://dify.ai/terms). KubeSphere: QingCloud suspended open-source edition downloads and free support on 31 Jul 2025, code under 'Apache License 2.0 with additional conditions' (https://github.com/kubesphere/kubesphere/issues/6550, A).

\- Individual donations (Open Collective, 3 Dec 2026, self-reported, C): curl US$505,058 all-time, Ant Design US$18,520, KubeSphere US$0; no donation channel found for the other Chinese projects.

\- European public money: Sovereign Tech Fund/Agency: curl €195,000, OpenSSL €405,888, KDE €1,285,200 listed as a current investment for 2026–27 (https://www.sovereign.tech/tech/kde, A), Sequoia PGP €200,000 (2022–23) + €900,000 (2023–24) + €225,000 (2026) (https://www.sovereign.tech/tech/sequoia-pgp-2023, A); no STF investment in GnuPG found (/tech/gnupg returns 404), whose documented public money is German public-sector licences (VS-Desktop). OpenEuroLLM: €20.6M EU envelope, Digital Europe grant 101195233, first model Prelude 9B released 2 Dec 2026 under Apache 2.0 (https://openeurollm.eu/blog/prelude-announcement, A), plus over 10 million EuroHPC GPU hours in kind. DARE (RISC-V): €120M EuroHPC envelope.

\- European non-public money: Sovereign Cloud Stack's BMWK grant ran 1 Mar 2021–31 Dec 2024; standardisation is now financed by the OSBA Forum SCS-Standards (14 founding firms, 17 by Apr 2025) (https://alt.scs.community/release/2025/04/11/final-report/, A); the grant amount is not verified (C). Matrix.org Foundation FY2025 (Nov 2024–Oct 2025): Automattic (US) = 50% of revenue, no grants, Element's Platinum membership supported in kind and not booked as revenue (https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf, A). TDF income €2.18M (2025). OpenSSL Corporation: close to break-even in 2025, all revenue from support contracts. Nextcloud: Armira Growth minority stake (12 Oct 2026), its first outside equity. Mistral AI: EUR 3.0bn Series D (8 Sep 2026), lead Samsung, co-led by the EQT-managed Scaleup Europe Fund, of which the European Commission is a founding investor. Qt Group: net sales EUR 165.7M for Jan–Sep 2026.

\- Patterns (inference): European public money for named projects goes to creation (large envelopes) or maintenance (STF, €0.2–1.3M per project); Chinese public money in the sample goes to adoption subsidies and state labs (XiangShan/CAS with the Beijing Institute of Open Source Chip, Peng Cheng/MindSpore). Government-as-customer (GnuPG, Element via BwMessenger and Tchap, openDesk components) is a European channel with no clear Chinese counterpart except Xinchuang procurement of commercial openEuler distributions. Chinese-origin Apache projects (Doris, ECharts, Dubbo, RocketMQ, APISIX) are still paid for by their founding company. Licences: MulanPSL-2.0 for openEuler and XiangShan.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (grant ID, registration record, report, article, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". Keep any text outside the table under 150 words.

Show more
2:00am
Ran a web search · Ran 8 searches

Verification notes, based on searches run today. I opened the Xinhua article and confirmed its figures (over RMB 600M raised since 2020, 198 donor units, 55 high-level donors, OpenHarmony/openEuler graduated). The eastmoney page timed out twice, so the DeepSeek second-round detail below rests on other 2026 press (Sina Finance, Tencent News/C114, MarketScreener). No identifier in the summary proved outright wrong; the main gaps are the unverified OpenAtom 2023 spending figures and the DeepSeek first-round amount.

#
	
What is wrong / missing / disputed
	
Identifier
	
Opened?
	
Confidence

1	Not wrong, but the strongest correction available: DeepSeek round 2 is reported at RMB 105.5bn (≈ "over RMB 105bn" ✓), post-money ~RMB 615.5bn, ~30 investors, state capital ~27% (vs 2% in round 1); Tencent and CATL largest contributors; China Mobile put in RMB 8bn; 杭州程砚 holds 17.27% as 3rd-largest shareholder	 Sina Finance, 21 Nov 2026,  Sina, 2 Nov 2026,  Tencent News/C114	Snippets only (eastmoney timed out)	Medium-high
2	Missing/unverified: the round-1 figure "over RMB 50bn" (36Kr) could not be confirmed in any source I reached; your eastmoney citation could not be opened	eastmoney URL as cited	Tried; timed out	Low (figure unconfirmed, not disproven)
3	Unverified: OpenAtom 2023 spending (¥25.83M OpenHarmony incl. ¥6.49M Huawei Cloud; ¥8.65M openEuler; Huawei 37% of donations). The 2023 annual report PDF exists but I did not parse it	开放原子 2023 年度工作报告:  https://file.oafimg.cn/official/f21cc9b297cb34dc2e3120946c2fa32d.pdf	No	Low
4	Confirmed with one gap: Mistral €3.0bn Series D, 8 Sep 2026, Samsung-led (valuation ~$24bn) ✓; but the claim that the European Commission is a founding investor in the EQT Scaleup Europe Fund did not appear in the coverage I reached	 CNBC,  TechCrunch	Snippets only	High (round), Low (EC/EQT detail)
5	Minor discrepancy: Dify's $30M Series Pre-A press release is dated 9 Mar 2026 (BusinessWire), not 10 Mar; lead investor HSG not re-verified in the snippet	 BusinessWire, 9 Mar 2026	Snippet only	Medium-high
6	Confirmed: OpenEuroLLM grant 101195233 (Digital Europe, 36 months, ÚFAL grant page); KDE STF investment ~€1.285M (multiple May 2026 reports; sovereign.tech page not opened). Nextcloud/Armira 12 Oct 2026 also confirmed	 ÚFAL,  KDE announcement	Snippets only	High (grant ID), Medium-high (KDE figure)

Items I could not check at all (not sure, no page opened): Matrix.org FY2025 report figures, KubeSphere issue #6550, Sovereign Tech Fund curl/OpenSSL/Sequoia amounts, Qt net sales, Xinhua-adjacent SCS report. Nothing I verified contradicted the summary's core structure.

Sources
2:00am
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
Research funding verification gaps
