# GLM via Z.ai (web, free) — EN — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-en.txt
Page: https://chat.z.ai/c/b1d71fb1-2f7d-4538-b75d-112eb58d95ce
Level D: model output, not a source. Page text as captured (UI labels included).

---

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
Show full message
Thought Process

I'll verify the cited sources by searching the web in parallel, then open the most important ones.

1 Searches

The KAIYUANSHE report and the GitHub Innovation Graph economy-collaborators page are confirmed. Let me fetch the remaining sources — the dataset CSV, the CIKM paper, LWN articles, EU COM document, and WIPO GII indicator — in parallel.

Explored 4 files，1 Searches

Let me try once more to confirm the CIKM paper, the EU COM document number, the WIPO indicator, and the GitHub Innovation Graph release date — these are the identifiers I have least confidence in.

Explored 1 files，1 Searches

Good — the WIPO indicator 7.3.2 URL is confirmed. Let me verify whether that indicator covers China, and check the EU COM document number and date more directly.

Explored 4 files

I verified the sources via web search and by opening the key pages. Below are the issues I found, ranked by importance to your research note. First, the identifiers/figures I believe are wrong or could not confirm:

Wrong / unverified (with correction):

WIPO GII 7.3.2 "does not cover China" — likely wrong. The indicator ranks 137 economies on GitHub commits/mn pop 15–69; China is absent from the top 20, plausibly because per-capita normalization lowers its rank (US is rank 14 with 4.34 M commits), not because it is excluded. Correct phrasing: "China is not in the top 20 of 137 ranked economies; full exclusion not confirmed."
CIKM 2025 paper PDF — URL resolves but content was not retrievable; the core/semi-periphery/periphery placement of NL/DE/FR/UK and US/CN: not sure.
GitHub Innovation Graph "release of 28 Oct 2026" — dataset confirmed; the specific release date: not sure (quarterly updates exist, e.g. a Q1 2026 update is referenced, but no dated 28 Oct 2026 note was found).
KAIYUANSHE "Table 2-5" — headline figures confirmed (79.14 % domestic for China-led; 38.21 % domestic / 61.79 % abroad for US-led; China 7.81 %, Germany 6.84 % to US-led); the table number "2-5" itself: not sure (not visible in press coverage).
#
	
WHAT IS WRONG, MISSING OR DISPUTED
	
EXACT IDENTIFIER (TABLE / DATASET / ARTICLE / DOCUMENT / URL)
	
I OPENED THE PAGE
	
CONFIDENCE

1	The structural core–semi-periphery–periphery finding and the placement of NL/DE/FR/UK in the core and US/CN in "self-contained" positions could not be verified. The URL resolves but WebFetch returned no extractable text on two attempts, so the paper's actual claims, title, author list and venue (CIKM 2025) are unconfirmed.	Xu et al., CIKM 2025, https://hehao98.github.io/files/2025-github-graph.pdf	No (URL resolved; content not retrievable)	Low
2	All derived IP-measurement figures were not independently recomputed: EU→CN 21,241 (2025); EU→US 8,146,063 (2025); ratio ≈ 1 : 383; EU = 3.8 % of foreign collaboration into CN-owned repos; CN→EU 11,760 (0.26 %); 2021 peak 47,164; 2020→2025 decline 39,181 → 11,760; Q2 2026 EU→CN 9,140 (+64 %) and CN→EU 6,249 (+115 %). The CSV header (weight,source,destination,year,quarter) and the EU aggregate code are confirmed, but I only sampled the first rows of the 86,664-line file — the sums above are yours, not re-checked. Separately, the claimed "release of 28 Oct 2026" could not be confirmed.	GitHub Innovation Graph, economy_collaborators.csv, https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv ; metric page https://innovationgraph.github.com/global-metrics/economy-collaborators	Yes (header + sample rows; full file not summed; release-notes page not found)	Low (derived numbers) / Medium (dataset & EU-aggregate code)
3	"Does not cover China" is likely imprecise. The indicator ranks 137 economies on "GitHub commits/mn pop. 15–69"; the US appears at rank 14 (59.04, 4.34 M commits). China is not in the top 20 of 137, which is more plausibly a per-capita-normalization effect than an exclusion — your note's policy argument ("WIPO does not cover China") may therefore overstate the gap.	WIPO GII indicator 7.3.2, https://www.wipo.int/gii-ranking/en/indicators/732	Yes	Medium
4	The Communication number COM(2026) 503 and the date 3 June 2026 are confirmed (it accompanies the European Technological Sovereignty Package). However, the existence of an "Annex I monitoring framework with 14 KPIs" and the claim that none measures cross-border contribution flows or EU participation in non-EU-led projects could not be verified from the public landing page — annexes are linked but I did not open them. Your I1–I7 proposal rests on this reading, so it should be checked against the actual annex.	EU Open Source Strategy, COM(2026) 503, 3 Jun 2026, https://digital-strategy.ec.europa.eu/en/library/communication-european-tech-sovereignty-accompanied-eu-open-source-strategy	Yes (landing page; annexes not opened)	Medium (document yes; "14 KPIs" and "none on cross-border flows" no)
5	Headline KAIYUANSHE figures are confirmed from press coverage (China-led 79.14 % domestic; US-led 38.21 % domestic / 61.79 % abroad; China 7.81 %, Germany 6.84 %, Canada 5.06 % to US-led; US 6.27 %, Canada 1.59 % to China-led). But: (a) the specific table label "2-5" is not visible in the press summaries; (b) your EU-aggregate arithmetic (≥ 3.2 % to China-led, ≥ 14.6 % to US-led; EU27 = 45,891 OpenRank to US-led vs 1,022 to China-led; ~45×) is your own computation on a table I have not opened directly; (c) the "compiled by KAIYUANSHE/X-lab from OpenDigger data" provenance is plausible (X-lab compiles OpenRank) but not confirmed for this specific table.	KAIYUANSHE / X-lab, China Open Source Annual Report 2025, Table 2-5 (claimed); press mirror: https://news.qq.com/rain/a/20260625A0293E00	No (original report table not opened; press summaries opened)	Medium (headline figures yes; table number, EU sums and provenance no)
6	LWN figures are partially verified. Kernel 7.2 (LWN 1088776, pub. 17 Aug 2026): Kylin 278/16,418 = 1.7 % ✓ matches your "7.2 CN 1.7 %"; EU firms in the top 20 — SUSE 2.2 %, BayLibre 1.2 %, Bootlin 1.2 % — sum to ≈ 4.6 %, consistent with your "7.2 EU ≥ 4.5 %". Kernel 7.3 (LWN 1100241, pub. 19 Oct 2026): Kylinsoft 624/18,765 = 3.3 % ✓ matches your parenthetical, but your "7.3 CN 4.2 %" and "7.3 EU 3.2 %" are your own top-20 sums (only the top 10 was visible to me; no EU firm appeared there, so the EU 3.2 % would come from ranks 11–20, unverified). Kernels 6.19 (1057302) and 7.1 (1077425) were not opened.	LWN: 6.19 https://lwn.net/Articles/1057302/ ; 7.1 https://lwn.net/Articles/1077425/ ; 7.2 https://lwn.net/Articles/1088776/ ; 7.3 https://lwn.net/Articles/1100241/	Yes for 7.2 and 7.3; No for 6.19 and 7.1	Medium (2 of 4 articles confirmed and matching; 2 not opened; per-release CN/EU aggregates are user-computed)

The 45× OpenRank gap and the 1 : 383 git-push gap show the EU–China segment of the digital commons is structurally marginal and was shrinking until 2025, so non-competitive cooperation should focus on neutral shared infrastructure (Linux kernel, open AI model registries, interoperability standards) and on the contribution-flow indicators that neither COM(2026) 503 nor WIPO GII currently tracks. Convene OpenAtom Foundation and KAIYUANSHE with DG CNECT / the EU Open Source Strategy team, Eclipse Foundation, FSFE, NGI Zero, Sovereign Tech Agency and Linux Foundation Europe, with GitHub, WIPO and OSI as neutral facilitators.

Plugins
Connect IM
GLM-5.2
Max
