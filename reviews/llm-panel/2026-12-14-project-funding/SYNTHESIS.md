# Synthesis: LLM panel round 10 on PROJECT-FUNDING (14 Dec 2026)

Everything here is level D. Model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V were checked by us on 14 Dec 2026, against a page we fetched or an archived copy.

- **Prompt:** `protocols/llm-panel/project-funding-{en,zh}.txt` (prompt v3). It sends a 7-bullet summary of `docs/PROJECT-FUNDING.md` (updated to 9 Dec 2026). It asks for a ranked table of at most 6 rows with these columns: wrong/missing/disputed item; identifier; "I opened the page"; confidence. Wrong identifiers or figures come first. The round had no mission question.
- **Chapter:** `docs/PROJECT-FUNDING.md`.
- **Answers:** `reviews/llm-panel/2026-12-14-project-funding/` (10 files; 9 with a table).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim. This includes the models' own "cannot verify" rows.
- **X**: the model's claim is wrong or invented (reason given).

**Pages archived this round** with `tools/archive_sources.sh` (all direct, HTTP 200):
- `osb-alliance.de-2c5f5e8672.html`: OSBA press release, 23 Oct 2024, "SCS wird nachhaltig abgesichert";
- `www.nbd.com.cn-d1972d5ba7.html`: NBD, 20 Nov 2026, DeepSeek registration change;
- `raw.githubusercontent.com-3a047b0bb5.html`: KubeSphere LICENSE;
- `www.sovereign.tech-38ddd08e61.pdf`: STF pilot-phase evaluation report;
- `www.sovereign.tech-7686296026.html`: STA page for curl;
- `www.sovereign.tech-8f11241b84.html`: STA page for the OpenSSL Foundation;
- `file.oafimg.cn-1cf27e3512.pdf`: OpenAtom 2023 年度工作报告, 62 pp., image-only;
- `huggingface.co-074f893f58.html`: Hugging Face commit log of `openeurollm/prelude-base` (JSON).

**Archived copies re-read:**
- `finance.eastmoney.com-39a8fb9520.agent.html` (NBD, 23 Nov 2026);
- `www.36kr.com-dd3121ad53.agent.html`;
- `alt.scs.community-2fdf338742.agent.html` and the final report `alt.scs.community-08ea6370b7.agent.pdf`;
- STA Sequoia pages `www.sovereign.tech-88f07edb15/-5985f6e80b/-e2caf169d5.agent.html`;
- `digital-strategy.ec.europa.eu-6001d888d2.html`;
- `openeurollm.eu-27013ee30f/-eff3e8f1a6.agent.html`;
- `dify.ai-767bc469a9.agent.html`;
- `github.com-4718a5687c.agent.json`;
- `blog.documentfoundation.org-fce2a1f5bc.html`;
- `www.news.cn-0f73aa7044.agent.html`;
- OpenAtom 2025 audit `file.oafimg.cn-c098e2ca35.agent.pdf` (via `docs/CN-FOUNDATIONS.md`).

**Live fetches without archiving:**
- Open Collective GraphQL for `curl`;
- `sovereign.tech/tech/gnupg` and `/tech/openssl`, both HTTP 404;
- `openeurollm.eu/blog` index;
- the Hugging Face models API;
- `scs.community/...final-report/`, which redirects to sovereigncloudstack.org with the same text.

**Not reachable:** Reuters (HTTP 401), BusinessWire (no response) and thestandard.com.hk (HTTP 403). These leads stay U. We did not need the residential tunnel: the only Chinese pages needed (NBD, eastmoney, oafimg, news.cn) answered from the data centre or were archived.

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| GLM (Z.ai) | yes (6 rows) | yes (6 rows) | web browsing in both ("Explored 6 files, 4 Searches"); EN read the project's own site (see §E) |
| Mistral | yes (6 rows) | yes (6 rows) | web search (8 and 16 searches); first complete Mistral pair since round 6 |
| Qwen | yes (4 rows) | yes (6 rows) | complete captures; EN gave only 4 rows |
| Gemini | yes (6 rows) | **no answer** | ZH capture holds only the prompt plus UI chrome ("Auto … Fai l'upgrade"): no answer was generated or captured. An upgrade/quota prompt is likely, but the page does not say so |
| Grok | yes (6 rows) | yes (6 rows) | first complete Grok pair in several rounds (no "Free tier limit" page) |
| ChatGPT | **none** | **none** | runner log "chatgpt en/zh box nobox": no input box (logout or UI change) |
| DeepSeek | **none** | **none** | "toggle Search nolabel / box nobox" in both languages, the third round running |
| Kimi | – | – | not attempted (credits used up) |

9 of 14 runs gave a table, for **52 table rows**. Western (Mistral, Gemini, Grok) and Chinese (GLM, Qwen) vendors both answered, so the METHODOLOGY §5 diversity rule is met this round. ChatGPT and DeepSeek have now been missing for three rounds.

## A. Per model

Counts are rows V / U / X.

**Mistral.** EN 3/3/0. ZH 5/1/0. This is the best and cleanest pair of the round: no X, and both answers say exactly what they did and did not open.
- **ZH row 1 (V, citation fix).** The €200,000 Sequoia tranche is on `/tech/sequoia-pgp-2022` ("Sequoia PGP (2022) … €200,000.00 Investment Year(s) 2022, 2023"). The €225,000 is on `/tech/sequoia-2026` ("Sequoia (2026) … €225,000.00 … Details coming soon"). Our summary cites only `/tech/sequoia-pgp-2023` for all three tranches.
- **ZH row 2 (V).** The 34.39亿 is 杭州程砚's registered contributions, not the round size. "1050多亿" is an investor's statement. It also pointed to NBD 20 Nov (`nbd.com.cn/articles/2026-11-20/4653473.html`). That article gave the round's best new fact (lead 2).
- **ZH row 5 (V, pointer).** The STF pilot evaluation report lists no GnuPG among its nine pilot projects. Its OpenPGP money went to Sequoia-PGP and to OpenPGP.js/GopenPGP (lead 7).
- **EN row 1 (V).** 杭州程砚 holds 17.27% of DeepSeek's operating company (NBD: "持有深度求索17.265%的股权"). The round was ~RMB 105.5bn at RMB 615.5bn post-money; NBD attributes these to "第三方平台数据", so they are C. "China Mobile RMB 8bn" and "state capital ~27%" remain U.
- **EN row 3 (V, pointer).** `file.oafimg.cn/official/f21cc9b297cb34dc2e3120946c2fa32d.pdf` is OpenAtom's 2023 年度工作报告 (62 pp., printed from the MCA system on 14 Mar 2024). This is the primary that our summary leaves unnamed.
- **Its "not found" rows were honest about the attempt but were false negatives:**
  - EN row 2: "over RMB 50bn not confirmed". 36Kr reads "募资总额超过500亿元人民币（约74亿美元）".
  - EN row 4: EC as founding investor of the Scaleup Europe Fund. Our EIC archive has it.

**GLM (Z.ai).** EN 1/3/2. ZH 4/1/1. ZH was the stronger of the two, the reverse of the round-9 pattern.
- **ZH row 1 (X, with the round's best by-product).** "SCS BMWK funding started July 2021, not 1 Mar 2021." The OSBA page does say "SCS wird seit Juli 2021 durch das BMWK gefördert", but that is a boilerplate "about" box. The final report's title page gives "(01.03.2021 – 31.12.2024)", so the chapter's date is right. The **same page** carries the grant amount we had been missing for a month: "nach der Projektphase, die das Bundesministerium für Wirtschaft und Klimaschutz mit rund 13,2 Millionen Euro finanziert hat" (lead 1).
- **ZH row 2 (V).** Tencent's 上海珩岫 and the three CATL funds hold 9.5653% each of 杭州程砚, the largest stakes. China Mobile (中移投资控股) holds 7.6522%, together with CITIC Securities. China Telecom subscribed 9868.4万 (≈2.87%).
- **ZH row 3 (V, but misframed as an error).** curl's "Total raised $445,025.91" is the **net** amount. Our US$505,058 is the gross `totalAmountReceived`, which was US$506,307.20 on 14 Dec. Both figures are right; the chapter just doesn't say which one it uses.
- **ZH rows 4–5 (V).** The Sequoia 2026 page title; OpenEuroLLM's €37.4M total budget.
- **ZH row 6 (U).** Its "Reuters 16 Jun reports >50bn directly" lead could not be fetched (HTTP 401). Search results show the Reuters piece itself cites The Information, so it would not be an independent upgrade.
- **EN row 1 (X).** "17 Nov is wrong by 1–5 days." NBD (23 Nov, archived) reads "天眼查显示，11月17日，DeepSeek的工商主体…完成投资人变更". The 18–22 Nov dates are publication dates.
- **EN row 6 (X).** "'17 by Apr 2025' is not verified anywhere." The archived final-report post reads "It was founded by 14 companies, meanwhile 17".
- **EN outside the table (X).** "The STF Sequoia 2022 page shows 2022 only." The page reads "Investment Year(s) 2022, 2023".
- **EN row 5 (V).** The official Prelude blog page shows no date. This is true; see lead 9.

**Grok.** EN 4/0/2. ZH 4/2/0. This was its best round, but almost every V repeats our own published figures, and EN cites our site (§E).
- **EN row 1 (X).** "Huawei 37% lacks a primary; ~48%." The 48% is the share of all **listed large donors** (35.952M), not Huawei's. CN-FOUNDATIONS (A, OCR) reads "Huawei Device and Huawei Technologies gave ¥27.85M, 37% of all donations". Grok read our own summary page and misread it.
- **EN row 6 (X).** "curl STF €195,500 (Wikipedia)." The STA page, fetched today and archived, reads "Amount €195,000.00". Grok-ZH got this right.
- **V rows, all already in our files:**
  - the second round of ~RMB 105.5bn (NBD);
  - Sequoia 2026 as a separate page with "Details coming soon";
  - OpenEuroLLM €37.4M;
  - OpenAtom filed 2022–23 donations of ~¥139M against the "¥600M+" (CN-FOUNDATIONS already says this).

**Gemini.** EN 4/2/0. ZH none (empty capture).
- **EN row 3 (V).** It asks whether the 2023 OpenAtom shares still hold in 2026. They do not. Our own CN-FOUNDATIONS holds 2025 audited figures that the chapter has not taken up (lead 5).
- **EN row 2 (V).** Prelude checkpoints were public before 2 Dec. The `openeurollm/prelude-base` repo was created on 20 Jul 2026 (HF API), and our 1 Dec archive of `/prelude` reads "Prelude checkpoints are openly available".
- The other rows confirm items already in the chapter or are honest "not verified" rows.

**Qwen.** EN 0/1/3. ZH 3/1/2. It was again the worst Chinese-identifier denier, and all of its X rows are "yes / high".
- **EN row 1 (X).** "36Kr reports a US$50bn valuation, not a RMB 50bn raise." 36Kr: "募资总额超过500亿元人民币（约74亿美元）". It mentions a valuation of over US$50bn separately.
- **EN row 3 (X).** "Prelude was released 3 or 4 Dec." No source was given. The HF commit log shows the release-day uploads on 2 Dec 2026: logos, README updates, and "Upload Prelude-9b-Public_Summary_of_Training_Content…".
- **EN row 4 (X).** "KubeSphere stays standard Apache 2.0." Issue #6550 reads "保持使用 Apache License 2.0 with additional conditions". The LICENSE adds commercial-use and SaaS restrictions (lead 8).
- **EN row 2 (U).** Dify "9 Mar, not 10 Mar". The blog reads "Written on Mar 10, 2026". Search results show a BusinessWire release dated March 9, 2026 (Menlo Park), which we did not fetch. Both dates may be right in different time zones.
- **ZH rows 1–2 (X).** "The Xinhua URL is probably fabricated; ¥600M is only in secondary summaries." The URL is archived and reads "累计募集资金超6亿元，吸纳198家捐赠单位". Mistral-EN, Mistral-ZH and Gemini-EN opened it.
- **ZH row 3 (U).** "DeepSeek had capital operations in 2024." No identifier was given.

**ChatGPT, DeepSeek:** no answer (see §0).

## B. Agreements across models
- **DeepSeek's second round is about RMB 105.5bn.** Mistral-EN, Gemini-EN, Grok ×2 and Z.ai-EN say so. NBD's 20 Nov article gives "本轮融资规模约1055亿元，投后估值6155亿元" from third-party platform data (C). Our "over RMB 105bn" stands.
- **The Sequoia citation is incomplete.** Z.ai-ZH, Mistral-ZH and Grok ×2 raise it: three tranches sit on three pages, and the summary cites one (V).
- **OpenEuroLLM's total budget is €37.4M.** Z.ai-ZH, Grok-EN and Z.ai-EN (pre-table) give it (V, archived EC page). This is already queued for another chapter, not for this one.
- **The Prelude date is uncertain.** Z.ai-EN, Gemini-EN and Qwen-EN raise it. The official page is undated (V), the checkpoints predate it (V), and the HF commit log supports 2 Dec as release day. "3/4 Dec" is X.
- **Confirmed as written:** STF curl/OpenSSL/KDE figures, Nextcloud/Armira, Mistral Series D, Qt H1–Q3 sales, TDF €2,175,997 ("Total income for 2025 reached € 2,175,997"), Xinhua "超6亿元 / 198家", and grant 101195233. These confirmations came from 7 of 9 answers and used about 12 rows.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **Same identifier, opposite verdicts.**
   - Xinhua URL: "fabricated" (Qwen-ZH, X) against "opened and confirmed" (Mistral ×2, Gemini-EN, V).
   - curl STF: €195,500 (Grok-EN, X) against €195,000 (Grok-ZH, V).
   - DeepSeek registration date: "wrong" (Z.ai-EN, X) against "17 Nov confirmed" (Mistral-ZH, V).

   The answer that opened the primary was right each time.
2. **EN vs ZH of the same model.**
   - Z.ai: ZH 4 V / 1 X against EN 1 V / 2 X.
   - Mistral: ZH 5 V against EN 3 V, both with 0 X.
   - Qwen: ZH 3 V / 2 X against EN 0 V / 3 X.
   - Grok: ZH 4 V / 0 X against EN 4 V / 2 X.

   This round ZH was the better or equal run for every model with both languages. ZH answers checked Chinese registration sources (NBD, eastmoney) directly. EN answers leaned on English aggregators (Biggo, Longbridge, Wikipedia).
3. **Framing.**
   - Chinese-vendor answers (Z.ai-ZH, Qwen-ZH) treated DeepSeek's state shareholders (China Mobile, China Telecom) as ordinary cap-table detail. Z.ai-ZH stressed that the summary omits the *largest* investors, Tencent and CATL, which shifts the reading from "state money" to "private strategic money with SOE participation".
   - Western-vendor answers (Mistral-EN, Gemini-EN) foregrounded the state share ("state capital ~27% vs 2% in round 1"; "the single-company label is outdated").

   Both are recorded as perspectives. The verified cap table (lead 2) supports the more nuanced reading: the largest LPs are private strategic groups, and there is a small direct state-fund stake.
4. No refusals or content-rule hedges from any model. No model questioned the "MIIT-supervised" label or the Xinchuang framing.

## D. Leads table
Checks made on 14 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | SCS BMWK grant amount ≈ €13.2M; Forum SCS-Standards' 14 founders put up a €257,000 annual budget | Z.ai-ZH (by-product of an X row; it cited the page for "Juli 2021") | **V** (archived `osb-alliance.de-2c5f5e8672.html`, OSBA release 23.10.2024): "Der Sovereign Cloud Stack wird auch nach der Projektphase, die das Bundesministerium für Wirtschaft und Klimaschutz mit rund 13,2 Millionen Euro finanziert hat, professionell weiterentwickelt"; "Insgesamt haben die bisher 14 Unternehmen zusammen ein Jahresbudget von 257.000 Euro gestellt." This closes the chapter's Gaps item (C → A, the grantee's own statement; a Förderkatalog cross-check is still advisable). |
| 2 | DeepSeek: 杭州程砚 holds 17.265% of the operating company; the **National AI Industry Investment Fund** (国家人工智能产业投资基金) holds a direct ~0.39%; Tencent- and CATL-linked LPs are largest at 9.5653% each; China Mobile and CITIC Securities 7.6522% each; China Telecom 9868.4万 | Mistral-ZH (NBD pointer), Mistral-EN (17.27%), Z.ai-ZH (shares) | **V/B** (archived `www.nbd.com.cn-d1972d5ba7.html`, NBD 20 Nov 2026): "新增股东杭州程砚…后者持有深度求索17.265%的股权"; "其中国家人工智能产业投资基金已于近期直接入股深度求索约0.39%"; "腾讯旗下上海珩岫…与宁德时代相关三只基金各以9.57%出资比例并列第一大出资人". Eastmoney/NBD 23 Nov (archived): "中国移动旗下中移投资控股，以及中信证券投资有限公司，出资比例均为7.6522%". This corrects our framing: the direct state stake named by a B source is the **AI** fund, not the IC "Big Fund" that 36Kr names ("大基金的资金直接注入DeepSeek主体"). |
| 3 | Round 2 ≈ RMB 105.5bn, post-money ≈ RMB 615.5bn | Mistral-EN, Gemini-EN, Grok ×2 | **V as reported (C):** NBD 20 Nov: "第三方平台数据显示，本轮融资规模约1055亿元，投后估值6155亿元". Our "over RMB 105bn" stands. |
| 4 | curl Open Collective "$445,025.91, not $505,058" | Z.ai-ZH | **V (definition), not an error.** GraphQL 14 Dec: `totalAmountReceived` US$506,307.20 (gross), `totalAmountReceived(net:true)` US$445,025.91. Our 3 Dec figure is gross; the chapter should say so. |
| 5 | The OpenAtom 2023 shares may not hold in 2026; the 2023 report should be cited directly | Gemini-EN; Z.ai-EN (row 2, "identifier not located"); Mistral-EN (URL) | **V.** The URL is the OpenAtom 2023 年度工作报告 (archived `file.oafimg.cn-1cf27e3512.pdf`, title page "开放原子开源基金会 2023 年度工作报告"). The 2025 audit (archived `file.oafimg.cn-c098e2ca35.agent.pdf`) lists Huawei Cloud fees paid via ChinaSoft: "8,623,637.29 … 华为云 2024 年 12 月-2025 年 11 月费用" (openEuler) and "18,650,587.46" (OpenHarmony). CN-FOUNDATIONS has these and the 2025 Huawei donations (¥10.9M + ¥1.0M). PROJECT-FUNDING still uses only 2023. |
| 6 | Sequoia tranches sit on three pages: `/tech/sequoia-pgp-2022`, `/tech/sequoia-pgp-2023`, `/tech/sequoia-2026` ("Sequoia (2026)") | Mistral-ZH, Z.ai-ZH, Grok ×2 | **V** (archived `-88f07edb15`: "Sequoia PGP (2022) … €200,000.00 Investment Year(s) 2022, 2023"; `-e2caf169d5`: "Sequoia (2026) … Current Investment Amount €225,000.00 … Details coming soon"). Z.ai-EN's "2022 only" is **X**. |
| 7 | STF pilot: no GnuPG; OpenPGP money also went to OpenPGP.js/GopenPGP | Mistral-ZH (pointer; it marked GnuPG "unconfirmed") | **V** (archived `www.sovereign.tech-38ddd08e61.pdf`): "In der Pilotphase des STF wurden neun Projekte … ausgewählt … OpenMLS, Curl, WireGuard, OpenSSH, Bundler/RubyGems, OpenBGPd, Sequoia-PGP, Fortran Package Manager und OpenPGP.js/GopenPGP". `/tech/gnupg` was still 404 on 14 Dec. This refines our "German OpenPGP maintenance money went to Sequoia PGP instead". |
| 8 | KubeSphere licence is "standard Apache 2.0" | Qwen-EN | **X.** Issue #6550 (archived): "保持使用 Apache License 2.0 with additional conditions". LICENSE (archived `raw.githubusercontent.com-3a047b0bb5.html`): "explicit permission or a commercial license from the producer is required for … Commercial use … Offering KubeSphere as a SaaS"; "These additional conditions apply exclusively to KubeSphere version 4.x and all future versions". By-product V: the exact conditions can go into Pattern 9. |
| 9 | Prelude 9B date: "3/4 Dec" or "earlier in fall" | Qwen-EN (X), Z.ai-EN (official page undated, V), Gemini-EN (checkpoints earlier, V) | **Mixed.** The blog and the blog index show no date (fetched 14 Dec). HF commit log (archived `huggingface.co-074f893f58.html`) shows the release uploads on 2026-12-02 ("Upload Prelude-9b-Public_Summary_of_Training_Content_for_GeneralPurpose_AI_model"). HF API: repo created 2026-07-20. Our 2 Dec is supported but not by the page we cite. |
| 10 | OpenEuroLLM total budget €37.4M | Z.ai-ZH, Grok-EN, Z.ai-EN | **V** (archived `digital-strategy.ec.europa.eu-6001d888d2.html`): "OpenEuroLLM has a total budget of €37.4 million of which €20.6 million comes from the Digital Europe Programme". |
| 11 | SCS funding started "Juli 2021", not 1 Mar 2021 | Z.ai-ZH | **X** as a correction. The OSBA boilerplate says "seit Juli 2021"; the final report (archived `-08ea6370b7.agent.pdf`) title page reads "(01.03.2021 – 31.12.2024)". Keep the report's project period. |
| 12 | "17 by Apr 2025" unverified; canonical URL is scs.community | Z.ai-EN | **X** (archived: "founded by 14 companies, meanwhile 17"). scs.community now redirects to sovereigncloudstack.org with the same text; this is not an error. |
| 13 | DeepSeek registration "18–22 Nov, not 17 Nov" | Z.ai-EN | **X.** NBD 23 Nov: "11月17日…完成投资人变更". NBD 20 Nov says "11月19日，据天眼查工商信息显示", which is the date of the lookup, not of the change. |
| 14 | 36Kr reports a $50bn valuation, not a RMB 50bn raise | Qwen-EN | **X.** 36Kr archive: "募资总额超过500亿元人民币（约74亿美元）". |
| 15 | Xinhua URL "fabricated"; ¥600M only in secondary sources | Qwen-ZH | **X.** Archived `www.news.cn-0f73aa7044.agent.html`: "累计募集资金超6亿元，吸纳198家捐赠单位". |
| 16 | Huawei "37%" lacks a primary; really ~48% | Grok-EN | **X.** 48% is the share of all listed large donors (35.952M); Huawei's 27.85M is 37% (CN-FOUNDATIONS, A OCR). Grok cited our own site. |
| 17 | curl STF €195,500 | Grok-EN | **X.** STA page (archived `-7686296026`): "Amount €195,000.00 Investment Year(s) 2022, 2023". |
| 18 | Dify announced 9 Mar 2026 (BusinessWire), not 10 Mar | Mistral-EN, Qwen-EN, Qwen-ZH | **U.** The blog (archived) reads "Written on Mar 10, 2026". A search result shows "MENLO PARK, Calif.--(BUSINESS WIRE)--March 9, 2026" with a $180M valuation; not fetched. Likely a time-zone or channel difference. |
| 19 | Reuters (16 Jun 2026) reported the >RMB 50bn round directly → upgrade to B | Z.ai-ZH | **U.** Reuters HTTP 401. Search results suggest Reuters relayed The Information, as 36Kr does, so the upgrade would not be independent. |
| 20 | China Mobile put in RMB 8bn; state capital ~27% of round 2 (vs 2% in round 1) | Mistral-EN | **U.** Not in NBD/eastmoney: those give 中移投资 a 7.6522% share and a subscription of 2.63亿 in 杭州程砚. |
| 21 | OpenAtom filed donations 2022–23 ≈ ¥139M, far below "¥600M+" | Grok-ZH, Grok-EN | **V, no change.** Already in CN-FOUNDATIONS (filed 2020–2025 ≈ ¥468M). |
| 22 | EC is a founding investor of the Scaleup Europe Fund "not found" | Mistral-EN | **U / false "not found"** (archived EIC page in chapter Updates). |
| 23 | Matrix PDF unretrievable / "needs table check" | Z.ai-EN, Grok-ZH, Mistral-ZH (mirror on www2.matrix.org) | **U.** Archived at A (`matrix.org-e7f09524ba.agent.pdf`). |
| 24 | DeepSeek had "capital operations in 2024", so 2026 is not its first external capital | Qwen-ZH | **U.** No identifier given. 36Kr describes 2026 as the first outside round. |
| 25 | Confirmations: STF curl/OpenSSL (`/tech/openssl-foundation`, "2025, 2026")/KDE; TDF €2,175,997; Nextcloud; Mistral; Qt; grant 101195233 | Mistral ×2, Z.ai ×2, Grok ×2, Qwen-ZH, Gemini-EN | **V, no change.** Minor: the OpenSSL STA page slug is `openssl-foundation` (archived `-8f11241b84`). |

## Round 10 assessment

**Usefulness.** Medium to high, the best since round 7. The chapter has no verified factual error. The round closed one long-open gap and corrected one framing.
- **Gap closed:** the SCS grant amount, ≈ €13.2M, in the grantee's own release (lead 1).
- **Framing corrected:** the direct state stake in DeepSeek reported by a B source is the National AI Industry Investment Fund at ~0.39%, not the IC Big Fund (lead 2).
- **Precisions:** gross vs net for curl (lead 4); the stale 2023 OpenAtom figures against our own 2025 audit data (lead 5); the Sequoia citation (lead 6); the STF pilot's OpenPGP money (lead 7); the KubeSphere licence terms (lead 8); the Prelude date provenance (lead 9).

The two best findings came from **pointers and by-products**, not from the rows' main claims. Z.ai-ZH's wrong "Juli 2021" correction sent us to the page that carries €13.2M. Mistral-ZH's citation of NBD 20 Nov carried the AI-fund stake.

**Noise.** 10 X in 52 rows (19%), down from 46% in round 9. About 12 rows went to confirming A-level items, and 5 rows were false "not found / not verified" on archived items: Mistral-EN ×2, Z.ai-EN ×2, and the Xinhua denial counted as X. Grok and Z.ai-EN read our own website and turned our figures back into "confirmations" or misreadings (§E).

**False "not found".** 7 rows in total. Two of them are among the X rows (Qwen-ZH Xinhua ×2). The others are U: Mistral-EN on 36Kr's RMB 50bn and on the EC/Scaleup Fund, Z.ai-EN on the Xinhua page, the Matrix PDF and the OpenAtom 2023 report. As in rounds 2–9, a "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** This round, yes, more than before:

| Marked | Rows | V | U | X |
|---|---|---|---|---|
| "yes" (incl. "yes, search snippet", "partial", "yes but retrieval failed") | 36 | 24 (67%) | 6 (17%) | 6 (17%) |
| "no" / "snippets only" / "tried, timed out" | 16 | 4 (25%) | 8 (50%) | 4 (25%) |

But 6 of the 10 X rows were "yes", and all 6 were "high" (Qwen-EN ×3, Grok-EN ×2, Z.ai-ZH ×1). The label still cannot be used to accept a claim, only to rank which rows to check first. Confidence did not discriminate: 8 of 10 X rows were "high".

**What to change** (details in `improvements.md`):
1. Say gross/net and dataset field for every platform figure.
2. Give the full citation chain for multi-page amounts.
3. Ask models to report every page they opened that carries an amount we mark "not verified".
4. Log and discount answers that read eu-china-commons.eu.
5. Fix the ChatGPT/DeepSeek runner failures before the next round.

## E. Notes
- **Search contamination.**
  - Z.ai-EN says the OpenAtom figures have "partial corroboration only in opensourceway.blog and the user's own eu-china-commons.eu page".
  - Grok-EN cites "eu-china-commons.eu/research/chinese-foundations/" as its source for the OpenAtom tables, and misreads it (lead 16).
  - Round 9 reported the same for Z.ai-ZH.

  The panel is no longer blind to our published claims. "Confirmations" that rest on our own site must be discounted.
- **Gemini-ZH** saved only the prompt and UI chrome. The runner logged it as captured ("gemini zh ved … 4347"), so the round-6 rule requiring a complete table before saving is still not enforced for Gemini.
- **Runner:** ChatGPT failed with "box nobox" and DeepSeek with "toggle Search nolabel" for the third consecutive round. The pre-flight did not reschedule them.
