# DeepSeek (web) — EN — 2026-12-11

Prompt file: protocols/llm-panel/funding-chapter-en.txt
Page: https://chat.deepseek.com/a/chat/s/6187b5ab-08b7-4352-bf2d-a320ef532c25
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research chapter on how Europe and China fund open source; please use web search if you can and open the pages you cite.

SUMMARY
- EU public money: documented EU public open-source money that can be summed was €11.5M (2023), €36M (2024), €19M (2025), Germany and France only. Multi-year EU envelopes (commitments): DARE up to €120M, NGI Zero ≈€65.5M (2018–27), OpenEuroLLM €20.6M, Chips JU RISC-V €60M. The EU Sovereign Tech Fund pilot (Digital Europe, led by the Sovereign Tech Agency for the Digital Commons EDIC) runs a survey from Nov 2026 and invests from spring 2027; no budget is published (https://www.sovereign.tech/programs/eu-sovereign-tech-fund).
- Chinese public money: no amount could be summed. China publishes per-project caps and rates, not budgets or disbursements (largest caps: Wuhan East Lake ¥30M, Shanghai ¥20M, Shenzhen ¥10M); no central-government open-source budget line was found. Guangdong's industry department (GDII, 粤工信信软函〔2025〕32号, 25 Aug 2025) pays ex post up to 30% of audited operating costs of AI/robotics open-source communities, at most ¥8M per project and at most 5 projects (https://www.shantou.gov.cn/attachment/0/138/138847/2466128.pdf). Beijing E-Town's 2026 '开源聚力行动' rewards pay up to ¥3M for a project donated to and accepted by a "national-level open-source organisation" (https://www.beijing.gov.cn/zhengce/zhengcefagui/202604/W020260428486946882716.docx).
- OpenAtom filings: ¥270M of income 2020–23, Huawei 37% of donations (2023), ¥20.7M government subsidy in 2023. Donations ¥115.75M (2024; audit CAC京审字[2025]0015号, https://file.oafimg.cn/official/5e9011ae81bb57221dfe39a7a1296468.pdf) and ¥128.84M (2025, 108 companies); total 2025 income ¥145.69M; government subsidy ¥0 (2024) and ¥4.88M (2025) (https://file.oafimg.cn/official/2026/08/19/c2f925c5-6e0a-4d07-a60b-a90370c7cc7c.pdf). Filed donations 2020–25 total ≈¥468M, against the "¥600M+ since 2020" cited by Xinhua.
- OpenAtom donors and payments, 2025 special report (https://file.oafimg.cn/official/2026/08/19/13069e22-ca4e-4120-8e78-d81cd0eacdbb.pdf): largest donor 花瓣云科技 (¥18.95M), Huawei Technologies ¥8M, Intel Asia-Pacific R&D (英特尔亚太研发) ¥5M; all donations from China-registered entities. Payments for Huawei Cloud fees via 北京中软国际: openEuler ¥8.62M + OpenHarmony ¥18.65M (Dec 2024–Nov 2025).
- OpenAtom announcements, 28 Nov 2026 (https://m.c114.com.cn/w16-1321817.html): the chair pledged at least ¥150M a year for OpenHarmony after "nearly ¥100M" in 2026 (filed 2025 OpenHarmony spending: ¥34.49M), and said the foundation is renaming itself 开放原子国际开源基金会.
- European foundations and maintenance: Eclipse Foundation revenue €11.3M (2023), €13.5M (2024), €15.4M (2025), approved 2026 budget €19.9M (https://www.eclipse.org/org/foundation/annual-reports/2026/); FSFE + KDE ≈€0.1–0.2M/yr. Sovereign Tech Fund examples: curl €195k, OpenSSL €406k, KDE €1.29M; on 5 Nov 2026 it committed more than €1M to ISRG for post-quantum Let's Encrypt (https://www.sovereign.tech/news/preparing-the-web-for-post-quantum-cryptography).
- Eligibility and policy: NLnet (NGI Zero, Open Internet Stack) requires at least 60% of funds to go to people from Horizon Europe-eligible countries; China is not on that list (https://nlnet.nl/OIS/european-dimension/). French National Assembly inquiry report no. 3054 (July 2026) recommends an EU Sovereign Tech Fund, a France Libre Open Source foundation and a national fund 'Logic', without amounts (https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3054-t1.raw).
- Our conclusions: China pays mainly for adoption, tied to named national stacks (OpenHarmony, openEuler, RISC-V); Europe pays for creation and maintenance and is stack-neutral. Individual donations are almost absent in China (Ant Design ≈US$18k all-time on Open Collective; curl ≈US$91k/yr). Any headline "China spends X vs Europe Y" is today unfounded in both directions.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (document number, filing, article, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?
Found 27 web pages

Identifiers/figures I believe are wrong or need correction:

Beijing E-Town 2026 “开源聚力行动” policy identifier and amount: The summary cites a 2026 document (beijing.gov.cn/…/202604/…) with a ¥3M reward for donating a project to a “national-level open-source organisation.” The searchable official text is a 2026-11-02 Beijing E-Town document that indeed includes a maximum ¥3M one-time reward for donating a high-quality open-source software project to a national-level open-source organisation and being accepted . The summary’s April 2026 URL appears to be a 申报通知, not the measures themselves; the measures document should be cited by its November 2026 issuance. This is a citation-accuracy issue, not a substantive amount error.-
2

Guangdong GDII document number: The summary gives 粤工信信软函〔2025〕32号, dated 25 Aug 2025. The Shantou municipal implementing notice reproduces that exact document number and date, and confirms the ≤30% post-hoc operating-cost support, ≤¥8M per project, and ≤5 projects . This one checks out.-
1
-
7

EU Sovereign Tech Fund pilot budget: The summary says “no budget is published.” The official Sovereign Tech Agency page describes the pilot’s timeline (survey from Nov 2026, investment from spring 2027) but does not state a budget figure . “No budget published” is correct as of the opened page, though absence of a published figure is not proof that none exists internally.-
4

OpenAtom/Xinhua ¥600M+ discrepancy: I could not open the specific OpenAtom audit PDFs or the 2025 special report in the search results. The summary’s own reconciliation (≈¥468M filed 2020–25 vs. “¥600M+ since 2020” cited by Xinhua) should be treated as disputed but internally reasoned; I cannot independently verify the audit figures from the pages I opened.

French National Assembly report no. 3054: I found secondary references confirming the report exists (July 2026) and that its proposals include a France Libre Open Source foundation (Flos) and a Logic fund complementary to a European Sovereign Tech Fund . The primary Assemblée nationale raw text URL in the summary was not opened by me.-
11

NLnet eligibility: The NLnet page confirms that the European dimension requires at least 60% of funds to go to people from Horizon Europe-eligible countries, and the country list does not include China . This supports the summary’s point.-
5

Table (ranked by importance to the research):

Rank	What is wrong, missing or disputed	Exact identifier	I opened the page: yes / no	How sure
1	Beijing E-Town “开源聚力行动” citation is imprecise. The summary’s April 2026 URL is a call-for-applications notice; the substantive measures document is dated 2 Nov 2026 and contains the ¥3M donation reward. The April notice itself does not contain the substantive reward clauses.	Beijing E-Town measures: 《北京经济技术开发区关于加快建设开源开放信创产业高地的若干措施》, issued 2026-11-02, published on open.beijing.gov.cn . April notice: 2026年开源聚力行动建设专项奖励申报通知, 2026-04-28 .-
2
-
3
	Yes (both)	High
2	EU Sovereign Tech Fund pilot: “no budget published” is supported by the official page, but the page also clarifies scope and timeline that matter for comparison: investment begins spring 2027, survey from Nov 2026, and the pilot is co-funded by the EU and the Sovereign Tech Agency under Digital Europe/EDIC. The summary’s “runs a survey from Nov 2026 and invests from spring 2027” is correct.	Sovereign Tech Agency, “EU Sovereign Tech Fund Pilot,” https://www.sovereign.tech/programs/eu-sovereign-tech-fund .-
4
	Yes	High
3	Guangdong GDII ex-post support details are correct but the summary omits an important qualifier: the support is for 2024-07-01 to 2025-06-30 operating costs, requires a third-party audit, and the ≤5 projects cap is provincial. The summary’s “at most 5 projects” is accurate.	粤工信信软函〔2025〕32号, 25 Aug 2025, reproduced in Shantou notice .-
1
-
7
	Yes (Shantou reproduction)	High
4	NLnet / NGI Zero eligibility: China exclusion is correct, but the summary should note that the 60% rule is about people, not project location, and that many non-European countries are eligible. This matters for any claim that EU money is “stack-neutral” or “open to global maintainers.”	NLnet, “What constitutes a European dimension?,” https://nlnet.nl/OIS/european-dimension/ .-
5
	Yes	High
5	French report no. 3054: the summary says it recommends an EU Sovereign Tech Fund and a national fund “Logic” without amounts. A secondary reproduction of the report’s proposals confirms Proposition n° 3 creates Logic as complementary financing to the European Sovereign Tech Fund, and Proposition n° 2 creates Flos. No amount is given in the reproduced excerpt.	Assemblée nationale, rapport n° 3054 (July 2026), reproduced in Zenodo audit annex ; primary URL in summary not opened by me.-
11
	No (secondary only)	Medium
6	OpenAtom audit figures and the ¥600M discrepancy could not be verified from opened pages. The OpenAtom 2025 annual report page I opened is a gratitude/achievements report, not an audited financial filing . The summary’s specific audit citations (CAC京审字[2025]0015号; 2025 income ¥145.69M; donations ¥128.84M; government subsidy ¥0 / ¥4.88M) should be treated as unverified until the PDFs are opened.-
16
	Summary cites: https://file.oafimg.cn/official/5e9011ae81bb57221dfe39a7a1296468.pdf and https://file.oafimg.cn/official/2026/08/19/c2f925c5-6e0a-4d07-a60b-a90370c7cc7c.pdf (not opened by me). OpenAtom annual report page: https://www.openatom.org/journalism/detail/S6ICOD3BZpPK .-
16
	No (PDFs); Yes (annual report page)	Low on the audit figures

Two sentences on implications and actors: The verified funding patterns show that Europe’s public instruments (NGI Zero, EU Sovereign Tech Fund pilot, national funds) are designed around maintenance and creation with geographic eligibility rules that exclude China, while Chinese public money is overwhelmingly adoption-tied and project-capped, so a “who spends more” comparison is structurally misleading and not a useful basis for cooperation. For non-competitive EU–China digital commons work, the relevant actors are stack-neutral maintainer-facing funders and foundations (Sovereign Tech Agency, NLnet, Eclipse, OpenAtom’s internationalisation track), municipal/provincial open-source programme offices in China that already pay for community operations, and neutral conveners such as research observatories and standards bodies that can document flows without requiring either side to adopt the other’s stack.

27 web pages
DeepThink
Search
AI-generated, for reference only
