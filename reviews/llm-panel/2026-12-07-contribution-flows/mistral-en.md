# Mistral Le Chat (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-en.txt
Page: https://chat.mistral.ai/work/5424283c-55fe-4088-8966-3618c1796294
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on contribution flows between European developers and China-led and US-led open-source projects; please use web search if you can and open the pages you cite.




SUMMARY

\- Source of the headline figures: KAIYUANSHE (开源社) China Open Source Annual Report 2025, Table 2-5 (compiled by KAIYUANSHE/X-lab from OpenDigger data; self-declared developer location; OpenRank-weighted). In 2025, EU countries in the top 10 supplied at least 3.2% of the contributions to China-led projects and at least 14.6% to US-led projects; 79.1% of the contribution to China-led projects came from developers located in China. US-led projects took 61.8% from abroad, with China the largest foreign contributor (7.81%).

\- Our arithmetic on that table: EU27 contribution was 45,891 OpenRank units to US-led projects vs 1,022 to China-led projects, about 45 times more.

\- Second, IP-based measurement: GitHub Innovation Graph (release of 28 Oct 2026, EU27 as one economy), https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv. In 2025 EU developers sent 21,241 git pushes and pull requests to China-owned repositories and 8,146,063 to US-owned repositories (about 1 : 383); EU developers were 3.8% of all foreign collaboration into China-owned repositories. Reverse flow: China → EU 11,760 (0.26% of foreign collaboration into EU-owned repositories).

\- Trend in the same dataset: EU → China peaked at 47,164 in 2021; China → EU fell from 39,181 (2020) to 11,760 (2025). In Q2 2026, EU → China reached 9,140 (+64% on Q2 2025) and China → EU 6,249 (+115%).

\- Structure: Xu et al., CIKM 2025 (https://hehao98.github.io/files/2025-github-graph.pdf) find a core–semi-periphery–periphery hierarchy, with the Netherlands, Germany, France and the UK in the core and the US and China in self-contained structural positions.

\- Linux kernel, share of non-merge changesets from Chinese vs EU-headquartered firms among the top-20 employers (LWN; our sums): 6.19 CN 1.8% / EU 6.6%; 7.1 CN 2.4% / EU ≥ 4.5%; 7.2 CN 1.7% / EU 6.2%; 7.3 CN 4.2% / EU 3.2% (Kylinsoft 624 of 18,765 changesets, 3.3%). Sources: https://lwn.net/Articles/1057302/, https://lwn.net/Articles/1077425/, https://lwn.net/Articles/1088776/, https://lwn.net/Articles/1100241/.

\- Policy: the EU Open Source Strategy, COM(2026) 503 (3 Jun 2026), has 14 KPIs in its Annex I monitoring framework; in our reading none measures cross-border contribution flows or EU participation in non-EU-led projects. WIPO GII indicator 7.3.2 (GitHub commits) does not cover China. We propose seven cooperation indicators (I1–I7) as a complement.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (report table, dataset, article, document number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.




In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?

Show more
12:44pm
Ran a web search · Ran 3 searches

Figures/identifiers I checked and would correct or flag:

"Table 2-5" → the report's own label is 表 2.5 / Table 2.5 in the  数据篇 chapter. The prose there says the shares are 2024 data ("2024 年，其本土开发者贡献仅占 38.21%"), while the table title says 2025, so the year attribution is ambiguous inside the source itself; the report says 79.14% domestic (summary's 79.1% is fine), 7.81% China→US confirmed. The report nowhere states "self-declared developer location" on that page.
The China-led top-10 list includes the United Kingdom (GB), which is not EU27; only DE, CZ, BG, SE are EU members in it. If the 3.2%/14.6% EU sums accidentally included GB, they are overstated. I could not verify 3.2%/14.6% or the 45,891 vs 1,022 OpenRank units (table values not extractable).
Xu et al. does not say the US and China hold "self-contained structural positions"; the dendrogram places the US and China in a branch alongside periphery/semi-periphery economies, and the core also includes Canada and Spain, which the summary omits.
#
	
What is wrong / missing / disputed
	
Exact identifier
	
Opened the page
	
Confidence

1	Table label is 表 2.5, not "Table 2-5"; prose attributes shares to 2024, table title to 2025; 79.14% (not 79.1%); "self-declared location" not stated on page	KAIYUANSHE 2025 COSR, 数据篇 §2.2.5,  https://kaiyuanshe.github.io/2025-China-Open-Source-Report/data (EN: /en/data.html)	Yes	High
2	China-led top-10 includes GB (non-EU); EU27 sums (3.2%, 14.6%) and 45,891 vs 1,022 OpenRank units unverifiable from the published page	same 表 2.5, Top-10 columns	Yes	Medium
3	Paper does not describe US/China as "self-contained"; both sit in a branch with periphery economies; core also includes Canada and Spain, not only NL/DE/FR/UK	Xu et al., CIKM '25, DOI 10.1145/3746252.3761237,  https://hehao98.github.io/files/2025-github-graph.pdf	Yes	High
4	18,765 non-merge changesets in 7.3 confirmed; Kylinsoft in top-20 confirmed, but the 624-changeset figure was not extractable from the page; all CN/EU shares are your own sums, not published as such	LWN 1100241 (7.3, 19 Oct 2026), 1088776 (7.2), 1077425 (7.1), 1057302 (6.19)	Yes (all four)	Medium
5	Dataset, codes (EU/CN) and the 28 Oct 2026 "add Q2 2026 data" release confirmed; specific values (21,241; 8,146,063; 47,164; 11,760; 9,140; 6,249) not verifiable because the CSV fetch truncated; note you compare an annual peak (2021) with quarterly Q2 2026 figures	GitHub Innovation Graph, economy_collaborators.csv, release "add Q2 2026 data", 28 Oct 2026	Yes (partial fetch)	Medium
6	Both confirmed: exactly 14 KPIs in Annex I, none on cross-border contribution flows, no China mention; GII 7.3.2 lists years 2019–2025 and its economy table contains no China row	COM(2026) 503 annexes,  https://ec.europa.eu/transparency/documents-register/api/files/COM(2026)503_1/090166e52f98caec ; WIPO GII indicator 7.3.2,  https://www.wipo.int/gii-ranking/en/indicators/732	Yes (both)	High

Implication (two sentences): The evidence shows EU participation in China-led commons is real but an order of magnitude smaller than in US-led ones, so non-competitive cooperation should focus on durable, low-political-risk channels: joint maintenance of critical dependencies, standards work, and funding stewardship where reciprocity is verifiable. Involve the European Commission (DIGIT/CNECT, using the COM(2026) 503 KPI framework as the natural place to add flow indicators), national digital agencies, the Linux Foundation and OpenEuler/openKylin communities, stewardship bodies like Eclipse and OW2, plus X-lab/OpenDigger and GitHub for shared measurement.

Sources
12:44pm
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
EU-China open-source collaboration gaps
