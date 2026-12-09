# Grok (web) — EN — 2026-12-09

Prompt file: protocols/llm-panel/kaiyuanshe-corpus-en.txt
Page: https://grok.com/c/308809ae-fb46-4e09-bec1-baa8ad34aee2
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on the reports and data of KAIYUANSHE (开源社), a Chinese open-source community; please use web search if you can and open the pages you cite.

SUMMARY

KAIYUANSHE has published the China Open Source Annual Report (中国开源年度报告) since 2015; its data chapters are built with X-lab/ECNU (OpenDigger, OpenRank). The 2023, 2024 and 2025 editions are in ZH and EN under CC BY-SA 4.0 (e.g. https://kaiyuanshe.github.io/2025-China-Open-Source-Report/). Since 2026 it presents itself internationally as KaiSource (www.kaisource.org).
Our recomputation from the OpenShare/OpenDigger files, 2025 (shares of active developers / developer OpenRank contribution / project OpenRank influence): EU27 20.5% / 28.9% / 6.6%; China 8.6% / 6.5% / 20.1%; US 17.0% / 22.9% / 68.7%. Gitee and AtomGit are counted entirely as China in these files. Overview metadata: https://selfoss.open-digger.cn/openshare/overview/meta.json
Chinese projects hold 13.7% of the global top-300 OpenRank in 2025 (2.1% in 2015); OpenHarmony is no. 1 in the world in 2025 (OpenRank 82,122). Chinese projects make up 25.9% of foundation OpenRank (2025), and the OpenAtom Foundation is no. 1 of 34 foundations.
Huawei's share of the OpenRank of all Chinese initiators was 39.3% in calendar 2025 and 65.1% in November 2026. The "China" scope grew from 282 to 287 projects in the 2026-10 file. Sources: https://selfoss.open-digger.cn/open_leaderboard/china/initiator/month/202611/data.json and https://selfoss.open-digger.cn/open_leaderboard/china/project/month/202611/data.json
The 2024 report counts the EU as one unit: 17.28 m active GitHub developers, 2nd; China 9.40 m, 4th. 79.1% of contributions to China-led projects come from China, and EU countries supply only about 3%.
Items from the reports' chronicles, traced by us: GPL ruling (2021)最高法知民终51号 (12 Oct 2023); SBOM standard project no. 2024-1400T-SJ, now SJ/T 12097-2026; GB 45438-2025 is AI-content labelling, not SBOM; OpenAtom Model License v1.0, released 25 Sep 2024 (https://www.openatom.cn/law/licence).
KAIYUANSHE's 2022 annual report (https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/report/2022%E5%BC%80%E6%BA%90%E7%A4%BE%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A.pdf) gives FY2022 income CNY 710,032.00, expense CNY 655,662.49, net CNY 54,369.95; we found no FY2023–25 financial statements.
The 2026 Global Open Source Development Report by X-lab (online edition updated 22 Oct 2026, https://www.x-lab.info/2026-Global-Open-Source-Development-Report/) ranks OpenHarmony first among global projects (OpenRank 75,809.42) and the OpenAtom Foundation second among foundations (99,965.35).

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (report title, case number, standard number, data file, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

Show more
Grok
Thought for 44s

Wrong / disputed identifiers in the summary

“Since 2026 it presents itself internationally as KaiSource (
www.kaisource.org)”: Official site remains kaiyuanshe.cn / KAIYUANSHE; a GitHub repo “kaisource-website” exists, but no active public presence or rebranding confirmation at 
www.kaisource.org was found. Use “not sure”.
Huawei “65.1% in November 2026”: The cited 202611 initiator file is live and shows Huawei leading (OpenRank ~20 159), but the exact percentage requires summing the full file; treat as unverified without recomputation.
OpenHarmony “OpenRank 82 122” (2025 China report context) vs 75 809.42 in the 2026 Global report: numbers differ by report/period; both appear in secondary sources.
What is wrong, missing or disputed	Exact identifier	I opened the page: yes / no (recalled from memory)	How sure
Claimed international rebrand to KaiSource / 
www.kaisource.org not supported by current official channels (still KAIYUANSHE / kaiyuanshe.cn); kaisource-website repo exists but site not confirmed	
www.kaisource.org; GitHub kaiyuanshe/kaisource-website	yes (searches + org pages)	high
Huawei share of Chinese-initiator OpenRank stated as 65.1% for Nov 2026; data file exists and Huawei ranks #1, but exact % not independently recomputed here	
selfoss.open-digger.cn/open_leaderboard/china/initiator/month/202611/data.json	yes	medium
OpenHarmony OpenRank figure (82 122 vs 75 809.42) and ranking context differ across the 2025 China report vs 2026 Global report periods	2025 China Open Source Annual Report; 2026 Global Open Source Development Report (X-lab, 
x-lab.info/2026-Global-Open-Source-Development-Report); OpenRank values	yes (report sites + secondary confirmations)	high
Meta / overview data file is live and matches the cited OpenShare/OpenDigger structure (2025 natural year)	
selfoss.open-digger.cn/openshare/overview/meta.json	yes	high
SJ/T 12097-2026 correctly identified as the SBOM data-format industry standard (implemented 2026-06-01); project number 2024-1400T-SJ not independently located	SJ/T 12097-2026	yes (standard platforms)	high
GPL case number and date correct; GB 45438-2025 is AI-content labelling (not SBOM); OpenAtom Model License v1.0 release date correct	(2021)最高法知民终51号 (12 Oct 2023); GB 45438-2025; OpenAtom Model License v1.0 (25 Sep 2024, openatom.cn/law)	yes	high

The 2025 China report site, X-lab 2026 Global report page, cited JSON endpoints, and the listed standards/case are reachable and broadly consistent with the summary; the main open points are the international naming claim and the precise Huawei percentage.

98 sources
Explore OpenDigger methodology
Analyze EU open source data
Verify 2026 data timestamps




Fast
Grok finished responding
