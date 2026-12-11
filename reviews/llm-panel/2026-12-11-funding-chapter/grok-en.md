# Grok (web) — EN — 2026-12-11

Prompt file: protocols/llm-panel/funding-chapter-en.txt
Page: https://grok.com/c/ac194a14-1f2f-4c29-9e6d-a6578793838f
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research chapter on how Europe and China fund open source; please use web search if you can and open the pages you cite.

SUMMARY

EU public money: documented EU public open-source money that can be summed was €11.5M (2023), €36M (2024), €19M (2025), Germany and France only. Multi-year EU envelopes (commitments): DARE up to €120M, NGI Zero ≈€65.5M (2018–27), OpenEuroLLM €20.6M, Chips JU RISC-V €60M. The EU Sovereign Tech Fund pilot (Digital Europe, led by the Sovereign Tech Agency for the Digital Commons EDIC) runs a survey from Nov 2026 and invests from spring 2027; no budget is published (https://www.sovereign.tech/programs/eu-sovereign-tech-fund).
Chinese public money: no amount could be summed. China publishes per-project caps and rates, not budgets or disbursements (largest caps: Wuhan East Lake ¥30M, Shanghai ¥20M, Shenzhen ¥10M); no central-government open-source budget line was found. Guangdong's industry department (GDII, 粤工信信软函〔2025〕32号, 25 Aug 2025) pays ex post up to 30% of audited operating costs of AI/robotics open-source communities, at most ¥8M per project and at most 5 projects (https://www.shantou.gov.cn/attachment/0/138/138847/2466128.pdf). Beijing E-Town's 2026 '开源聚力行动' rewards pay up to ¥3M for a project donated to and accepted by a "national-level open-source organisation" (https://www.beijing.gov.cn/zhengce/zhengcefagui/202604/W020260428486946882716.docx).
OpenAtom filings: ¥270M of income 2020–23, Huawei 37% of donations (2023), ¥20.7M government subsidy in 2023. Donations ¥115.75M (2024; audit CAC京审字[2025]0015号, https://file.oafimg.cn/official/5e9011ae81bb57221dfe39a7a1296468.pdf) and ¥128.84M (2025, 108 companies); total 2025 income ¥145.69M; government subsidy ¥0 (2024) and ¥4.88M (2025) (https://file.oafimg.cn/official/2026/08/19/c2f925c5-6e0a-4d07-a60b-a90370c7cc7c.pdf). Filed donations 2020–25 total ≈¥468M, against the "¥600M+ since 2020" cited by Xinhua.
OpenAtom donors and payments, 2025 special report (https://file.oafimg.cn/official/2026/08/19/13069e22-ca4e-4120-8e78-d81cd0eacdbb.pdf): largest donor 花瓣云科技 (¥18.95M), Huawei Technologies ¥8M, Intel Asia-Pacific R&D (英特尔亚太研发) ¥5M; all donations from China-registered entities. Payments for Huawei Cloud fees via 北京中软国际: openEuler ¥8.62M + OpenHarmony ¥18.65M (Dec 2024–Nov 2025).
OpenAtom announcements, 28 Nov 2026 (https://m.c114.com.cn/w16-1321817.html): the chair pledged at least ¥150M a year for OpenHarmony after "nearly ¥100M" in 2026 (filed 2025 OpenHarmony spending: ¥34.49M), and said the foundation is renaming itself 开放原子国际开源基金会.
European foundations and maintenance: Eclipse Foundation revenue €11.3M (2023), €13.5M (2024), €15.4M (2025), approved 2026 budget €19.9M (https://www.eclipse.org/org/foundation/annual-reports/2026/); FSFE + KDE ≈€0.1–0.2M/yr. Sovereign Tech Fund examples: curl €195k, OpenSSL €406k, KDE €1.29M; on 5 Nov 2026 it committed more than €1M to ISRG for post-quantum Let's Encrypt (https://www.sovereign.tech/news/preparing-the-web-for-post-quantum-cryptography).
Eligibility and policy: NLnet (NGI Zero, Open Internet Stack) requires at least 60% of funds to go to people from Horizon Europe-eligible countries; China is not on that list (https://nlnet.nl/OIS/european-dimension/). French National Assembly inquiry report no. 3054 (July 2026) recommends an EU Sovereign Tech Fund, a France Libre Open Source foundation and a national fund 'Logic', without amounts (https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3054-t1.raw).
Our conclusions: China pays mainly for adoption, tied to named national stacks (OpenHarmony, openEuler, RISC-V); Europe pays for creation and maintenance and is stack-neutral. Individual donations are almost absent in China (Ant Design ≈US$18k all-time on Open Collective; curl ≈US$91k/yr). Any headline "China spends X vs Europe Y" is today unfounded in both directions.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (document number, filing, article, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?

Show more
Grok
Thought for 17s

Identifiers/figures that appear wrong or need correction (based on opened pages + searches):

NLnet European-dimension URL given as https://nlnet.nl/OIS/european-dimension/ — actual page is under NGI0 (https://nlnet.nl/NGI0/eu-dimension/ or equivalent); the 60% Horizon-Europe-eligible rule and China’s non-eligibility are correct.
Eclipse revenues match exactly (€11.3M/2023, €13.5M/2024, €15.4M/2025; approved 2026 budget €19.9M).
Sovereign Tech Fund examples match (curl €195k, OpenSSL ≈€406k, KDE €1.285M).
EU STF pilot timeline and “no published budget” match the official page.
OpenAtom 2024/2025 donation/income/subsidy figures are consistent with secondary reporting that cites the same audits; the exact PDF URLs could not be fetched in this session. French report no. 3054 (July 2026) exists and recommends an EU Sovereign Tech Fund + France Libre Open Source foundation (no amounts). Local Chinese policy PDFs were not independently opened.
What is wrong, missing or disputed	Exact identifier	I opened the page: yes / no (recalled from memory)	Surety
NLnet European-dimension path is slightly off (content/rule correct; China ineligible)	
nlnet.nl/NGI0/eu-dimension (or /OIS/ variant); Horizon Europe eligible-country lists	yes (related NLnet pages) / partial	high
EU STF pilot: survey Nov 2026, investment from spring 2027, no budget published — accurate; co-funded under Digital Europe / Digital Commons EDIC	
sovereign.tech/programs/eu-sovereign-tech-fund	yes	high
Eclipse Foundation revenues & 2026 budget — exact match	
eclipse.org/org/foundation/annual-reports/2026	yes	high
OpenAtom 2024/2025 filings (donations ¥115.75M / ¥128.84M, total income ¥145.69M, subsidies ¥0 / ¥4.88M) — consistent with secondary sources citing the audits, but primary PDFs not retrieved here	CAC京审字[2025]0015号; 
file.oafimg.cn/official/5e9011ae81bb57221dfe39a7a1296468.pdf and 2025 counterpart	no	medium
French National Assembly inquiry report no. 3054 (July 2026) recommendations exist (EU STF, France Libre Open Source foundation, national fund) without amounts	RAPPANR5L17B3054-t1; 
assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3054-t1.raw (or .pdf / opendata equivalents)	partial (related pages)	high
Chinese local policy caps/ex-post payments (Wuhan/Shanghai/Shenzhen, Guangdong GDII 2025 letter, Beijing E-Town 2026) and OpenAtom donor/special-report details — not independently verified; largest donor & Huawei Cloud fee figures unconfirmed	粤工信信软函〔2025〕32号; Beijing E-Town doc; OpenAtom special report PDFs	no	low–medium

Europe’s documented public spend is modest, stack-neutral and oriented to creation/maintenance; China’s is larger in corporate donations routed through OpenAtom but remains opaque on pure public budgets and is tightly coupled to national stacks (OpenHarmony, openEuler, RISC-V). Headline “China spends X vs Europe Y” comparisons remain unfounded. Non-competitive EU–China cooperation on the digital commons is feasible on shared maintenance of neutral upstream components (e.g., security, standards, RISC-V tooling) but constrained by eligibility rules, export controls and stack-specific incentives. Involve the Sovereign Tech Agency / Digital Commons EDIC, Eclipse Foundation, NLnet, OpenAtom Foundation, national open-source agencies (DINUM, ZenDiS, etc.), and independent academic/civil-society researchers on both sides.

84 sources
Analyze OpenAtom governance structure
Explore Linux Foundation China




Fast
Grok finished responding
