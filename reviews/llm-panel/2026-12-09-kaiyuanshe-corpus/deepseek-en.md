# DeepSeek (web) — EN — 2026-12-09

Prompt file: protocols/llm-panel/kaiyuanshe-corpus-en.txt
Page: https://chat.deepseek.com/a/chat/s/8a8a8d75-ed76-47f5-b7de-9ce46970cc0c
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on the reports and data of KAIYUANSHE (开源社), a Chinese open-source community; please use web search if you can and open the pages you cite.

SUMMARY
- KAIYUANSHE has published the China Open Source Annual Report (中国开源年度报告) since 2015; its data chapters are built with X-lab/ECNU (OpenDigger, OpenRank). The 2023, 2024 and 2025 editions are in ZH and EN under CC BY-SA 4.0 (e.g. https://kaiyuanshe.github.io/2025-China-Open-Source-Report/). Since 2026 it presents itself internationally as KaiSource (www.kaisource.org).
- Our recomputation from the OpenShare/OpenDigger files, 2025 (shares of active developers / developer OpenRank contribution / project OpenRank influence): EU27 20.5% / 28.9% / 6.6%; China 8.6% / 6.5% / 20.1%; US 17.0% / 22.9% / 68.7%. Gitee and AtomGit are counted entirely as China in these files. Overview metadata: https://selfoss.open-digger.cn/openshare/overview/meta.json
- Chinese projects hold 13.7% of the global top-300 OpenRank in 2025 (2.1% in 2015); OpenHarmony is no. 1 in the world in 2025 (OpenRank 82,122). Chinese projects make up 25.9% of foundation OpenRank (2025), and the OpenAtom Foundation is no. 1 of 34 foundations.
- Huawei's share of the OpenRank of all Chinese initiators was 39.3% in calendar 2025 and 65.1% in November 2026. The "China" scope grew from 282 to 287 projects in the 2026-10 file. Sources: https://selfoss.open-digger.cn/open_leaderboard/china/initiator/month/202611/data.json and https://selfoss.open-digger.cn/open_leaderboard/china/project/month/202611/data.json
- The 2024 report counts the EU as one unit: 17.28 m active GitHub developers, 2nd; China 9.40 m, 4th. 79.1% of contributions to China-led projects come from China, and EU countries supply only about 3%.
- Items from the reports' chronicles, traced by us: GPL ruling (2021)最高法知民终51号 (12 Oct 2023); SBOM standard project no. 2024-1400T-SJ, now SJ/T 12097-2026; GB 45438-2025 is AI-content labelling, not SBOM; OpenAtom Model License v1.0, released 25 Sep 2024 (https://www.openatom.cn/law/licence).
- KAIYUANSHE's 2022 annual report (https://raw.githubusercontent.com/kaiyuanshe/kaisource-website/main/public/report/2022%E5%BC%80%E6%BA%90%E7%A4%BE%E5%B9%B4%E5%BA%A6%E6%8A%A5%E5%91%8A.pdf) gives FY2022 income CNY 710,032.00, expense CNY 655,662.49, net CNY 54,369.95; we found no FY2023–25 financial statements.
- The 2026 Global Open Source Development Report by X-lab (online edition updated 22 Oct 2026, https://www.x-lab.info/2026-Global-Open-Source-Development-Report/) ranks OpenHarmony first among global projects (OpenRank 75,809.42) and the OpenAtom Foundation second among foundations (99,965.35).

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (report title, case number, standard number, data file, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.
Found 14 web pages

Identifiers in the summary that I believe are wrong:

“Since 2026 it presents itself internationally as KaiSource (www.kaisource.org)” — The official KaiSource charter (2025 revision) states: “The English name of KaiSource is ‘KAIYUANSHE’, the official website address is: https://kaiyuanshe.cn” . The summary's statement that it “presents itself internationally as KaiSource” since 2026 has a directionality problem: KaiSource is the outward-facing English brand, but the charter still designates KAIYUANSHE as the English name and kaiyuanshe.cn as the official website. “Since 2026” is not supported by the retrieved pages (the about page does not indicate a 2026 rename) .-
3
-
10

“SJ/T 12097-2026” — This identifier itself is correct . The summary says “SBOM standard project no. 2024-1400T-SJ, now SJ/T 12097-2026”; the “2024-1400T-SJ” project number is not verified in the retrieved pages and should be marked “not sure”. The title of SJ/T 12097-2026 is “Information Technology — Software Bill of Materials Data Format Specification”, which is an industry standard (SJ/T), not a national standard (GB) .-
5
-
12

“GB 45438-2025 is AI-content labelling, not SBOM” — This is correct. The full title of GB 45438-2025 is “Cybersecurity Technology — Labelling Method for Artificial Intelligence Generated Synthetic Content” . The summary's correction is accurate.-
6
-
13

Supplementary note (outside the table): The summary says “2026 Global Open Source Development Report by X-lab” ranks OpenHarmony first with OpenRank 75,809.42; the retrieved pages do not contain x-lab.info data for that report, so it cannot be verified. The 2024 report link in the summary (kaiyuanshe.github.io/2024-China-Open-Source-Report/) is confirmed as existing in the WeChat announcement , but the specific figures for the EU and China (17.28 m / 9.40 m) were not verified in the retrieved pages.

#	What is wrong / missing / disputed in the summary	Exact identifier	I opened the page	Certainty
1	The claim “Since 2026 it presents itself internationally as KaiSource” is inaccurate or lacks a basis. The official charter (2025 revision) still states that the English name is “KAIYUANSHE” and the official website is kaiyuanshe.cn; KaiSource is the English brand name used externally, but the charter does not mention a “2026 rebranding”	KaiSource Charter, Art. 2: “The English name of KaiSource is ‘KAIYUANSHE’, the official website address is: https://kaiyuanshe.cn” ; https://www.kaisource.org/about -
3
-
10
	Yes	High
2	The original SBOM project number “2024-1400T-SJ” is unverifiable. The final standard number SJ/T 12097-2026 is correct, but only the final standard information can be confirmed; the project number is not found in the retrieved records	SJ/T 12097-2026, “Information Technology — Software Bill of Materials Data Format Specification”, published 2026-03-11, implemented 2026-06-01 ; project number 2024-1400T-SJ: not sure-
5
-
12
	Yes	Medium
3	The summary says “the 2023, 2024 and 2025 editions are in ZH and EN under CC BY-SA 4.0”. The retrieved pages do not display the CC BY-SA 4.0 statement (the 2025 English report page exists, but the license is not displayed in the retrieved content); the license claim requires additional verification	https://kaiyuanshe.github.io/2025-China-Open-Source-Report/en/ ; https://kaiyuanshe.github.io/2024-China-Open-Source-Report/-
1
	Yes (2025 EN; 2024 announcement)	Low (license not verified)
4	The summary says “the OpenAtom Model License v1.0 was released on 25 Sep 2024”. The OpenAtom official page confirms 2024-09-25, consistent with the summary. No error, but the summary fails to mention that the same page also released the OpenAtom Open Hardware License v1.0 (2024-12-20)	OpenAtom Model License, Version 1.0, released 2024-09-25 ; https://preview.openatom.cn/law/licence-
4
	Yes	High
5	The summary's claim about GPL ruling “最高法知民终51号 (12 Oct 2023)” is not found in the retrieved pages and cannot be verified. “GPL ruling” and the case number need independent verification; this entry is marked “not sure”	Case number: 最高法知民终51号; date 2023-10-12: not sure	No (not in retrieved results)	Low
6	The summary says “the 2026 Global Open Source Development Report by X-lab (online edition updated 22 Oct 2026)” ranks OpenHarmony first (75,809.42) and OpenAtom second (99,965.35). The retrieved pages contain no content from x-lab.info, so the figures and ranking cannot be verified; the summary's OpenRank values also differ from its own 2025 report (82,122), indicating possible version confusion	https://www.x-lab.info/2026-Global-Open-Source-Development-Report/: not sure	No	Low
14 web pages
DeepThink
Search
AI-generated, for reference only
