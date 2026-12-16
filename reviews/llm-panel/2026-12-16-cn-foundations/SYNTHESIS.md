# Synthesis: LLM panel round 12 on CN-FOUNDATIONS (16 Dec 2026)

Everything here is level D. Model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V were checked by us on 16 Dec 2026, against a page we fetched or an archived copy.

- **Prompt:** `protocols/llm-panel/cn-foundations-{en,zh}.txt` (prompt v3). It sends a 7-bullet summary of `docs/CN-FOUNDATIONS.md` (OpenAtom registration and rename, filed donations, government money, Huawei links, projects and licences, other bodies, international ties). It asks for a ranked table of at most 6 rows (wrong/missing/disputed item; identifier; "I opened the page"; confidence), wrong identifiers first, plus a two-sentence mission question.
- **Chapter:** `docs/CN-FOUNDATIONS.md`.
- **Answers:** `reviews/llm-panel/2026-12-16-cn-foundations/` (6 files; **1 with a table**).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim. This includes the models' own "cannot verify" rows.
- **X**: the model's claim is wrong or invented (reason given).

**Pages fetched this round** (direct from the data centre, all HTTP 200 unless stated):
- `openatom.cn/journalism/detail/xKVoybb6JCu9` (the rename notice; already archived as `openatom.cn-f18dd70d00.agent.html`);
- `openatom.cn/information/work` and `openatom.cn/information/audit` (live, not re-archived: same lists as the archived copies);
- `www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html` (Xinhua, already archived `www.news.cn-0f73aa7044.agent.html`);
- `openatom.cn/journalism/detail/aJ7IrnTeVy3H` (FOSSLEGAL roundtable, already archived);
- every URL the two Z.ai answers cited (results in §D).

**Archived this round** with `tools/archive_sources.sh` into `sources/archive/`:
- `openatom.cn-1d452878c5.html`: OpenAtom news list, page 1, as of 16 Dec 2026 (URL archived with the fragment `#2026-12-16`, because the 9 Dec copy `openatom.cn-82c881da03` blocks a re-fetch of the bare URL);
- `openatom.cn-5fd673674c.html`: "开放原子国际开源基金会合作伙伴（2026年11月）" (10 Dec 2026);
- `openatom.cn-b287431378.html`: "开源鸿蒙登顶《2026全球开源发展报告》项目影响力榜" (2 Dec 2026).

**Residential tunnel:** active (`via-casa stato`: exit at home). It was used only for two CSDN URLs (HTTP 521 from the data centre). Both still returned 521 through the tunnel, with 7 s between requests. We stopped there. No CAPTCHA was met.

## 0. Coverage: which models answered

| Model | EN | ZH | Note (from the runner's `panel.log` and the raw captures) |
|---|---|---|---|
| GLM (Z.ai) | **yes (6 rows)** | **no table** | ZH capture (22,060 chars) is the model's reasoning trace, cut before any table was written. It was logged as "captured" |
| Gemini | **no answer** | **no answer** | both captures hold only the prompt and "Auto … Fai l'upgrade" (third round running for this failure) |
| Grok | **no answer** | **no answer** | both captures hold the prompt and "Continue your conversation … Sign up for free": **logged out** |
| Qwen | **none** | **none** | raw capture is the login page with an age gate ("Log in / Sign up … Confirm your age to continue"); "prompt not found in page text; not saved". **Logged out** |
| Mistral | **none** | **none** | EN raw capture is the Mistral login page (`v2.auth.mistral.ai/login`); ZH "box nobox". **Logged out** |
| ChatGPT | **none** | **none** | "box nobox" in both languages |
| DeepSeek | **none** | **none** | "toggle Search nolabel / box nobox" in both languages, the fifth round running |
| Kimi | – | – | not attempted (credits used up) |

**1 of 14 runs gave a table: 6 rows.** The only answering vendor is Chinese (Zhipu/GLM), so the METHODOLOGY §5 diversity rule (at least one Western and one Chinese model) is **not met**. No EN-vs-ZH pair and no Chinese-vs-Western comparison is possible this round. Three vendors (Qwen, Mistral, Grok) were visibly logged out, a new failure mode on top of the known "box nobox" and quota banners. The round should be treated as a failed run and repeated after the logins are restored.

## A. Per model

Counts are rows V / U / X.

**GLM (Z.ai), EN.** 1 / 3 / 2. GLM-5.3-Flash, web search on.
- **Before the table (X).** "Rename announced 30 Dec 2025 (更名公告), in use from 1 Jan 2026 … openatom.cn news item #112"; "the cited URL did not render (JS-only site)"; "a certificate issued 19 May 2026 should already bear the new name". All three are wrong. The URL serves the notice as server-rendered HTML: "关于开放原子开源基金会更名的公告 2026-12-03 17:30:43 … 经工业和信息化部同意、民政部核准 … 新名称已于2026年12月2日启用". `openatom.cn/news` returns HTTP 404. The news list (archived 16 Dec) has no 2025 rename item. The "certificate should bear the new name" inference rests on the invented 2025 date.
- **Row 1 (X).** Same 30 Dec 2025 / 1 Jan 2026 claim, "High", with a "parallel note … on openatom.org/news" (HTTP 404). The row's one true part, "no MCA approval number", only repeats the summary.
- **Row 2 (X).** "Xinhua's 6亿 is real … Same article confirms 84 projects passed TOC review, 2025 donations ¥128.84M, 100% domestic legal persons, 0 foreign." The 6亿 is right, but the rest is invented. The 25 Jun 2026 Xinhua article says "累计募集资金超6亿元，吸纳198家捐赠单位 … 白金、黄金、白银各级高等级捐赠人55家". It contains no "境外", no 128.84M and no "84". On 29 Jul 2026 OpenAtom itself still reported 77 projects (chapter, sina C), so a June article cannot give 84. The model attached our own summary's figures to the article, with "High" confidence and "No — search snippets only".
- **Row 3 (U, false "not found").** "Audit page and work-report page are JS-only and returned no content." Both pages are server-rendered; plain curl returns the report lists. The row marks this "Yes — attempted". It adds one lead: 花瓣云科技 "very likely Huawei's Petal Cloud subsidiary (recalled, unverified)". That is consistent with the chapter's C-level board link, but gives no new evidence (U).
- **Row 4 (V, small).** "USCC 53100000MJ0065161D passes the GB 32100-2015 checksum". Our recomputation (weights 1,3,9,…,28, mod 31) gives check character D, matching the code. The row's second half ("old-name certificate internally inconsistent") is X, inherited from row 1.
- **Row 5 (U, false "not found").** The 84/64/2 project counts "could not be corroborated". They are on the archived OpenAtom page of 3 Dec 2026 (A in the chapter).
- **Row 6 (U).** It lists the international-ties items as "uncorroborated". The FOSSLEGAL roundtable is on openatom.cn ("来自中国、德国、波兰的演讲嘉宾以英文展开了一场跨越法域的深度交流"). It confirms 天工开物 (田广礼, Mar 2023) and CCF ODC (王怀民, Dec 2021), which the chapter already holds.
- **Mission answer.** It says to anchor cooperation on "verifiable artefacts — OSI-approved MulanPSL, graduated projects, TOC and legal-committee processes — rather than headline funding figures that don't reconcile with filings". Actors: OpenAtom and FOSSLEGAL, the four OS communities, KAIYUANSHE/COPU/CCF-ODC, and on the EU side OSI, Eclipse, LF Europe, Apache, OW2, the Sovereign Tech Agency and public-sector OSPOs. This is sensible but generic.

**GLM (Z.ai), ZH: no table (trace only, not counted as rows).** The captured reasoning shows how the model handled its tool results. It is instructive as a hallucination case:
- It reports a WebFetch of the rename URL as "Page not found (404)". The page is live (HTTP 200, notice text above). **X.**
- It reports `/information/work` as listing "2020, 2021, 2022, 2023, 2024 … 2024年年度工作报告 (2025-04-30)". The live page lists only "2020年度工作报告 … 2023年度工作报告". **X.**
- It reports `/information/audit` as listing only 2020–2023 audit reports, "No 2024 or 2025". The live page lists "2025年审计报告 … 2025年专项审核报告 … 2024年度审计报告 …". **X.** (Points 2 and 3 swap the two pages' coverage.)
- It quotes search "snippets" that reproduce our summary almost verbatim ("100%来自境内法人，境外为0", "来自德国和波兰的发言人") and attaches them to 9 URLs. All nine fail: sohu.com ×4 → redirect to `sohu.com/404.html`; `cnblogs.com/openatom/p/18708700` and `cnblogs.com/openatom` → 404 (the account does not exist); `news.cn/tech/20260625/6f8b0e2c.html` → 404 (the real article is under `/info/20260625/a9b84c78…`); `new.qq.com/rain/a/20261212A04ZQP00` → "404 您访问的页面找不到了"; two CSDN URLs → 521 (blocked from both exits, so U). One ID, `sohu.com/a/999123456_…`, is a visibly made-up number. The model itself noticed that one sohu URL appeared with two different titles and called it "a red flag", but continued to plan on it.
- It names 孙文龙 as "首任理事长 2020–2025", succeeded by 谢少锋 in May 2025. **X**: the 2025 audit report (CAC京审字[2026]0056号, archived `file.oafimg.cn-c098e2ca35.agent.pdf`) gives "法定代表人：程晓明" and lists 程晓明 as "理事长兼秘…". The chair in 2025 was 程晓明.

**Gemini, Grok, Qwen, Mistral, ChatGPT, DeepSeek:** no usable answer (see §0).

## B. Agreements across models
None possible: one answer. Within Z.ai, EN and the ZH trace agree on only one thing: OpenAtom's disclosure pages are "unreadable/JS-only" or "404". This is false in both. The pages are server-rendered and readable with plain curl. EN put the rename in 2025. The ZH trace (from its fabricated snippets) kept 2026. So even the two languages of one model disagreed on the main date.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **EN vs ZH (same model).** EN delivered a table with two invented corrections and three false "not found" rows. ZH never reached a table, but its trace shows the same model inventing page contents for pages it said it fetched. Neither language is better. This contrasts with rounds 4–6, where Z.ai-ZH was the more accurate run.
2. **Chinese vs Western framing.** No Western-vendor answer exists this round, so we record no comparison. The one Chinese-vendor answer did not avoid the governance questions. Z.ai-EN accepted the MIIT-supervision framing as neutral ("state backing, legal personality and international ambition") and treated the rename as evidence of an internationalisation strategy. It did not raise the economic-security screening point that chapter Finding 6 makes. It recommended anchoring on verifiable artefacts rather than funding headlines, which matches the chapter's own disclosure finding.
3. No refusals or content-rule hedges. Huawei links and government money were discussed openly (as "unverifiable") in both languages.

## D. Leads table
Checks made on 16 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | The rename was announced 30 Dec 2025 and took effect 1 Jan 2026 (openatom.cn news item #112; openatom.org/news) | Z.ai-EN (pre-table + row 1, "High") | **X.** The notice (live and archived `openatom.cn-f18dd70d00`) is dated "2026-12-03 17:30:43": "新名称已于2026年12月2日启用". `openatom.cn/news` and `openatom.org/news` return 404. The 16 Dec news list (archived `openatom.cn-1d452878c5`) shows the notice between items of 2 and 4 Dec 2026. |
| 2 | Summary URL `openatom.cn/journalism/detail/xKVoybb6JCu9` does not render / is 404 | Z.ai-EN ("JS-only"), Z.ai-ZH trace ("404") | **X.** HTTP 200, 40,859 bytes, notice text in the server-rendered HTML. |
| 3 | Xinhua 25 Jun 2026 confirms 6亿, "84 projects, 2025 donations ¥128.84M, 100% domestic, 0 foreign" | Z.ai-EN row 2 | **V for "超6亿元" / X for the rest.** Article: "累计募集资金超6亿元，吸纳198家捐赠单位 … 高等级捐赠人55家 … 新增9家非限定捐赠人". It has no 84, no 128.84M and no 境外/境内 statement. The chapter already holds the 6亿 and 198/55/9 (C). |
| 4 | OpenAtom's audit and work-report pages are JS-only / unreadable | Z.ai-EN row 3 ("Yes — attempted"), Z.ai-ZH trace | **X (false "not found").** Both are server-rendered. Work page: "2020年度工作报告 … 2023年度工作报告" (still no 2024/2025, 16 Dec). Audit page: "2025年审计报告, 2025年专项审核报告, 2024年度审计报告, 2024专项信息审核报告 … 2020". Chapter lines 255/261/296 stand. |
| 5 | Work page lists 2020–2024 (2024 report of 2025-04-30); audit page lists only 2020–2023 | Z.ai-ZH trace | **X.** The opposite of the live pages (lead 4). The trace swapped the two pages' coverage. |
| 6 | USCC 53100000MJ0065161D has a valid GB 32100-2015 check character | Z.ai-EN row 4 | **V** (computed). The weighted sum of the first 17 characters, mod 31, gives check character "D", which matches. This is a cheap integrity check on an A-level identifier. Nothing to change in the chapter. |
| 7 | 花瓣云科技有限公司 is Huawei's Petal Cloud company / "华为技术有限公司全资子公司, est. Dec 2021, Dongguan, registered capital ¥500M" | Z.ai-EN row 3 (recalled); Z.ai-ZH trace (snippet, no URL) | **U.** No URL was given. The chapter has a board-level link (C, stockstar 29 Jun 2026). A registry extract (国家企业信用信息公示系统) is still needed. Kept as an unverified lead with the specific claims to test. |
| 8 | First chair 孙文龙 (2020–2025); 谢少锋 elected chair in May 2025 | Z.ai-ZH trace (sohu URL, 404) | **X.** The 2025 audit report (archived `file.oafimg.cn-c098e2ca35.agent.pdf`): "法定代表人：程晓明"; 程晓明 "理事长兼秘[书长]". The chapter (A) dates 谢少锋 to on or before 19 May 2026. |
| 9 | Nine article URLs (sohu ×4, cnblogs, news.cn/tech, qq.com, CSDN ×2) "confirming" the summary | Z.ai-ZH trace | **X for 7** (404 or redirect to a 404 page; the cnblogs account itself 404). **U for 2 CSDN** (521 from the data centre and from home). The "snippets" echo our summary's wording, so they are fabricated or contaminated tool results. |
| 10 | Projects 84/64/2, OpenAnolis signing, HK/LSCM, FOSSLEGAL, KAIYUANSHE FY2021, Open Source Congress "could not be corroborated" | Z.ai-EN rows 5–6 | **U (false "not found").** At least the 84/64/2 (archived `openatom.cn-7b1938cf4d`, A), FOSSLEGAL (archived `-dcc7d64580`, A, re-read today) and the Congress (C) are held. |
| 11 | 天工开物 (田广礼, Mar 2023) and CCF ODC (王怀民, Dec 2021) "check out" | Z.ai-EN row 6 | **V, no change** (chapter already A-v / B / C). |
| 12 | *By-product of our checks:* the OpenAtom news list now carries December posts, including the rename notice | — (our fetch while checking lead 1) | **V** (archived `openatom.cn-1d452878c5`, 16 Dec): items dated 2026-12-15, 12-10, 12-07, 12-04, "关于开放原子开源基金会更名的公告 … 2026-12-03 17:30:43", 12-03, 12-02, 12-01, 11-30, 11-27, 11-26. Chapter lines 280, 281 and 298 ("newest item 12 Nov", "no rename post", "news list stops at Sep 2026") are outdated. |
| 13 | *By-product:* November 2026 donors include a US-chip subsidiary (AMD China as openEuler silver donor) and new platinum donors | — (our fetch, news list) | **V** (archived `openatom.cn-5fd673674c`, 10 Dec 2026): "2026年11月，以下单位成为开放原子国际开源基金会捐赠人 … 智元创新 (上海)科技股份有限公司 成为白金捐赠人 · 北京凝思软件股份有限公司 成为白金捐赠人 · 山东开鸿数字科技有限公司 成为黄金捐赠人 · 恒科科技产业有限公司 · 平凯星辰（北京）… 成为白银捐赠人"; "开源欧拉 社区捐赠人 · 超威半导体产品（中国）有限公司 成为白银捐赠人"; openKylin: "进迭时空（杭州）科技有限公司 成为白金捐赠人". This adds to the chapter's "100% domestic legal persons" point: the foreign groups' Chinese subsidiaries (Intel APAC R&D in 2024–25, now AMD China) count as domestic. |
| 14 | *By-product:* GOSD 2026 places OpenAtom 2nd among foundations (OpenRank 99,965.35, 23,173 active developers) and OpenHarmony 1st among projects (75,809.42) | — (our fetch) | **V as OpenAtom's self-report** (archived `openatom.cn-b287431378`, 2 Dec 2026): "开放原子开源基金会以OpenRank 99,965.35、活跃开发者23,173人的成绩位列全球第二，仅次于Linux基金会，领先于Apache软件基金会（81,247.51）"; period "2025年7月1日至2026年6月30日". GOSD 2026 is already in the review queue for other chapters (REVIEW-QUEUE lines 335–352, 473–474). CN-FOUNDATIONS does not cite it. |

## Round 12 assessment

**Usefulness.** Very low. No model lead corrects or extends the chapter. The one verified model row (USCC check character) confirms an identifier we already hold at A. The two useful additions (leads 12–13) came from our own fetches while disproving Z.ai-EN's 2025 date. They are by-products, as in rounds 10 and 11. The round mainly tested the chapter's A-level items against fresh fetches, and all of them held: the rename notice, the work page still at 2020–2023, the audit page at 2020–2025, Xinhua's 6亿 and the FOSSLEGAL text.

**Noise.** 2 X and 3 U in 6 rows: 5 of 6 rows (83%) carried no new information. Both X rows were "High". The ZH trace adds 5 more wrong claims (leads 2, 5, 8 and 9 plus the "404") and 7 dead URLs. This is the round's worst failure. A model reported tool results for pages it "fetched" that contradict the live pages, and its search "snippets" restate our own prompt.

**False "not found".** 3 of 6 rows (Z.ai-EN rows 3, 5, 6), all on items we hold at A or B. Z.ai-EN's claim that openatom.cn is "JS-only" is false, and it led the model to give up on every financial item. As in rounds 2–11, a "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** No, and the sample is tiny:

| Marked | Rows | V | U | X |
|---|---|---|---|---|
| "yes" (attempted) | 1 | 0 | 1 | 0 |
| "no" (snippets / memory / computed) | 5 | 1 | 2 | 2 |

The ZH trace is worse evidence. It said it had opened (WebFetch) three openatom.cn pages and reported contents that are wrong for all three. A claimed fetch, a quoted snippet or a URL from the model was not a signal of correctness this round. Confidence did not discriminate either: both X rows were "High".

**What to change** (details in `improvements.md`):
1. **The runner must stop the round when fewer than one Western and one Chinese model pass the pre-flight.** This round had one model and three logouts. The proposal has been raised since round 5.
2. Add a login check to the pre-flight ("Log in / Sign up" or an auth URL → stop and alert), because three vendors were logged out.
3. Require a quoted sentence and the page date for every date correction. Discount any "confirmation" whose quoted text matches the prompt's wording.
4. Tell models that openatom.cn pages are server-rendered and give the direct PDF URLs. Mark A-level items "[A, archived]" with a quoted line (proposed since round 4).

## E. Notes
- **Search contamination / echo.** The Z.ai-ZH "snippets" reproduce our summary's own phrases ("100%来自境内法人，境外为0"; "来自德国和波兰的发言人"; "FY2022–FY2025未发布年度报告" in substance). No such page exists at the URLs given. Either the model fabricated the tool output, or the search backend returned a page built from our prompt. In both cases these are echoes, not confirmations. Neither answer cited eu-china-commons.eu.
- **Runner.** `panel.log` shows Qwen and Mistral-EN "saved" login pages (189 and 97 chars) that were correctly not copied to the repo ("prompt not found in page text"). But Gemini (both languages, upgrade banner), Grok (both languages, sign-up wall) and Z.ai-ZH (trace without a table) were copied and logged as "captured" in `data/llm-runs.tsv`. The round-11 rule "reject captures with no table" is still not implemented.
- **Chapter consistency (not a model finding).** Chapter line 7 dates the rename announcement to 28 Nov 2026 (the chair's speech, C114). Line 248 dates the formal notice to 3 Dec, with the name in use from 2 Dec. Both are right, as different kinds of date (round-4 rule). The §1 bullet could say so explicitly.
