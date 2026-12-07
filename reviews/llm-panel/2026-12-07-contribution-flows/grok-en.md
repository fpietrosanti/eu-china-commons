# Grok (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-en.txt
Page: https://grok.com/c/00848b15-ae50-4195-a31b-2c0e3a8eb07d
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on contribution flows between European developers and China-led and US-led open-source projects; please use web search if you can and open the pages you cite.

SUMMARY

Source of the headline figures: KAIYUANSHE (开源社) China Open Source Annual Report 2025, Table 2-5 (compiled by KAIYUANSHE/X-lab from OpenDigger data; self-declared developer location; OpenRank-weighted). In 2025, EU countries in the top 10 supplied at least 3.2% of the contributions to China-led projects and at least 14.6% to US-led projects; 79.1% of the contribution to China-led projects came from developers located in China. US-led projects took 61.8% from abroad, with China the largest foreign contributor (7.81%).
Our arithmetic on that table: EU27 contribution was 45,891 OpenRank units to US-led projects vs 1,022 to China-led projects, about 45 times more.
Second, IP-based measurement: GitHub Innovation Graph (release of 28 Oct 2026, EU27 as one economy), https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv. In 2025 EU developers sent 21,241 git pushes and pull requests to China-owned repositories and 8,146,063 to US-owned repositories (about 1 : 383); EU developers were 3.8% of all foreign collaboration into China-owned repositories. Reverse flow: China → EU 11,760 (0.26% of foreign collaboration into EU-owned repositories).
Trend in the same dataset: EU → China peaked at 47,164 in 2021; China → EU fell from 39,181 (2020) to 11,760 (2025). In Q2 2026, EU → China reached 9,140 (+64% on Q2 2025) and China → EU 6,249 (+115%).
Structure: Xu et al., CIKM 2025 (https://hehao98.github.io/files/2025-github-graph.pdf) find a core–semi-periphery–periphery hierarchy, with the Netherlands, Germany, France and the UK in the core and the US and China in self-contained structural positions.
Linux kernel, share of non-merge changesets from Chinese vs EU-headquartered firms among the top-20 employers (LWN; our sums): 6.19 CN 1.8% / EU 6.6%; 7.1 CN 2.4% / EU ≥ 4.5%; 7.2 CN 1.7% / EU 6.2%; 7.3 CN 4.2% / EU 3.2% (Kylinsoft 624 of 18,765 changesets, 3.3%). Sources: https://lwn.net/Articles/1057302/, https://lwn.net/Articles/1077425/, https://lwn.net/Articles/1088776/, https://lwn.net/Articles/1100241/.
Policy: the EU Open Source Strategy, COM(2026) 503 (3 Jun 2026), has 14 KPIs in its Annex I monitoring framework; in our reading none measures cross-border contribution flows or EU participation in non-EU-led projects. WIPO GII indicator 7.3.2 (GitHub commits) does not cover China. We propose seven cooperation indicators (I1–I7) as a complement.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (report table, dataset, article, document number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?

Show more
Grok
Thought for 15s

Identifiers/figures that appear wrong or unverified:

Exact Table 2-5 numbers (EU top-10 shares 3.2%/14.6%, China 79.1%, US abroad 61.8%/China 7.81%, EU27 OpenRank 45,891 vs 1,022) not extractable as such from the public report pages opened; 79% China domestic share for China-led projects is confirmed in the preface.
Precise 2025 annual totals (EU→CN 21,241; EU→US 8,146,063; China→EU 11,760) and peak/Q2 2026 figures not fully recomputed here from the large CSV (EU is one economy code; data runs through 2026 Q2).
WIPO GII 7.3.2 coverage claim not checked in detail.
Linux 6.19/7.1/7.2 exact CN/EU % sums partially match available LWN tables but not fully recomputed.
What is wrong, missing or disputed	Exact identifier	I opened the page: yes / no (recalled from memory)	Surety
Table 2-5 exact EU/US/China OpenRank shares and absolute units not visible as quoted; 79% China domestic confirmed	KAIYUANSHE 2025 China Open Source Annual Report (data section / OSDGs); 
kaiyuanshe.github.io/2025-China-Open-Source-Report	yes	medium
Specific 2025 annual & Q2 2026 push/PR counts and ratios not independently summed from full CSV in this pass; EU treated as single economy; release timing matches	
raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv (GitHub Innovation Graph)	yes	medium
Core–semi-periphery–periphery claim broadly consistent; NL/DE/FR/UK core & US/China positions match abstract/structure discussion	Xu et al. CIKM 2025, 
hehao98.github.io/files/2025-github-graph.pdf (DOI 10.1145/3746252.3761237)	yes	high
7.3 Kylinsoft 624/3.3% confirmed; earlier CN/EU % sums only partially verified against LWN employer tables	LWN Articles 1057302 (6.19), 1077425 (7.1), 1088776 (7.2), 1100241 (7.3)	yes (key ones)	high
COM(2026) 503 exists (3 Jun 2026); Annex I monitoring KPIs present; none appear to track cross-border OSS contribution flows	COM(2026) 503 + Annexes (EU Open Source Strategy)	yes (partial; full annex snippet)	high
Proposed I1–I7 indicators and “none of 14 KPIs measure flows” are authors’ reading; no counter-example found in opened annex text	COM(2026) 503 Annex I	yes (partial)	medium

Asymmetry in flows (EU heavily contributes to US-led projects, far less to China-led; reverse flows small and recently volatile) implies that non-competitive digital-commons cooperation remains thin and structurally hierarchical rather than reciprocal. Involve EU institutions implementing the Open Source Strategy, KAIYUANSHE/X-lab, Linux Foundation / kernel maintainers, GitHub Innovation Graph maintainers, and independent academic network analysts to co-design shared measurement and low-barrier joint maintenance of commons projects.

38 sources
Analyze EU developer networks in China
Explore GitHub Innovation Graph methodology




Fast
Grok finished responding
