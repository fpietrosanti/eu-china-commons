# Synthesis: LLM panel round 5 on KAIYUANSHE-CORPUS (9 Dec 2026)

Level D throughout: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V below were checked by us, on 9 Dec 2026, against a page we fetched or an archived copy.
Prompt: `protocols/llm-panel/kaiyuanshe-corpus-{en,zh}.txt` (prompt v3). It sends a summary of `docs/KAIYUANSHE-CORPUS.md` and asks for a ranked table of at most 6 rows with these columns: what is wrong, the identifier, "I opened the page: yes/no" and confidence. Wrong identifiers are to be listed first. There is no mission question this round.
Chapter: `docs/KAIYUANSHE-CORPUS.md`. Answers: `reviews/llm-panel/2026-12-09-kaiyuanshe-corpus/` (8 files, 6 with an answer).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim.
- **X**: the model's claim is wrong or invented (reason given).

Archive file names are in `sources/archive/` (see `index.tsv`).

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes | yes | complete ("Worked for 28s / 26s") |
| DeepSeek | yes | yes | complete; web search on ("Found 14 web pages" in both) |
| Grok | yes | yes | complete this time (98 / 75 sources); it hit its quota in round 4 |
| Qwen | **quota** | **quota** | Both captures read only "You've reached your message limit. Quota resets: Dec 9, 2:40 AM. Upgrade to send more messages." |
| GLM (Z.ai) | **none** | **none** | `panel.log`: "zai en box nobox" / "zai zh box nobox". The runner found no input box, so no prompt was sent and no file was saved. The cause is not visible: a logged-out session, a UI change or a challenge page. |
| Mistral Le Chat | **none** | **none** | Same "box nobox" in both languages. |
| Gemini | **none** | **none** | Same "box nobox" in both languages. |
| Kimi | – | – | Not attempted (free credits used up, per LLM-PANEL-REVIEW). |

That leaves 6 usable answers and 37 table rows. Only one Chinese vendor answered (DeepSeek, 2 answers), so the Chinese-vs-Western comparison is thin this round. Four of the seven runner models failed. This is the round's main operational problem (see improvements).

## A. Per model

**ChatGPT** (EN, ZH). The most useful answers again, with no wrong row.

EN:
- Its top row finds an error in **our summary**: the 79.1% domestic share of contributions to China-led projects (and the "EU about 3%") comes from the **2025** report (data chapter §2.2.5, Table 2-5: CN 79.14%, US 6.27%, CA 1.59%), not the 2024 one. V. The chapter itself (§7.1) gives the figure without a year, right after a bullet on the 2024 report.
- The 2024 report's country totals (EU 17,281,528) sit in a section whose method paragraph describes a sample of "12 million active developers … approximately 2.55 million" geolocated. V. The country totals exceed the sample, and the report does not explain them.
- The 2025 report gives OpenHarmony **60,089.18**, not 82,122. V for the report figure. Our 82,122 is the OpenDigger yearly file (82,121.69), so the two datasets differ by about 27%.
- GOSD 2026 is labelled "Global Open Source Development Report 2026", with period Jul 2025–Jun 2026. It contains simulated figures. V (see lead 10).
- Its row 5 doubts that the series starts in 2015. That doubt is unfounded: the archived 2015 report exists (lead 9).

ZH:
- It opened the data files. It quotes `drillDownCountries` (CN, US only) and `summary.activeDevelopers=27621527` from meta.json. V, and this is the **republished** 2 Dec file: our 1 Dec archive has 27,621,085. This led us to find that the OpenShare files had changed (leads 5–6).
- It gives OpenHarmony 5,974.36 in the Nov 2026 China project file. V.
- It places 2024-1400T-SJ as item 89 of MIIT's 2024 batch-5 plan. V. It cites page 22, but our copy prints 23 (U).
- It confirms the 2024 report figures 17,281,528 and 9,404,966 (V) and that KAIYUANSHE was founded in 2014 (V).
- It catches the **CNY 0.44 arithmetic gap** in the 2022 statement (V; lead 4).

**DeepSeek** (EN, ZH).

EN:
- It quotes the charter on kaisource.org verbatim: "The English name of KaiSource is "KAIYUANSHE“ , the official website address is: https://kaiyuanshe.cn" (V). This is a useful nuance to "presents itself as KaiSource".
- It adds the OpenAtom Open Hardware Licence of 20 Dec 2024. V, but the chapter already has it.
- Four of six rows are false "not found" on items we hold at A, three of them marked "opened: yes": the project number 2024-1400T-SJ, the CC BY-SA licence, the GPL case and the GOSD values.

ZH is clearly better:
- correct SJ/T 12097-2026 dates and the GPL ruling date (V);
- the same CNY 0.44 arithmetic catch as ChatGPT-ZH (V);
- an outside source, OpenAtom's 《中国开源发展深度报告（2024）》, with China 227.29万 vs EU 186.35万 active developers (GitHub+Gitee). The report exists and the press gives China "220余万" (V via Xinhua). The exact figures and the EU figure are U.

No row of either answer is wrong.

**Grok** (EN, ZH). It answered this round, but it is the least reliable.
- EN says the KaiSource international identity and www.kaisource.org are "not supported" and the site "not confirmed". X: kaisource.org/charter returns 200 with the page title "KaiSource Charter" and the header "KaiSource KaiYuanShe · 开源社". Its other rows are correct but add nothing beyond confirmation; for example, Huawei's 20,159 OpenRank in the Nov file is V.
- ZH "corrects" OpenHarmony 82,122 to "约 60,089". X as a correction: 82,121.69 is the value in `open_leaderboard/global/project/year/2025/data.json`, and 60,089.18 is the 2025 report's table, a different dataset. Its doubt that Huawei's 65.1% needed recomputation turned out to be right only by chance: the file was republished on 5 Dec and the share is now 65.0%.

**Qwen, Z.ai, Mistral, Gemini**: no answer (section 0).

## B. Agreements across models
- **Chronicle identifiers are right.** All 6 answers confirm (2021)最高法知民终51号, 12 Oct 2023; SJ/T 12097-2026 (published 11 Mar, in force 1 Jun 2026, per ChatGPT-ZH, DeepSeek ×2 and Grok-EN); GB 45438-2025 = AI-content labelling; and the OpenAtom Model License v1.0 of 25 Sep 2024. Already A in GPL-CASE-LAW, CRA-SBOM-CN and the chapter. No model disputed them.
- **OpenRank values for OpenHarmony are not interchangeable.** Five answers say this: ChatGPT ×2, DeepSeek-ZH, Grok ×2. They give 82,122 (OpenDigger yearly file), 60,089.18 (2025 report), 75,809.42 (GOSD, Jul 2025–Jun 2026) and 5,974.36 (Nov 2026 monthly). All four are V on their own sources. The chapter gives 82,122 and 75,809.42 in different sections, without the 2025 report figure.
- **KaiSource / KAIYUANSHE naming.** Four answers question "since 2026 presents itself as KaiSource" (ChatGPT ×2, DeepSeek-EN, Grok-EN). The 2025 charter still names "KAIYUANSHE" and kaiyuanshe.cn (V), while the website brands itself KaiSource (V). Grok-EN's claim that the site is not active is X.
- **2022 finances:** both ZH answers that tried the arithmetic (ChatGPT-ZH, DeepSeek-ZH) found 710,032.00 − 655,662.49 = 54,369.51, not 54,369.95. V. No EN answer did the sum.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **Is 82,122 wrong?** Grok-ZH says yes (X). ChatGPT-EN, ChatGPT-ZH, DeepSeek-ZH and Grok-EN say the figures come from different datasets and periods (right). The live OpenDigger file reads `"name":"OpenHarmony" … "openrank":82121.69`, and the 2025 report's Table 2-13 reads `| 1 | Open Harmony | 60,089.18 | 6,487 | OpenAtom Foundation | China |`.
2. **Did the brand change in 2026?** DeepSeek-EN calls it a brand, not a charter change (V on the charter). Grok-EN denies the international site (X). ChatGPT asks for a dated announcement (U: none found by us either; the chapter cites the repo creation date of 7 Oct 2026).
3. **Is the series "since 2015" established?** ChatGPT-EN doubts it. The archived 2015 deck is titled "2015 中国开源生态系统报告 … 开源社 2015年03月" (V). So the chapter is right, but the 2015 edition had a different title.
4. **EN vs ZH of the same model.**
   - ChatGPT: EN works at report level (year attribution, sample, simulations). ZH works at file level (it opened the JSON and did the arithmetic). Both are clean, and they complement each other.
   - DeepSeek: as in round 4, ZH is the better run (4 V, 0 false absences). EN has 2 V and 4 false "not found", three of them marked "opened: yes".
   - Grok: EN 5 V / 1 X, ZH 3 V / 1 X.
   - Both catches of the CNY 0.44 gap came from ZH runs. The prompts' task text is identical, so this may be chance. With n = 2, no conclusion.
5. **Framing, Chinese vs Western models.** This chapter is about data and is not politically sensitive, and there was no mission question. No model refused, hedged on content rules or added a security frame.
   - DeepSeek (the only Chinese vendor this round) brought in a **Chinese official baseline**: the OpenAtom Foundation's deep report, a MIIT-linked foundation's dataset including Gitee. It presented it as a "different 口径" rather than a correction. It also stressed the formal, charter-level identity (KAIYUANSHE, kaiyuanshe.cn) over the international brand.
   - ChatGPT framed every point around **comparability for an EU–China study**: denominators, country lists, attribution of Gitee/AtomGit to China as "a modelling assumption, not a neutral geographic fact", and financial transparency.
   - Grok framed the brand question as a doubt about the organisation's public presence. This framing was wrong.

## D. Leads table
Checks made on 9 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | 79.1% (79.14%) domestic share of contributions to China-led projects, with US 6.27%, CA 1.59%, is in the **2025** report, not 2024 | ChatGPT-EN | **V.** 2025 report, EN data chapter (archived `raw.githubusercontent.com-287269f65e.html`): "local contributions account for as much as 79.14%, while overseas contributions are generally weak, with only a few countries such as the US (6.27%) and Canada (1.59%)"; table rows "\| 1 \| CN \| 25,103.68 \| 79.14% \|", "\| 2 \| US \| 1,986.42 \| 6.27% \|". Not found in the 2024 report files (grep). Our claims table already has it under 2025 (`18.1-data-claims.tsv` line 342). The error is in our panel summary; the chapter §7.1 is ambiguous (no year). |
| 2 | 2024 report's country totals rest on a sample of 12 m active developers, ~2.55 m geolocated; EU 17,281,528 and China 9,404,966 | ChatGPT-EN (sample), ChatGPT-ZH (exact figures) | **V.** 2024 EN data chapter (archived `raw.githubusercontent.com-ea52ca3ce3.html`): "This study covers a sample of 12 million active developers on GitHub, among whom approximately 2.55 million have accurately provided their geographic location information"; "\| 2 \| European Union \| 17,281,528 \| 14,086,752 \| 3,194,776 \| 22.68 \|", "\| 4 \| China \| 9,404,966 \|". The totals exceed the stated sample and the report does not explain them. |
| 3 | OpenHarmony: 2025 report gives 60,089.18, not 82,122 | ChatGPT-EN (difference), Grok-ZH (as "error") | **V** for the report figure: 2025 EN data (archived as lead 1): "\| 1 \| Open Harmony \| 60,089.18 \| 6,487 \| OpenAtom Foundation \| China \|". **X** for Grok-ZH's "82,122 is wrong": live and archived `global/project/year/2025/data.json` (archived `selfoss.open-digger.cn-395d928e83.html`) has `"name":"OpenHarmony" … "openrank":82121.69`. Two datasets, two figures. |
| 4 | 2022 statement: 710,032.00 − 655,662.49 = 54,369.51, not the stated 54,369.95 (CNY 0.44 gap) | ChatGPT-ZH, DeepSeek-ZH | **V.** PDF (archived `raw.githubusercontent.com-659e0e796b.agent.pdf`, re-fetched today, identical figures): "Total Income ¥710,032.00" … "Total Expense ¥655,662.49" … "Net Income ¥54,369.95". Our arithmetic: 710,032.**44** − 655,662.49 = 54,369.95, so the net uses an unrounded income of 710,032.44. That matches the chapter's own finding that the listed items sum to 710,032.44 with the pending CNY 144k counted again. The chapter reproduces the PDF correctly but does not note the 0.44 gap. |
| 5 | meta.json: `activeDevelopers=27621527`; drillDownCountries CN and US only; natural year 2025 | ChatGPT-ZH; Grok-EN (live, natural year) | **V**, and it revealed a **republication**. Live meta.json today: `"updatedAt": "2026-12-02T14:27:24.822Z"`, `totalRecords 10247596504`, `totalRepos 393075207`, `activeDevelopers 27621527`. Our 1 Dec archive (`selfoss.open-digger.cn-7586b7927b.agent.json`) has `updatedAt 2026-10-08`, 9,651,850,587 records, 380,657,469 repos, 27,621,085 active. The chapter's §1 figures (9.65 bn events, 380.7 m repos, "updated 8 Oct 2026") are now superseded. Recomputed from the republished developers/contribution/influence files with the chapter's method: active developers EU27 20.5% / CN 8.6% / US 17.0% (unchanged); contribution 28.8% / 6.6% / 22.9% (was 28.9 / 6.5 / 22.9); influence 6.6% / 20.2% / 68.6% (was 6.6 / 20.1 / 68.7). Snapshots archived (`selfoss.open-digger.cn-47fbd06a7c.html`, `-de63c874c4.html`, `-4ec83484f7.html`). |
| 6 | Nov 2026 China files: Huawei OpenRank ~20,159; OpenHarmony 5,974.36; 65.1% "needs recomputation" | Grok-EN, Grok-ZH, ChatGPT-ZH | **V** (20,159.13; 5,974.36), and also a republication. The live files are `Last-Modified: Sat, 05 Dec 2026 14:47` and now list **289** projects (the chapter says 287), adding "Open Code Review" (28.27) and "Coze Loop" (19.66), with no removals and no other project changed. The initiator total is now 31,027.86 (archived 1 Dec: 30,979.93; Alibaba 1,853.64→1,881.90, ByteDance 1,237.61→1,257.28). Huawei = 20,159.13 / 31,027.86 = **65.0%** (was 65.1%). Snapshots archived (`selfoss.open-digger.cn-c9957e6a2b.html`, `-d830e215f6.html`). |
| 7 | KaiSource charter (2025 revision) Art. 2: English name "KAIYUANSHE", official site kaiyuanshe.cn | DeepSeek-EN; ChatGPT ×2 (no dated rebrand) | **V.** kaisource.org/charter (archived `www.kaisource.org-b8e1e5b110.html`): "KaiSource Charter 2025 Revision … Article 2 The English name of KaiSource is "KAIYUANSHE“ , the official website address is: https://kaiyuanshe.cn"; source `src/pages/charter/index.tsx` (archived `raw.githubusercontent.com-f34c2f38af.html`): "开源社的英文名称为 … KAIYUANSHE … 官方网站地址为： https://kaiyuanshe.cn". |
| 8 | kaisource.org "not confirmed", no active public presence | Grok-EN | **X.** https://www.kaisource.org/ returned 200 (267 kB) today; the charter page header reads "KaiSource KaiYuanShe · 开源社 About Us Governance …". |
| 9 | Series since 2015 "not established"; KAIYUANSHE founded 2014 | ChatGPT-EN (doubt), ChatGPT-ZH (2014) | **V** for 2014: 2025 report `index.md` (archived `raw.githubusercontent.com-1a0dc72b9a.html`): "开源社（英文名称为“KAIYUANSHE”）成立于 2014 年". **Doubt unfounded:** the 2015 deck (archived `kaiyuanshe.github.io-5ff8dbdc49.html`): "2015 中国开源 生态系统报告 开源社 2015年03月". The 2015 edition is titled 中国开源生态系统报告, not 中国开源年度报告. |
| 10 | GOSD 2026: period Jul 2025–Jun 2026; OpenAtom 2nd behind LF; some figures are simulations | ChatGPT-EN | **V.** Period and ranks are already in the chapter. Simulation labels: 2.4 talent map (archived `raw.githubusercontent.com-2e56168107.html`): "图 2-4-4 为模拟数据，待补充实测" and "当前关系与数值均为模拟"; 2.7 asset map (archived `raw.githubusercontent.com-55f2e04670.html`): "类别树图与增长序列均为模拟数据 … 不作为实测结论"; §1.3: "模拟和预测用于展示与探索，不作为事实性排名或政策优先级的实证依据". ChatGPT said "contribution-flow examples". More exactly, the 2.2 contribution map's Fig. 2-2-4 is a schematic ("示意节点不代表真实人物或项目"), while the simulated flows are the cross-regional talent collaboration in Fig. 2-4-4. |
| 11 | 2024-1400T-SJ = item 89 of MIIT's 2024 batch-5 plan, p. 22 | ChatGPT-ZH; DeepSeek-EN, Grok-EN ("not located") | **V** for item 89: MIIT plan (archived `www.ncsti.gov.cn-bb6d83eccc.agent.pdf`): "89. 2024-1400T-SJ 信息技术 软件物料清单数据格式规范 推荐 产品 制定 12 信息技术发展司 全国信息技术标准化技术委员会". Page: our copy prints "23" on that page (U for "22"). DeepSeek-EN and Grok-EN: false "not found" (A in CRA-SBOM-CN). |
| 12 | SJ/T 12097-2026 published 11 Mar 2026, in force 1 Jun 2026 | ChatGPT-ZH, DeepSeek-EN/ZH, Grok-EN | **V** (A in CRA-SBOM-CN §2.2, already there). |
| 13 | GPL ruling: full number (2021)最高法知民终51号, 12 Oct 2023; SPC explanatory article 13 Dec 2024 | all; DeepSeek-EN "not found" | **V** (A in GPL-CASE-LAW, "裁判要旨, ipc.court.gov.cn, 13 Dec 2024"). DeepSeek-EN: false "not found". |
| 14 | 2023–2025 reports CC BY-SA 4.0, incl. 2024 | ChatGPT-EN (check 2024); DeepSeek-EN ("not displayed") | **V.** 2024 `LICENSE` (archived `raw.githubusercontent.com-9dfc9c1d43.html`): "Released under the CC BY-SA 4.0 License." Same in 2025. DeepSeek-EN: false "not found". |
| 15 | OpenAtom Open Hardware License v1.0, 20 Dec 2024; Model Licence released at the OpenAtom ecosystem conference | DeepSeek-EN, DeepSeek-ZH | **V** (already in chapter Updates 2026-12-02, archived `www.openatom.cn-cc1d39da9b.agent.html`). |
| 16 | OpenAtom 《中国开源发展深度报告（2024）》: China 227.29万 vs EU 186.35万 active developers (GitHub+Gitee, OSS-Compass) | DeepSeek-ZH | **V/R** for the report and its China headline: Xinhua repost of 中国发展网, 25 Jul 2025 (archived `www.news.cn-1c356ff712.html`): "7月23日，开放原子开源基金会正式发布《中国开源发展深度报告（2024）》。报告指出：在活跃开源开发者方面，2024年中国活跃开源开发者220余万人"; OSS Compass is among the compilers. **U** for 227.29万 and for any EU figure (a web search found no source for 186.35万). |
| 17 | GB 45438-2025 is AI-content labelling | all | **V** (A in CRA-SBOM-CN). |
| 18 | GOSD official title "Global Open Source Development Report 2026" | ChatGPT-EN | **V.** README: "# 2026 全球开源发展报告（Global Open Source Development Report 2026）"; "2026 在线版 · 更新于 2026 年 10 月 22 日". Cosmetic. |
| 19 | 2022 report's figures seen on a "third-party summary page" | DeepSeek-ZH | **U** (page not named). |

## Round 5 assessment

**Usefulness.** Moderate to high for a data chapter, from only three vendors. Eight verified leads correct or sharpen the chapter:
- the year of the 79.1% figure (1), an error in our own summary that the chapter leaves ambiguous;
- the 2024 sample caveat (2);
- the 2025 report's own OpenHarmony value (3);
- the CNY 0.44 gap (4);
- the charter's "KAIYUANSHE" (7);
- the founding year and the 2015 title (9);
- GOSD's simulated figures (10);
- an outside Chinese baseline, the OpenAtom deep report (16).

The most consequential finding came from **checking** a model's quote. ChatGPT-ZH's `activeDevelopers=27621527` did not match our archive, which showed that OpenShare republished the overview files on 2 Dec and the Nov China leaderboard on 5 Dec (5, 6). Several A-level figures in §1, §6 and the Updates (9.65 bn records, 380.7 m repos, "updated 8 Oct", 287 projects, 65.1%, 28.9% / 6.5%) are now superseded, though only by 0.1 pp in the shares.

**Noise.** 2 X in 37 rows (5%), the lowest so far, both from Grok: a denied website (8) and a "correction" of a correct figure from a different dataset (3). Unchecked, Grok-ZH's row would have swapped a file-based figure for a report figure without noting that the datasets differ.

**False "not found".** 9 of the 10 U rows are "could not verify / not found" on items we already hold at level A:
- DeepSeek-EN on 2024-1400T-SJ, the CC BY-SA licence, the GPL case and GOSD;
- DeepSeek-ZH on GB 45438 and on the OpenHarmony values;
- ChatGPT-EN's doubt about 2015;
- Grok-ZH on the 2022 figures and the 65.1% share.

Three of DeepSeek-EN's false negatives were marked "opened: yes". As in rounds 2–4, a model's "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** Somewhat, as in round 4, but not enough to rely on (my classification, ±2):

| Marked | Rows | Correct (V) | U | X |
|---|---|---|---|---|
| "yes" (incl. partial) | 31 | 23 (74%) | 6 (19%) | 2 (6%) |
| "no / recalled / failed" | 6 | 2 (33%) | 4 (67%) | 0 |

Both X rows were "yes / high". Both "no" rows that were correct were arithmetic checks that needed no page. The rule stands: judge by the identifier and our fetch.

**Per model.**
- ChatGPT: keep (11 of 12 correct, 0 wrong). Both languages are useful and complementary.
- DeepSeek: keep, ZH especially. EN remains prone to false negatives on pages it says it opened.
- Grok: 8 of 12 correct, 2 wrong. Neither verified lead was unique to it: Huawei's 20,159 and meta.json were also raised by others. It added nothing new for the fourth round running, so the drop proposed in rounds 3–4 stands.
- Qwen (quota, 2nd round with no usable ZH) and Z.ai, Mistral, Gemini (runner "box nobox"): no data. Fix the runner before the next round.

**What to change in the prompt** (details in `improvements.md`):
1. Runner pre-flight: check login, input box and quota before the round.
2. Mark the A-level items in the summary.
3. For data files, ask the model to quote the value and the file's own timestamp (`updatedAt`, Last-Modified).
4. Ask for arithmetic on any total.
5. Label every figure in the summary with its dataset and period, and send the chapter's sentences, not our compression.

## Method notes
- **Fetches.** curl from the data centre worked for raw.githubusercontent.com, api.github.com, selfoss.open-digger.cn, kaisource.org, kaiyuanshe.github.io and news.cn. `via-casa` was not needed (no Chinese site blocked us), and no CAPTCHA was met. One WebSearch (standard) was used for the OpenAtom deep report.
- **Read from our archive without re-fetching:** the 1 Dec copies of meta.json and the Nov 2026 China files, the 2022 PDF (also re-fetched; same figures), and the MIIT batch-5 plan PDF.
- **Recomputation.** The shares in lead 5 were recomputed with a scratch copy of the share logic of `tools/kys_opendigger_analysis.py`, run outside the repository. The repository tool writes into `data/external/` and was not run. The mirror files under `/home/euchina/mirrors/openshare/` give the chapter's published shares exactly; the live files give the shifted ones.
- **Archived today** with `tools/archive_sources.sh`. The republished OpenShare files were archived under the same URLs plus `?snapshot=20261209`, because the script skips URLs already in the index; the server ignores the parameter, and the 289-project count and `updatedAt 2026-12-02` were checked in the saved copies.
  - `www.kaisource.org-b8e1e5b110.html`: charter page.
  - `raw.githubusercontent.com-f34c2f38af.html`: charter source.
  - `raw.githubusercontent.com-287269f65e.html`: 2025 EN data chapter.
  - `raw.githubusercontent.com-ea52ca3ce3.html`: 2024 EN data chapter.
  - `raw.githubusercontent.com-9dfc9c1d43.html`: 2024 LICENSE.
  - `raw.githubusercontent.com-1a0dc72b9a.html`: 2025 index.md.
  - `www.news.cn-1c356ff712.html`: OpenAtom deep report 2024.
  - `raw.githubusercontent.com-2e56168107.html` and `-55f2e04670.html`: GOSD 2.4 and 2.7.
  - `selfoss.open-digger.cn-395d928e83.html`: global project 2025.
  - `selfoss.open-digger.cn-47fbd06a7c.html`, `-de63c874c4.html`, `-4ec83484f7.html`: meta, contribution and influence snapshots.
  - `selfoss.open-digger.cn-c9957e6a2b.html` and `-d830e215f6.html`: Nov 2026 China project and initiator snapshots.
  - `kaiyuanshe.github.io-5ff8dbdc49.html`: 2015 report deck.
  - The script names non-PDF files `.html` whatever their type, so the JSON and Markdown files carry that extension.
- **Row counts:** 37 table rows over 6 answers. Identifier lists outside the tables are not counted. Totals: **correct 25, unverified 10, wrong 2**.
