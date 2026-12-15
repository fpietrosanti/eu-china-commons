# GLM via Z.ai (web, free) — EN — 2026-12-15

Prompt file: protocols/llm-panel/cn-oss-landscape-en.txt
Page: https://chat.z.ai/c/b2918220-11c4-40fa-856c-99f8256a9680
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on the most relevant and most used open-source projects of Chinese origin and on Chinese code platforms (Gitee, AtomGit/GitCode, GitHub); please use web search if you can and open the pages you cite.

SUMMARY
- Source of the rankings: the 2025 China Open Source Annual Report (COSR25, KAIYUANSHE/开源社, published 22 Jun 2026, https://github.com/kaiyuanshe/2025-China-Open-Source-Report). By OpenRank 2025, OpenHarmony is the #1 open-source project worldwide (60,089) and openEuler is #10 (16,258); both are OpenAtom Foundation projects seeded by Huawei. Huawei is the #2 company worldwide (89,369), behind Microsoft (205,597).
- AI models: Qwen has 20% of downloads of models above 1B parameters (Meta 23.2%, DeepSeek 3.8%) [COSR25]. Hugging Face's report of 17 Mar 2026 (https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026) says Chinese models had 41% of downloads over the past year and Qwen has more than 113,000 derivative models. Alibaba published Qwen4-35B-A3B on Hugging Face on 3 Dec 2026 under Apache-2.0.
- Most-starred China-originated GitHub repos on 4 Dec 2026: deepseek-ai/deepseek-harness 290,592 (MIT, created 13 Aug 2026), langgenius/dify 162,379, DeepSeek-V3 about 105k, Ant Design 100,478, RAGFlow 95,114, ECharts 67,864.
- Contributors: in 2024, 79.14% of contributions to China-led projects came from inside China, against 38.21% domestic contributions for US-led projects [COSR25]. The 2nd OpenHarmony global technical conference was held in Prague in Oct 2026, after the first in Florence in 2025.
- Platforms: GitHub Octoverse 2026 (28 Oct 2026) counts 12.4 M developer accounts in China (#3 after the US, 38.3 M, and India, 32.0 M); COSR25 counts >2.1 m active Chinese developers on GitHub at end-2025. Gitee self-reports over 14 million registered members and 40 million projects (https://gitee.com/about_us); AtomGit (merged with GitCode, Oct 2025) self-reports >13 m registered users (Nov 2026).
- Migration: the Gitee repos openeuler/kernel and mindspore/mindspore are closed (关闭; last pushes 4 Jan 2026 and 24 Jan 2026), and openeuler/kernel points to atomgit.com/openeuler/kernel. AtomGit repo metrics cannot be read anonymously (API returns 401).
- Gitee-native projects with the most stars are Java back-office scaffolds and utilities (Sa-Token, Pig, RuoYi-Vue, Hutool, JeecgBoot). Many Chinese-origin infrastructure projects were donated to the Apache Software Foundation (Doris, ECharts, Dubbo, RocketMQ, APISIX, ShardingSphere).
- Official aggregates (Nov 2026, relayed by Guangming, https://m.gmw.cn/2026-11/21/content_1304587920.htm): Chinese open models passed 10 bn cumulative downloads (MIIT data) and ranked first on OpenRouter weekly tokens for 29 consecutive weeks.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (report, repository, dataset, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words. 
Show full message
Thought Process

I'll verify the key claims with web searches and open the cited pages where possible.

1 Searches

Let me open the key cited pages directly to verify the claims.

Explored 5 files

Let me verify more specific claims: the GitHub repo star counts, AtomGit/GitCode merge details, and the COSR25 chapter content.

Explored 5 files

Let me verify the remaining specific claims about OpenRank, Qwen download share, AtomGit users, and the Apache donations.

1 Searches

Let me verify the remaining OpenRank and contributor numbers, plus the other GitHub star counts and the Florence conference.

1 Searches

Let me check the COSR25 data chapter directly and verify the remaining repo star counts.

Explored 5 files

Two identifiers in the summary look wrong:

AtomGit ">13 m registered users (Nov 2026)" — Baidu Baike (https://baike.baidu.com/en/item/AtomGit/2993770) says "more than 11 million registered users" as of 2026; the official About Us page (https://docs.gitcode.com/en/docs/help/home/aboutus) gives no AtomGit user count, only stating that GitCode covers CSDN's "52 million developer user base". The 13 m figure is not supported by either page I opened.
"AtomGit (merged with GitCode, Oct 2025)" — official docs describe a "deep integration and upgrade" (深度融合) on 28 Oct 2025, jointly promoted by GitCode, the OpenAtom Open Source Foundation and partners; not a merger of two equal entities.

Pages I did open and confirm: Hugging Face spring-2026 blog (17 Mar 2026; 41%; 113 k+ Qwen derivatives), GitHub Octoverse 2026 (28 Oct 2026; US 38.3 m / India 32.0 m / China 12.4 m), Gitee About Us (14 m members, 40 m projects), the Guangming article (21 Nov 2026; 10 bn MIIT downloads; 29 weeks #1 on OpenRouter), and the Gitee openeuler/kernel closure notice pointing to atomgit.com/openeuler/kernel. Several COSR25 internal numbers below I could not extract from the public GitHub/Pages files and treat as unverified, not wrong.

#
	
WHAT IS WRONG, MISSING OR DISPUTED
	
EXACT IDENTIFIER (REPORT / REPO / DATASET / URL)
	
I OPENED THE PAGE
	
CONFIDENCE

1	AtomGit registered-user count is overstated. Summary says ">13 m (Nov 2026)"; Baidu Baike says "more than 11 million" as of 2026, and the official About Us page gives no AtomGit-specific figure (only GitCode's coverage of CSDN's 52 m user base).	baike.baidu.com/en/item/AtomGit/2993770 ; docs.gitcode.com/en/docs/help/home/aboutus	yes	medium
2	"AtomGit merged with GitCode, Oct 2025" is the wrong characterisation. Official wording is a "deep integration and upgrade" (深度融合) on 28 Oct 2025, jointly with OpenAtom Foundation partners — not a merger.	docs.gitcode.com/en/docs/help/home/aboutus	yes	high
3	OpenRank 2025 specific values — OpenHarmony 60,089 (#1), openEuler 16,258 (#10), Huawei 89,369 (#2), Microsoft 205,597 — could not be extracted from the COSR25 GitHub landing page or the GitHub Pages index I opened. The underlying OpenRank dataset is produced by X-lab and may live in a separate file/repo; treat the numbers as plausible-but-unverified until the COSR25 data chapter or the X-lab OpenRank 2025 release is opened directly.	github.com/kaiyuanshe/2025-China-Open-Source-Report ; kaiyuanshe.github.io/2025-China-Open-Source-Report/	no (landing/index pages opened; data chapter content not extracted)	low
4	"Qwen 20% / Meta 23.2% / DeepSeek 3.8% of downloads of models above 1B parameters" attributed to COSR25 — not visible on the public GitHub landing page or Pages index. The exact parameter threshold (">1B") and the three percentages need primary-source confirmation; Hugging Face's own spring-2026 blog gives a different cut (41% Chinese-model share over the past year) and does not split by Meta/Qwen/DeepSeek at the >1B threshold.	github.com/kaiyuanshe/2025-China-Open-Source-Report ; huggingface.co/blog/huggingface/state-of-os-hf-spring-2026	no (COSR25 chapter not extracted; HF blog opened)	low
5	"79.14% of 2024 contributions to China-led projects from inside China vs 38.21% domestic for US-led projects" attributed to COSR25 — not extractable from the public GitHub landing page or Pages index. Methodology (how "China-led"/"US-led" and "domestic" are defined) is also not visible without the data chapter.	github.com/kaiyuanshe/2025-China-Open-Source-Report	no (page opened, specific chapter not extracted)	low
6	The summary claims both openeuler/kernel and mindspore/mindspore on Gitee are closed with last pushes on 4 Jan 2026 and 24 Jan 2026 respectively, and that the AtomGit API returns 401 anonymously. I confirmed openeuler/kernel is closed and points to atomgit.com/openeuler/kernel, but did not open the mindspore/mindspore Gitee repo to confirm its closure or last-push date, and did not test the AtomGit API 401 directly.	gitee.com/openeuler/kernel (opened, confirmed) ; gitee.com/mindspore/mindspore (not opened) ; atomgit.com API (not tested)	partial	low
Plugins
Connect IM
GLM-5.2
Max
