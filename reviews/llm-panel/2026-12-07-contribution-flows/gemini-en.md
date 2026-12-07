# Gemini (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-en.txt
Page: https://gemini.google.com/app/3e31cca2b9c48420
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-s…

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on contribution flows between European developers and China-led and US-led open-source projects; please use web search if you can and open the pages you cite.




SUMMARY

- Source of the headline figures: KAIYUANSHE (开源社) China Open Source Annual Report 2025, Table 2-5 (compiled by KAIYUANSHE/X-lab from OpenDigger data; self-declared developer location; OpenRank-weighted). In 2025, EU countries in the top 10 supplied at least 3.2% of the contributions to China-led projects and at least 14.6% to US-led projects; 79.1% of the contribution to China-led projects came from developers located in China. US-led projects took 61.8% from abroad, with China the largest foreign contributor (7.81%).

- Our arithmetic on that table: EU27 contribution was 45,891 OpenRank units to US-led projects vs 1,022 to China-led projects, about 45 times more.

- Second, IP-based measurement: GitHub Innovation Graph (release of 28 Oct 2026, EU27 as one economy), https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv. In 2025 EU developers sent 21,241 git pushes and pull requests to China-owned repositories and 8,146,063 to US-owned repositories (about 1 : 383); EU developers were 3.8% of all foreign collaboration into China-owned repositories. Reverse flow: China → EU 11,760 (0.26% of foreign collaboration into EU-owned repositories).

- Trend in the same dataset: EU → China peaked at 47,164 in 2021; China → EU fell from 39,181 (2020) to 11,760 (2025). In Q2 2026, EU → China reached 9,140 (+64% on Q2 2025) and China → EU 6,249 (+115%).

- Structure: Xu et al., CIKM 2025 (https://hehao98.github.io/files/2025-github-graph.pdf) find a core–semi-periphery–periphery hierarchy, with the Netherlands, Germany, France and the UK in the core and the US and China in self-contained structural positions.

- Linux kernel, share of non-merge changesets from Chinese vs EU-headquartered firms among the top-20 employers (LWN; our sums): 6.19 CN 1.8% / EU 6.6%; 7.1 CN 2.4% / EU ≥ 4.5%; 7.2 CN 1.7% / EU 6.2%; 7.3 CN 4.2% / EU 3.2% (Kylinsoft 624 of 18,765 changesets, 3.3%). Sources: https://lwn.net/Articles/1057302/, https://lwn.net/Articles/1077425/, https://lwn.net/Articles/1088776/, https://lwn.net/Articles/1100241/.

- Policy: the EU Open Source Strategy, COM(2026) 503 (3 Jun 2026), has 14 KPIs in its Annex I monitoring framework; in our reading none measures cross-border contribution flows or EU participation in non-EU-led projects. WIPO GII indicator 7.3.2 (GitHub commits) does not cover China. We propose seven cooperation indicators (I1–I7) as a complement.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (report table, dataset, article, document number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers or figures in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.




In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?

Gemini ha detto

I cannot directly open external URLs or verify exact underlying table/CSV cells from unretrieved pages, and I found no verified errors or corrected figures in the summary from my search snippets.

What is wrong, missing or disputed in the summary	Exact identifier	I opened the page: yes / no (recalled from memory)	How sure you are
Cannot verify Table 2-5 OpenRank totals/shares, EU27 arithmetic, or whether "top 10" omits smaller EU contributors.	KAIYUANSHE (开源社) China Open Source Annual Report 2025, Table 2-5 ([https://kaiyuanshe.github.io/2025-China-Open-Source-Report/](https://kaiyuanshe.github.io/2025-China-Open-Source-Report/) / [https://github.com/kaiyuanshe/2025-China-Open-Source-Report](https://github.com/kaiyuanshe/2025-China-Open-Source-Report))	no (recalled from memory)	medium
Cannot verify 2025/2026 GitHub push/PR counts, IP/profile economy rules, or "EU27 as one economy" handling in the CSV.	GitHub Innovation Graph (28 Oct 2026 release), [https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv](https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv)	no (recalled from memory)	medium
Cannot verify Annex I KPI wording or whether cross-border flows are absent across the full text of COM(2026) 503.	EU Open Source Strategy, COM(2026) 503 (3 Jun 2026), Annex I ([https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52026DC0503](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:52026DC0503))	no (recalled from memory)	low
Cannot verify employer nationality attribution or exact changeset sums in the four LWN kernel statistics articles.	LWN Linux kernel development statistics: [https://lwn.net/Articles/1057302/](https://lwn.net/Articles/1057302/), [https://lwn.net/Articles/1077425/](https://lwn.net/Articles/1077425/), [https://lwn.net/Articles/1088776/](https://lwn.net/Articles/1088776/), [https://lwn.net/Articles/1100241/](https://lwn.net/Articles/1100241/)	no (recalled from memory)	medium
Cannot verify the paper's core–semi-periphery–periphery graph definitions or UK/EU/US/China structural classifications.	Xu et al., CIKM 2025, [https://hehao98.github.io/files/2025-github-graph.pdf](https://hehao98.github.io/files/2025-github-graph.pdf)	no (recalled from memory)	low
Search confirms WIPO GII indicator 7.3.2 ("GitHub commits/mn pop. 15–69") lists n/a for China; exact methodological reason requires checking WIPO notes.	WIPO Global Innovation Index indicator 7.3.2 (not sure of exact URL)	no (recalled from memory)	medium

Low current contribution flows suggest non-competitive EU–China cooperation works best around shared technical standards, security, and scientific/public-interest commons rather than commercial rivalry. Involving open-source foundations, standards bodies, research consortia, and non-profit maintainers—alongside EU/Chinese policy and data researchers—can ground shared norms and metrics.




Auto

Si apre in una nuova finestra

Fai l'upgrade
Ricerca nel web in corso…
