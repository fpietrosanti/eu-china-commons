# Synthesis: LLM panel round 3 on CONTRIBUTION-FLOWS (7 Dec 2026)

Level D throughout: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V below were checked by us against a page we fetched on 7 Dec 2026.
Prompt: `protocols/llm-panel/contribution-flows-{en,zh}.txt` (prompt v3: a summary of `docs/CONTRIBUTION-FLOWS.md` plus a task asking for a ranked table of at most 6 rows with identifier, "I opened the page: yes/no" and confidence, wrong identifiers first, and a two-sentence mission question). Chapter: `docs/CONTRIBUTION-FLOWS.md`. Answers: `reviews/llm-panel/2026-12-07-contribution-flows/` (10 files). Earlier rounds: `../2026-12-07-pilot-gpl-case-law/SYNTHESIS.md`, `../2026-12-07-cra-sbom-cn/SYNTHESIS.md`.

Check labels: **V** verified on a page we fetched (quote or field given); **R** reported by a third party we fetched; **U** could not verify; **X** the model's claim is wrong or invented (reason given). Archive file names are in `sources/archive/` (see `index.tsv`).

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes | yes | complete |
| GLM (Z.ai) | yes | **truncated** | ZH capture stops in table row 2 (the model was still writing; the runner flag for this run is "ved"). 2 rows usable. |
| Mistral Le Chat | yes | yes | complete |
| Gemini | yes | yes | complete |
| Grok | yes | yes | complete |
| Qwen | **missing** | **empty** | EN: the runner logged "prompt not found in page text; not saved to repo"; the raw capture shows a fresh, empty chat, so the prompt was not submitted. ZH: captured while Qwen was still in its "Reading sources… / Skip" retrieval phase; no answer text at all. Same failure pattern as Qwen's earlier "Salta" runs in `data/llm-runs.tsv`. No quota or login message visible. |
| DeepSeek | – | – | Not attempted: absent from the runner list in `panel.log` for this run (logged in per LLM-PANEL-REVIEW, so a runner configuration gap, not a quota). |
| Kimi | – | – | Not attempted (free credits used up, per LLM-PANEL-REVIEW). |

So this round has **no usable Chinese-vendor answer except Z.ai-EN and two rows of Z.ai-ZH**. The "Chinese vs Western" comparison below is therefore thin.

## A. Per model

**ChatGPT** (EN, ZH). Six rows each, all "opened: yes". The most useful answer of the round. EN: all six rows hold up. It added the Innovation Graph datasheet caveats the chapter does not state (100-developer reporting threshold per economy and period, public repositories only; V). It noticed that the datasheet header still reads "Version 1.0.10, last updated 2026-05-08" (V, but the release v1.0.12 of 28 Oct 2026 exists: the date in our summary is right). It explained precisely why "the US and China keep self-contained structural positions" compresses two different results of Xu et al. (V). It closed the 7.1 lower bound with Linutronix and SerNet (6.6%, V on LWN; both firms German-based, V on their imprints). And it named Annex I KPI 8 (partner-country deployments) as the closest the Strategy comes to an international indicator (V). ZH: same substance plus the report's own term "OpenRank 贡献度 (Contribution Impact)" (V), exact sums 45,890.93 / 1,022.26 (V) and the DOI 10.1145/3746252.3761237 (V). But ZH opens with a **wrong headline correction**: it says the summary confuses Kylin 278 (7.2) with Kylinsoft 624 (7.3). The summary attributes 624 to 7.3 only (X, misreading). The EN identifier "KAIYUANSHE report data repository, lines 414–437" means nothing as an identifier: the table sits around line 354–437 of `data.md`, so it can be read as a range, not a citation.

**GLM / Z.ai** (EN; ZH truncated). EN searched and opened pages, but most rows are "could not verify". Its one assertive correction is wrong: "WIPO GII 7.3.2 does not cover China is likely wrong … more plausibly a per-capita-normalization effect" (X: the WIPO blog says explicitly that 7.3.2 "coverage does not include China and Hong Kong, China"). Row 6 misreads the LWN figures: it sums SUSE + BayLibre + Bootlin for 7.2 (4.6%), leaves out NXP (1.6%), and matches the result to the "≥ 4.5%" figure, which belongs to 7.1 (X). The useful part: 7.2 total 16,418 non-merge commits (V), and KAIYUANSHE figures confirmed through an IT之家/Tencent News press mirror (V: the mirror carries 79.14%, 38.21%, 7.81%, 6.84%, 5.06%, 6.27%, 1.59%). ZH is the only answer in which a model **downloaded the CSV and recomputed with curl/awk**, and it produced two confident "corrections" that are both wrong: "3.8% should be 3.69% (21,241 / 575,719)" (X: the denominator counts EU twice, as the EU aggregate row and as the member-state rows; see lead 1), and "6.19 EU 6.6% cannot be reproduced; strict EU = 5.5%" (X: it missed Bootlin, 160 changesets, 1.1%, in the same top-20 table). Its other recomputed figures are all correct (V).

**Mistral Le Chat** (EN, ZH). Searched and opened the report, the paper, LWN, the annex and WIPO. EN is the best on the sources' own text. The report's label is **表 2.5 / Table 2.5**, not "Table 2-5" (V). Xu et al.'s core "also includes Canada and Spain" (V). "Self-declared location" is not stated in the report (V; our chapter derives it from the OpenDigger code, §5.1). It confirmed the 28 Oct 2026 "add Q2 2026 data" release (V) and gave a direct documents-register URL for the annexes (V, archived). Errors: "the dendrogram places the US and China in a branch alongside periphery/semi-periphery economies" (X for the US: the paper says the US "separates early in the clustering process" and forms its own block). And the GB worry ("if the EU sums accidentally included GB they are overstated") does not apply, since our TSV excludes GB (no error in the chapter). ZH: report published 22 Jun 2026 (R, press). It could not find 表 2.5 because its fetch was truncated, which it said honestly (U). It found Canada, Spain and the UK in the core (V).

**Gemini** (EN, ZH). EN marks all six rows "no (recalled)" and verifies nothing; the one substantive row (WIPO 7.3.2 lists n/a for China) is consistent with the WIPO blog (V). ZH is quite different: it marked the LWN rows "是" and gave exact counts that match the archived tables. It has 6.19 SUSE 462, NXP 325, Bootlin 160 = 6.6% (V), Huawei 174 (0.9%) in 7.3, and the point that the Chinese 7.3 total is 798 / 18,765 = 4.25%, so "4.2%" is a sum of rounded percentages (V). Gemini-ZH is the model that refutes Z.ai-ZH's 5.5%.

**Grok** (EN, ZH). Everything "yes", mostly "consistent". It falsely confirmed that "the US and China in self-contained positions" matches the paper, in both languages (X: the paper's US/China statement is from a different analysis; see lead 5). ZH writes the EU-to-US OpenRank sum as "DE+GB+FR+NL等" (X: 45,890.93 = DE + FR + NL + PL; GB is not EU and not in our sum). Correct: the 2025 Innovation Graph figures "match completely", and the `…/ja/data` mirror URL of the report exists (V, HTTP 200). No new lead.

**Qwen, DeepSeek**: no answer (section 0).

## B. Agreements across models
- No model found an identifier in the summary that is actually wrong. All the identifiers resolve: the CSV, the four LWN articles, the paper PDF, COM(2026) 503 and its Annex I, and GII 7.3.2.
- Seven answers that opened the sources (ChatGPT ×2, Z.ai-ZH, Mistral ×2, Gemini-ZH, Grok-ZH) confirm the Innovation Graph figures and/or the LWN counts. Two models with code or table access reproduced them independently: Z.ai-ZH with awk, Gemini-ZH from the table.
- Six answers stress that the three measures are different units (OpenRank-weighted contribution, pushes + PRs by IP, employer-attributed changesets) and must not be read as one figure. The chapter already says so (§1 INFERENCE, §4); the summary did not.
- Five answers say the EU-27 sums are lower bounds limited to top-10 countries (already chapter §4).
- Four answers (ChatGPT ×2, Mistral ×2) say the Xu et al. wording "US and China in self-contained structural positions" is not what the paper says (V, lead 5); Grok ×2 says it is (X).
- Mission (two sentences): all answers say "cooperate on shared maintenance / infrastructure / measurement rather than compete for leadership". Names proposed: KAIYUANSHE/X-lab, OpenAtom, Linux Foundation (Europe), Eclipse, OW2, DG CNECT/DIGIT, GitHub Innovation Graph team, WIPO, NGI, Sovereign Tech Agency, the Digital Commons EDIC (ChatGPT-ZH). Nothing new for the chapter.

## C. Disagreements and framing (perspectives)
1. **Is 3.8% right?** Z.ai-ZH says 3.69%; nobody else challenges it. Our recomputation: EU→CN 2025 = 21,241. Foreign inflow into CN without EU member-state rows = 554,478 (3.83%); with them = 575,719. The member-state rows into CN sum to exactly 21,241, i.e. the EU aggregate equals the sum of its members, so including both counts the EU twice. **3.8% stands (V).**
2. **Is the 6.19 EU 6.6% right?** Z.ai-ZH: no (5.5%). Gemini-ZH: yes (SUSE + NXP + Bootlin). The LWN table has Bootlin 160 (1.1%) at rank 20: 947 / 14,344 = 6.60%. **6.6% stands (V).**
3. **Does GII 7.3.2 cover China?** Z.ai-EN says "probably yes, China just ranks low". Gemini, Mistral-ZH and ChatGPT say China is n/a. The WIPO blog (archived, A) says the coverage of 7.3.2 "does not include China and Hong Kong, China". **Z.ai-EN X.** ChatGPT-ZH's nuance (do not generalise to "all GII editions") is fair; the chapter only cites the 2026 blog.
4. **"Self-contained structural positions" (Xu et al.).** ChatGPT and Mistral say it is an overstatement; Grok says it is fair. In the paper, the US is its own block in the four-block model, and "Both the United States and China consistently exhibit highest similarity to themselves (>0.99 cosine similarity), indicating these nations maintain such dominant structural positions…" in the node2vec colonial-projection test. China is not described as a separate block. **Rewording proposed (V).**
5. **Release date 28 Oct 2026.** Z.ai-EN and ChatGPT-EN were not sure; Mistral and Grok confirm. GitHub release v1.0.12 is dated 2026-10-28T05:23:35Z and the CSV's last commit is "add Q2 2026 data", 2026-10-28 (V). The datasheet header is stale (v1.0.10, 2026-05-08), which explains the doubt.
6. **EN vs ZH of the same model.**
   - ChatGPT: EN is clean; ZH adds terminology and exact sums but leads with an invented "Kylin/Kylinsoft conflation".
   - Z.ai: EN is search-only and makes the WIPO error; ZH executes code and makes two arithmetic-method errors. In ZH the code use produced a wrong precision.
   - Mistral: EN found 表 2.5 and Canada/Spain; ZH missed 表 2.5 (truncated fetch) but added the 22 Jun publication date.
   - Gemini: EN opened nothing; ZH opened LWN and gave the best kernel numbers of the round. This is the largest EN/ZH gap in the round.
   - Grok: same content in both; ZH adds the GB error.
7. **Framing, Chinese vs Western models.** Only Z.ai answered among the Chinese models, so no general statement is possible. Z.ai-EN frames cooperation around "neutral shared infrastructure (Linux kernel, open AI model registries, interoperability standards)" with GitHub, WIPO and OSI as "neutral facilitators", and pairs OpenAtom/KAIYUANSHE with DG CNECT. The Western models use similar words. Mistral-EN talks of "low-political-risk channels" and "verifiable reciprocity", and Grok of "asymmetric dependency and structural isolation", a slightly more security-tinged vocabulary. ChatGPT avoids any competitive framing ("rather than pursue competition over contribution volumes or technological leadership"). No model, Chinese or Western, raised export controls, sanctions or security screening of contributors: on a data-checking prompt the framing difference is negligible. The ZH answers of Western models name more Chinese actors (X-lab/OpenDigger, 开放原子) than their EN answers.

## D. Leads table
Checks made on 7 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | EU share of foreign collaboration into CN-owned repos is 3.69%, not 3.8% | Z.ai-ZH | **X.** CSV (archived `raw.githubusercontent.com-d1f7b53165.agent.csv`, identical to today's fetch): EU→CN 2025 = 21,241; foreign inflow without member-state rows 554,478 → 3.83%. Z.ai's 575,719 = 554,478 + 21,241 (the member-state rows, which sum to the EU aggregate), so the EU is counted twice. |
| 2 | All other Innovation Graph figures (21,241; 8,146,063; 1:383; 0.26% = 11,760 / 4,576,403; 2021 peak 47,164; 2020 CN→EU 39,181; Q2 2026 9,140 / 6,249; Q2 2025 5,566 / 2,903) | Z.ai-ZH (recomputed), ChatGPT-EN/ZH, Grok-ZH | **V** (our awk on the CSV: identical values; ratio 383.5). |
| 3 | Release of 28 Oct 2026; datasheet header still says v1.0.10 / 2026-05-08 | Mistral-EN (confirmed), ChatGPT-EN (doubt), Z.ai-EN/ZH (not confirmed), Grok-EN ("matches") | **V.** GitHub release page v1.0.12, `datetime="2026-10-28T05:23:35Z"` (archived `github.com-8424db31f7.html`); CSV commit "add Q2 2026 data" 2026-10-28. Datasheet: "Last updated: 2026-05-08 … Version: 1.0.10" (V; stale header). Z.ai "could not confirm" = false negative. |
| 4 | Innovation Graph caveats: metrics reported only for economies with ≥ 100 unique developers per period; public repos only; bots and inauthentic accounts excluded | ChatGPT-EN | **V.** Datasheet: "Metrics for economies are only reported when there are 100 or more unique developers performing the relevant activity within the time period"; "we only report on numbers and activity related to those that are public". Not in chapter §4 (which has VPN and lower bound only). |
| 5 | Xu et al.: "US and China in self-contained structural positions" compresses two results; core also includes Canada and Spain; UK not EU27 | ChatGPT-EN/ZH, Mistral-EN/ZH; Grok-EN/ZH say the wording is fine | **V** (archived `hehao98.github.io-88efc879c5.agent.pdf`): "The core countries … include major Western European nations (Netherlands, Germany, France, United Kingdom), along with economically advanced countries like Canada and Spain"; "the unique structural position of the United States, which separates early in the clustering process"; four blocks "core, semi-periphery, periphery blocks and the U.S. as its own block"; "Both the United States and China consistently exhibit highest similarity to themselves (>0.99 cosine similarity), indicating these nations maintain such dominant structural positions…" (colonial-projection test). **X:** Grok's confirmation; Mistral-EN "US … in a branch alongside periphery". |
| 6 | Report table label is 表 2.5 (Table 2.5), not "Table 2-5" | Mistral-EN; ChatGPT-EN/ZH and Grok-ZH also write 2.5 | **V.** `data.md` (archived `raw.githubusercontent.com-c41cdff447.agent.md`, identical today) line 354: "表 2.5 2025 中美两国自主开源项目全球贡献分布 Top 10（左：中国，右：美国）". Mistral-ZH "表2-5 not found" = U (truncated fetch). |
| 7 | Report published 22 Jun 2026 | Mistral-ZH; Z.ai-EN (press mirror of 25 Jun) | **R.** IT之家 via Tencent News (archived `news.qq.com-f54a66d544.html`): "IT之家 6 月 25 日消息，开源社…于 6 月 22 日发布《2025 中国开源年度报告》". Not on the report site itself (repository data.md was last edited 9 Jul 2026, "docs: update data report tables"; current content identical to our archive). |
| 8 | The metric's own name is "OpenRank 贡献度 (Contribution Impact)", distinct from "OpenRank 影响力 (Influence)" | ChatGPT-ZH | **V.** data.md line 69: "包含 OpenRank 贡献度 (Contribution Impact) 与 OpenRank 影响力（Influence）两大维度". |
| 9 | 7.1 EU share: adding Linutronix (1.1%) and SerNet (1.0%) gives ~6.6% | ChatGPT-EN; Gemini-ZH (names them as disputed) | **V** for the numbers: LWN 7.1 table (archived `lwn.net-5bea08e9e6.agent.html`): SUSE 459, NXP 254, Linutronix 171, SerNet 155 of 15,849 → 6.55% (4.49% without the two). **V** that both are German companies: Linutronix imprint "Linutronix GmbH Bahnhofstrasse 3 88690 Uhldingen-Muehlhofen, Deutschland" (archived `www.linutronix.de-f1c1c530cf.html`); SerNet GmbH, sites "Göttingen Berlin San Francisco" (archived `www.sernet.de-c8f4f2cf15.html`). Ownership (headquarters of the parent) **U**: not on either page. |
| 10 | Chinese shares are sums of rounded percentages: 7.3 is 798 / 18,765 = 4.25%, not 4.2% | Gemini-ZH | **V.** LWN 7.3 (archived `lwn.net-7d1e0e80e5.agent.html`): Kylinsoft 624, Huawei Technologies 174; 18,765 non-merge. Same for 7.1: (210 + 181) / 15,849 = 2.47% (chapter 2.4%). The other values reproduce from counts: 6.19 CN 1.81 / EU 6.60; 7.2 CN 1.69 / EU 6.21 (SUSE 358, NXP 264, BayLibre 203, Bootlin 194 of 16,418); 7.3 EU 3.20. |
| 11 | 6.19 EU 6.6% cannot be reproduced; strict EU = 5.5% | Z.ai-ZH | **X.** Bootlin 160 (1.1%) is rank 20 in the 6.19 table; 947 / 14,344 = 6.60%. |
| 12 | 7.2 EU = SUSE + BayLibre + Bootlin ≈ 4.6%, "consistent with ≥ 4.5%" | Z.ai-EN | **X.** NXP 264 (1.6%) is in the 7.2 table; summary's 7.2 figure is 6.2%; "≥ 4.5%" is the 7.1 value. 7.2 total 16,418 **V**. |
| 13 | Summary conflates Kylin 278 (7.2) with Kylinsoft 624 (7.3) | ChatGPT-ZH (its headline correction) | **X.** The summary says "7.2 CN 1.7%" and "7.3 … Kylinsoft 624 of 18,765"; no conflation. Underlying LWN facts are V. |
| 14 | WIPO GII 7.3.2 probably does cover China (China just ranks outside the top 20) | Z.ai-EN | **X.** WIPO GII blog 30 Apr 2026 (archived `www.wipo.int-853020e38e.agent.html`): "GII indicator 7.3.2 (GitHub commits per million population, 15–69), whose coverage does not include China and Hong Kong, China". Gemini-EN/ZH, Mistral-ZH ("n/a"), ChatGPT agree with the chapter. The WIPO indicator page itself is JavaScript-only (3 KB, no data): U for the "n/a" cell. |
| 15 | Annex I KPI 8 (partner-country deployments/reuse) is an international indicator; the "no flow KPI" claim should be stated narrowly | ChatGPT-EN/ZH | **V.** Annex I (archived `ec.europa.eu-4d9573eea2.agent.pdf`; and the documents-register copy given by Mistral, archived `ec.europa.eu-c356cb46c1.html`, a PDF): 14 bullets, incl. "Number of partner-country deployments or reuse cases of EU-supported open source solutions under the EU Tech Business Offer". It measures outbound reuse, not contribution flows; the chapter's claim stands, but its §4 text ("our reading") could name this KPI. |
| 16 | KAIYUANSHE figures via press: Canada 5.06% (US-led), US 6.27% and Canada 1.59% (China-led) | Z.ai-EN | **V** (press mirror and data.md); already in `contribution-flows-2025.tsv`. |
| 17 | China-led top 10 includes GB (non-EU); EU sums may be overstated | Mistral-EN; Grok-ZH puts GB into the EU sum | **No issue / X.** TSV marks GB `eu27=no`; 1,022.26 = DE + CZ + BG + SE; 45,890.93 = DE + FR + NL + PL (V). Grok-ZH "DE+GB+FR+NL" X. |
| 18 | "Self-declared location" is not stated in the report | Mistral-EN | **V** (no such statement in data.md). The chapter's claim rests on the OpenDigger code (§5.1, A). Only the summary should say "(per OpenDigger code)". |
| 19 | CELEX 52026DC0503 on EUR-Lex for COM(2026) 503 | ChatGPT-EN, Gemini-EN | **U.** Not fetched (EUR-Lex anti-bot); the format is the standard one for a 2026 COM. |
| 20 | China missing from GII 2025 data-availability table; do not generalise to all editions | ChatGPT-ZH | **U** (WIPO page is JS-rendered; not fetched). |
| 21 | IP location ≠ residence/nationality; employer ≠ nationality; three units not comparable | ChatGPT, Mistral, Gemini-ZH, Grok | Already in chapter §1, §4, §5.1. No action. |
| 22 | Report URLs `kaiyuanshe.github.io/2025-China-Open-Source-Report/data` (and `/en/data.html`, `/ja/data`) | Mistral, Gemini, Grok-ZH | **V** (HTTP 200 each). |

## Round 3 assessment

**Usefulness.** Moderate, lower than round 2: the chapter is mostly built from open data that we had already recomputed, so the panel mainly re-confirmed it. Net gains for the chapter (all small, all V):
- the precise Xu et al. wording, with Canada and Spain in the core (lead 5);
- the table label 表 2.5 (lead 6);
- the publication date, at R (lead 7);
- the datasheet threshold and public-only caveats (lead 4);
- the 7.1 bound closed with Linutronix and SerNet (lead 9);
- rounding of the kernel shares (lead 10);
- naming the closest KPI in Annex I (lead 15).

No lead touched the headline figures, and no model brought a new data source: no CNCF DevStats, no Gitee/AtomGit or OpenHarmony contributor data, no NSB country-pair table, nothing on I2 or I4. The "what is missing" half of the task produced nothing.

**Noise.** Low in volume (tables capped at 6 rows), but every X was a **confident correction of a correct figure**: 3.69%, 5.5%, "WIPO covers China", "7.2 = 4.6%", "Kylin/Kylinsoft conflation". The worst came from the only model that actually executed code on the data (Z.ai-ZH): computing does not prevent a method error such as double-counting an aggregate. Unchecked, two of these would have made the chapter worse.

**False "not found".** Fewer than in round 2, and mostly honest ("fetch truncated", "WebFetch returned no text", "annex not opened"): Z.ai-EN ×3, Mistral-ZH ×2, Gemini-EN ×5. The false negatives that matter are Z.ai's "release date of 28 Oct 2026 not confirmed" (the release page exists) and Mistral-ZH's "表 2-5 not found in the published version" (it is there, as 表 2.5). In both cases a model would have closed a question wrongly if believed.

**Did "I opened the page: yes" correlate with correct?** Weakly positive this time, but all errors are on "yes". The counts are my classification of each row's main claim (rough, ±2):

| Marked | Rows | Correct (V/R) | U | X |
|---|---|---|---|---|
| "yes" (incl. partial) | 43 | 29 (67%) | 6 (14%) | 8 (19%) |
| "no / recalled" | 12 | 3 (25%) | 9 (75%) | 0 |

"No" rows are mostly non-checks; "yes" rows are mostly right, but **all eight wrong rows were marked "yes"** and seven of them "high" confidence. Among rows with a definite verdict, "yes" was right in 29 of 37. So "yes" is a necessary signal for usefulness, but it is not evidence. The round-2 rule stands: judge by the identifier and our own fetch. Gemini again labelled itself honestly; Gemini-ZH's "是" rows were genuinely opened (exact counts).

**Per model.** ChatGPT keep (6/6 EN, 5/6 ZH). Mistral keep (source-text precision, no wrong row). Gemini: EN useless and ZH good, so run ZH only for data chapters. Z.ai: the only Chinese model that answered, but it produced 4 of the 8 Xs; keep for the ZH perspective and treat its "corrections" as suspect. Grok: no new lead and two false confirmations (third round in a row with no unique value); drop it for data-checking chapters. Qwen: no answer in either language (runner capture/submission failure); DeepSeek not run. Both need a runner fix before round 4, otherwise the panel has effectively one Chinese model.

**What to change in the prompt** (details in `improvements.md`):
1. For data chapters, give the recomputation recipe (exclude EU member-state rows when the EU aggregate is used) and ask models that recompute to show the denominator.
2. Ask for "what is missing" as a separate required table: at least 2 data sources we do not cite, with URL. In this round the "wrong/disputed" half crowded out discovery completely.
3. Require that every "correction" quote the source line that contradicts the summary; corrections without a quote go to a separate "suspected" list.
4. Send precise sentences with level labels instead of the compressed summary: the "self-contained" and "Table 2-5" issues came from the summary/chapter wording, but the Kylin "conflation" was a misreading of compressed text.
5. Runner: wait for completion (Z.ai-ZH truncated, Qwen-ZH captured mid-retrieval), verify the prompt was submitted (Qwen-EN), and include DeepSeek.

## Method notes
- Fetches by curl from the data centre: raw.githubusercontent.com, api.github.com, github.com, kaiyuanshe.github.io, news.qq.com, ec.europa.eu (documents register), linutronix.de, sernet.de, wipo.int (JS shell only). No Chinese site blocked us, so `via-casa` was not needed and not used. No CAPTCHA was met.
- Archive files read without re-fetch: CSV, datasheet, data.md, LWN ×4, Xu et al. PDF, Annex I PDF, WIPO blog. Today's fetches of the CSV and data.md are byte-identical to the archived copies.
- Archived today with `tools/archive_sources.sh`: `news.qq.com-f54a66d544.html` (press, 22 Jun publication), `github.com-8424db31f7.html` (release v1.0.12), `ec.europa.eu-c356cb46c1.html` (COM(2026) 503 annexes, a PDF saved with .html extension because the URL has no suffix), `www.linutronix.de-f1c1c530cf.html`, `www.sernet.de-c8f4f2cf15.html`.
- Row counts: 55 table rows over 10 answers (Z.ai-ZH 2 rows; Qwen 0). Totals: correct 32, unverified 15, wrong 8.
