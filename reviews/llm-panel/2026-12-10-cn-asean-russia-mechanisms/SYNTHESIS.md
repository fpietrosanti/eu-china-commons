# Synthesis: LLM panel round 6 on CN-ASEAN-RUSSIA-MECHANISMS (10 Dec 2026)

Level D throughout: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V below were checked by us, on 10 Dec 2026, against a page we fetched or an archived copy.
Prompt: `protocols/llm-panel/cn-asean-russia-mechanisms-{en,zh}.txt` (prompt v3). It sends an 8-bullet summary of `docs/CN-ASEAN-RUSSIA-MECHANISMS.md` and asks for a ranked table of at most 6 rows with these columns: what is wrong, missing or disputed; the identifier; "I opened the page: yes/no"; and confidence. Wrong identifiers are to be listed first. A two-sentence mission question follows.
Chapter: `docs/CN-ASEAN-RUSSIA-MECHANISMS.md`. Answers: `reviews/llm-panel/2026-12-10-cn-asean-russia-mechanisms/` (14 files, 13 with an answer).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim.
- **X**: the model's claim is wrong or invented (reason given).

Archive file names are in `sources/archive/` (see `index.tsv`).

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes | yes | complete; ZH returned two tables (12 rows, limit 6) |
| DeepSeek | yes | yes | complete; web search on (23 / 19 pages) |
| GLM (Z.ai) | **partial** | yes | EN capture ends in the middle of row 6 ("…to "MIIT and CAIC"), so it was taken before the model finished |
| Mistral Le Chat | yes | yes | complete (12 / 14 searches) |
| Gemini | yes | yes | complete, but every row is "no (recalled from memory / search snippet only)" |
| Grok | yes | yes | complete (48 / 88 sources) |
| Qwen | **none** | yes | EN capture contains only "Reading sources… Skip", so the runner saved the page before the answer existed. This is the fourth round with a Qwen capture failure. |
| Kimi | – | – | Not attempted (free credits used up). |

The runner pre-flight fixed last round's "box nobox" failures: all seven runner models were reached in both languages. That gives 13 usable answers and **84 table rows**. All three Chinese vendors answered (DeepSeek ×2, Z.ai ×2, Qwen-ZH), so the Chinese-vs-Western comparison is usable this round.

## A. Per model

**ChatGPT** (EN 6 rows, ZH 12 rows).
- EN: no wrong row. Its top two rows say that the 30th communiqué and the 20 May 2026 statement contain separate open-source clauses (V). The chapter has both clauses (§4.1, R4), but our summary dropped them.
- EN row 5 cites a "Guangxi CCPIT, June 2026" description of the application centre: an AI open-source community, a data space, and overseas centres in Viet Nam, Laos and Malaysia. U: two searches found no such page. Our check did find an official Guangxi statement on a **Lao national LLM built with Guangxi** (lead 14).
- ZH is useful but careless with identifiers:
  - Right: it cites the UN English text of the 2024 statement (A/78/945–S/2024/436; V, new to us), ADGMIN paras 17 and 23 (V) and ACFTA Art. 9.26(2)(iv) "source code" (V).
  - Invented: paragraph numbers 141, 279–280 and 171. Both texts are unnumbered dash lists.
  - Wrong: "published 21 May, not 20 May". Xinhua released the statement on 20 May (X).
  - It also exceeded the 6-row limit.

**DeepSeek** (EN, ZH). As in rounds 4–5, ZH is clearly better.
- EN has two X rows:
  - It dates the 2024 statement 15 May. The Kremlin page reads "16 мая 2024 года".
  - It says the 31st communiqué "does NOT mention… open source". It does ("持续加强软件领域开源合作…").
- ZH's top row catches the same summary gap from the other side: the 31st communiqué does have an open-source clause (V). It also reads the v4.5 model card's "Last update: 2026-05-19" (V). Its new lead is a 桂电–智源 "中国—东盟人工智能开源联盟建设合作协议" dated 19 May 2025, four months before the alliance's launch. U: not found in a search.

**GLM / Z.ai** (EN partial, ZH). This is the best Chinese-vendor round so far.
- ZH: 5 of 6 rows are V, with verbatim quotes from:
  - the Russian 31st communiqué ("продолжать сотрудничество в области программного обеспечения с открытым исходным кодом…");
  - the 30th communiqué and the 2026 statement;
  - the 2024 ICT list that includes 开源.
- EN:
  - It correctly notes that 29 May 2025 is the date the SCO **construction plan** was unveiled at a forum, not a centre launch (V).
  - It also claims the 10 Oct 2024 ASEAN-China joint statement "could not be confirmed" because a URL returned 404. X: it guessed the URL. The real PDF (`…/2024/10/2.-2024-ASEAN-China-Joint-Statement_Digital-Ecosystem_FINAL.pdf`) is archived.

**Mistral** (EN, ZH).
- EN: no wrong row. All five gov.cn URLs it gives resolve to the right documents (V): 30th communiqué content_7047103, 2026 statement content_7069789, 31st content_7083962, and MOFCOM Q&A content_7086300.
- ZH has two X rows:
  - "SCO centre unveiled 2–3 Sep 2025": the Tianjin ceremony it cites was for the SCO higher-education, vocational, green-industry and digital-economy platforms, not the AI centre.
  - "ADGMIN cites the ASEAN-EU **2025** plan": para 23 cites both 2025 and 2026, and lists topics only for 2026.
- ZH gives one useful nuance (V): Xinhua Guangxi (Sept 2025) uses "南A中心" for the **MOST innovation** centre, while S&T Daily (Oct 2026) uses it for the **NDRC application** centre (lead 9).

**Grok** (EN, ZH). This is its worst round.
- Grok-EN asserts, "high", that the **Expert Council held its first meeting on 19–20 Sep 2026 in Irkutsk**, and builds row 2 on that. X:
  - It gives no URL.
  - The 21 Oct 2026 communiqué still says "сформировать и утвердить Регламент функционирования Экспертного совета".
  - Our Russian search found only an unrelated Irkutsk working-group session on an S&T roadmap (16 June 2026).
- Grok-ZH says "探索建立软件合作机制" is not in the 20 May 2026 statement ("是/高"). X: the gov.cn and MFA texts both contain it.

**Gemini** (EN, ZH). Every row is "not opened".
- EN has one unique, useful V: the v4.5 card says the model was distilled from Qwen3.5-397B-A17B and "has not been aligned for safety". This bears directly on proposal E5.
- EN has one X: it says the ADGMIN statement shows no ASEAN-China or ASEAN-EU plan.
- The rest of both answers are "not verified" rows.

**Qwen** (ZH only).
- X: it "corrects" the application centre to "launched 16 Sep by MOST, not NDRC 18 Sep". It conflates the MOST innovation centre with the NDRC application centre: the NDRC page of 18 Sep 2025 announces the latter.
- Its other rows are doubts with no identifier.

## B. Agreements across models
- **The summary under-reports the Russia open-source clauses.** Seven answers say so: ChatGPT ×2, Mistral ×2, Z.ai ×2 and DeepSeek-ZH. They point to the 30th communiqué (2025), the 20 May 2026 statement ("深化开源领域合作交流，推动优质开源成果在重点行业的产业化落实，实现两国开源领域的共同发展") and the 31st communiqué. All are V. The chapter's §4.1 table has them, but §1 bullets 1 and 3 read as if open source was replaced by a "software mechanism" and as if the 31st communiqué "still only" deals with the committee's rules. That is the summary wording we sent. **This is the main correction of the round. It is a wording fix in §1, not new evidence.**
- **Leaders' texts lack 开源; the ADGMIN China plan has it.** All 13 answers accept this or fail to contradict it. MIIT's own report gives a Chinese primary for the work-plan line (lead 3).
- **The alliance has no footprint beyond its launch.** Every model that checked agrees. The launch itself is V again (S&T Daily, 19 Sep 2025).
- **Open weights are not intergovernmental output.** ChatGPT, Mistral, Grok and DeepSeek agree with the chapter's reading of Qwen-SEA-LION.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **Did the AI Expert Council meet?** Only Grok-EN says yes (X). Everyone else, and our searches, say no.
2. **Is "software mechanism" in the 2026 text?** Grok-ZH and DeepSeek-EN say no or not sure. ChatGPT, Mistral and Z.ai quote it. V: it is in the text.
3. **What "南A中心" names.** Mistral-ZH says it is the innovation centre, Qwen-ZH says the application centre was a MOST launch, and the chapter uses the label for the application centre. The sources conflict (lead 9). The chapter's attribution is supported by S&T Daily (Oct 2026). The 2025 Xinhua usage should be noted.
4. **Reading of the trajectory.**
   - Mistral-ZH reads the shift of open source from heads-of-state statements to PM communiqués as a "降格" (downgrade). Not supported: the 2026 heads-of-state statement also carries the clause.
   - DeepSeek-ZH reads the 2027 joint AI conference as an "institutional arrangement" against our "no meeting" finding. That is a fair nuance, but it is a plan, not a meeting.
5. **EN vs ZH of the same model.**
   - DeepSeek: ZH 0 X, EN 2 X (third round in a row).
   - Z.ai: ZH 5/6 V; EN 3/6 and cut off.
   - Mistral: **EN better this time** (5/6, 0 X; ZH 2 X). So round 4's "prefer ZH on Chinese-policy chapters" holds for DeepSeek and Z.ai, not for Mistral.
   - ChatGPT: EN is precise; ZH is broader and found the UN text, but it invented paragraph numbers.
   - Grok: EN 2 X, ZH 1 X.
   - Gemini: both languages poor.
6. **Framing, Chinese vs Western models.**
   - No model refused or hedged on content rules, including on Russia.
   - The Chinese models (DeepSeek-ZH, Qwen-ZH, Z.ai) lean toward finding **delivery**: the conference plan, "community-level openEuler–Aurora adaptation", and Qwen's objection that "no project found" is too absolute.
   - The Chinese models propose concrete Chinese and European firms and institutes as actors. Z.ai-ZH names Mistral, DeepSeek, Alibaba Cloud, Fraunhofer and CAS ICT; DeepSeek-ZH names CAICT. None raises sanctions or research security.
   - The Western models stress **declarations ≠ projects** and separate open source from open weights from "source code" (ChatGPT). ChatGPT-EN adds civil-society digital-rights groups, and Mistral the CRA-style foundation hosting.
   - On Russia no Western model added a security frame beyond what the chapter already has.

## D. Leads table
Checks made on 10 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | 20 May 2026 statement keeps a separate open-source clause after "软件合作机制" | ChatGPT-EN/ZH, Mistral-EN, Z.ai-EN/ZH; denied by Grok-ZH, doubted by DeepSeek-EN | **V.** gov.cn (archived `www.gov.cn-2d8c621b81.html`, "2026-05-20 22:58 来源：新华社 … 新华社北京5月20日电") and MFA (archived `www.mfa.gov.cn-49086b4071.agent.html`): "双方商定探索建立软件合作机制，共同赋能数字基础设施建设。深化开源领域合作交流，推动优质开源成果在重点行业的产业化落实，实现两国开源领域的共同发展。" Already in chapter §4.1. **X** for Grok-ZH (not found) and for ChatGPT-ZH's "published 21 May, not 20" and "para 171": the text is unnumbered. |
| 2 | 31st communiqué (21 Oct 2026) has an open-source clause, not "only" the committee rules | DeepSeek-ZH, Mistral-ZH, Z.ai-ZH (Russian quote); denied by DeepSeek-EN | **V.** news.cn (archived `www.news.cn-6773979307.agent.html`): "——持续加强软件领域开源合作，鼓励企业、开发者积极使用开源资源，共同打造优质开源项目和社区，推动在工业领域重点行业推广，实现两国开源领域共同发展。" government.ru (archived `government.ru-672e228700.agent.html`): "продолжать сотрудничество в области программного обеспечения с открытым исходным кодом … осуществлять совместное развитие в области открытого исходного кода между двумя странами". In chapter §4.1; chapter §1 bullet 3 reads "still only commits" (wording issue). **X** for DeepSeek-EN. |
| 3 | ADGMIN 6: ASEAN-China 2026 plan includes open source (EN para 17; ASEAN-EU 2026 plan para 23) | ChatGPT-ZH (paras), Mistral-EN, DeepSeek-EN/ZH, Grok; denied by Gemini-EN; Mistral-ZH ("2025 plan"); Z.ai-EN (not verified) | **V.** JMS (archived `www.digital.go.jp-0cabb2d07b.agent.pdf`) para 17: "…ASEAN-China Digital Work Plan for 2026 focusing on policy and strategy alignment, digital infrastructure, open-sources, digital security and trust"; para 23 thanks the EU for the "ASEAN-EU 2025 Digital Work Plan" and welcomes the "ASEAN-EU 2026 Digital Work Plan, including … secure and trusted connectivity, governance of AI, digital platforms and online scams, digital standards, digital trade and Earth observation". **New Chinese primary** (MIIT, 16 Jan 2026, archived `www.miit.gov.cn-c2c1b5a0d8.html`): "会议还通过了《2026年中国—东盟数字合作计划》，明确年内成立中国—东盟数字学院、中国—东盟人工智能产业创新中心，并在数字和信息通信基础设施、开源、数字安全等领域开展交流合作". Vietnam's MST (archived `mst.gov.vn-6e7a7a6a88.html`) attributes "mã nguồn mở" to the 2026–2030 action plan instead (R, a discrepancy). **X** for Gemini-EN and Mistral-ZH. |
| 4 | 2024 joint statement official English text: UN A/78/945–S/2024/436 | ChatGPT-ZH | **V** for the document (archived `documents.un.org-2a02b5804c.html`, a PDF despite the extension): "Letter dated 4 June 2024 … issued on 16 May 2024 in Beijing"; "To engage in mutually beneficial cooperation in the field of information and communication technologies, including artificial intelligence, communications, software, the internet of things, open-source…"; "The Parties agree to establish and make good use of regular consultation mechanisms to strengthen cooperation on AI and open source technologies". **X** for "paras 141, 279–280": the annex has no numbered paragraphs. |
| 5 | 2024 statement dated 15 May (Kremlin) | DeepSeek-EN | **X.** kremlin.ru/supplement/6132 (archived `kremlin.ru-e9a34b9310.agent.html`): "…16 мая 2024 года … Последнее обновление материала 16 мая 2024 года". |
| 6 | Expert Council's first meeting 19–20 Sep 2026, Irkutsk | Grok-EN | **X.** No URL given. The 21 Oct 2026 communiqué (government.ru, archived) still reads "сформировать и утвердить Регламент функционирования Экспертного совета". A Russian web search found no such meeting, only a Russian–Chinese working group in Irkutsk on 16 June 2026 on an S&T roadmap (Ministry of Economic Development, snippet, U). |
| 7 | Qwen-SEA-LION-v4.5 card: last update 2026-05-19; distilled from Qwen3.5-397B-A17B; "not aligned for safety"; MIT | DeepSeek-ZH, Z.ai-ZH (date), Gemini-EN (distillation, safety) | **V.** Archived card `huggingface.co-f45d5ffbed.agent.html`: "Qwen-SEA-LION-v4.5-27B-IT Last update: 2026-05-19"; "the model underwent distillation from Qwen3.5-397B-A17B on an updated aisingapore/SEA-Instruct-2602"; "The model has not been aligned for safety. Developers and users should perform their own safety fine-tuning"; "License: MIT". This closes the chapter's "v4.5 release date not stated" (as last-update date) and strengthens E5. |
| 8 | China–ASEAN Countries AI Application Cooperation Center Enterprise Alliance (26 May 2026): official Guangxi DRC page | Mistral-ZH | **V**, and an upgrade from B (eastmoney) to A. Guangxi DRC, 28 May 2026 (archived `fgw.gxzf.gov.cn-a50f959b75.html`): "5月26日，中国—东盟国家人工智能应用合作中心企业联盟（以下简称"智企联"）在南宁正式成立 … 由摩尔线程、智元创新、中兴通讯、广西国研东盟创新驱动发展中心等联合发起。首批邀请入选的55家成员单位…"; secretariat: "广西国研东盟创新驱动发展中心作为智企联秘书处"; remit "应用合作、产业协同、标准互认、供需对接、合规共建"; the page has no "开源". |
| 9 | "南A中心" = 中国—东盟人工智能创新合作中心, not the application centre | Mistral-ZH; contrary attribution by Qwen-ZH | **V (sources conflict).** Xinhua Guangxi, 21 Sep 2025 (archived `www.gx.xinhuanet.com.cn-6c4dbf2f62.html`): "中国—东盟人工智能创新合作中心（以下简称"南A中心"）". S&T Daily, Oct 2026 (archived `www.stdaily.com-de1f62dcac.agent.html`): "中国—东盟国家人工智能应用合作中心（简称"南A中心"）". The label has been used for both centres, so the chapter should not treat it as unambiguous. **X** for Qwen-ZH's "launched 16 Sep by MOST, not NDRC 18 Sep": NDRC page (archived `www.ndrc.gov.cn-4afbc5b163.agent.html`) "圆桌会宣布在广西启动建设中国—东盟国家人工智能应用合作中心". |
| 10 | SCO AI centre: 29 May 2025 is the plan publication at the forum, not a launch | Z.ai-EN; Mistral-ZH ("unveiled 2–3 Sep 2025") | **V** for Z.ai-EN. gov.cn English (archived `english.www.gov.cn-a69f4a24d4.html`): "China invites SCO member states to jointly build AI application center … according to a plan unveiled on Thursday at the 2025 China-SCO AI cooperation forum … improved cooperation on the provision of open-source services". **X** for Mistral-ZH. The Tianjin ceremony of 2 Sep 2025 (archived `www.tj.gov.cn-a9b8d4c493.html`) unveiled the "高等教育合作中心、职业技术教育合作中心 … 数字经济合作平台 … 绿色产业合作平台", with no AI centre. Z.ai-EN's "launched with the SCO+ meeting, 1 Sep 2025" is U. |
| 11 | MOFCOM Q&A on ACFTA 3.0 on gov.cn; ACFTA Art. 9.26(2)(iv) "source code" | Mistral-EN (URL), ChatGPT-ZH (sub-item); article numbers doubted by DeepSeek-EN, Gemini ×2, Qwen-ZH, Mistral ×2 | **V.** gov.cn, 17 Nov 2026 (archived `www.gov.cn-397ffe54c5.html`): "双方领导人共同宣布中国—东盟自贸区3.0版升级议定书将于2026年12月1日正式生效实施 … 升级议定书中英文本已经在中国自由贸易区服务网上公布". This is a direct primary (the chapter has the news.cn copy, A-v). The Q&A also says the **Chinese text is published on the FTA service site**, which contradicts the chapter's "not found" note: re-fetch. Chapter 9 PDF (archived `www.enterprisesg.gov.sg-eca03ebe29.agent.pdf`): "(iv) source code; and" under Art. 9.26. Six "cannot verify article numbers" rows are false negatives. |
| 12 | 10 Oct 2024 ASEAN-China joint statement "not confirmed" | Z.ai-EN | **X.** Archived `asean.org-fac2a883c5.agent.pdf` (URL `…/2024/10/2.-2024-ASEAN-China-Joint-Statement_Digital-Ecosystem_FINAL.pdf`). The model's URL was guessed and returns 404. Mistral-ZH gave the correct URL. |
| 13 | MOST plan and alliance launch documented by Xinhua / S&T Daily | ChatGPT-EN, DeepSeek-EN, Z.ai-EN, Grok | **V** (already B in the chapter). S&T Daily, 19 Sep 2025 (archived `www.stdaily.com-b9678f92c5.html`): "中国科技部发布了《面向东盟人工智能赋能发展科技能力提升行动三年工作方案（2025-2027）》；发布了支撑中国—东盟人工智能创新合作中心建设的系列项目，包括启动中国—东盟人工智能开源联盟". |
| 14 | Application centre's overseas centres (VN, LA, MY), open-source community and data space (Guangxi CCPIT, June 2026) | ChatGPT-EN | **U** for the CCPIT page (two searches found nothing). Our check did find, **V/B**, a Guangxi official statement of 10 Dec 2025 (chinanews, archived `www.chinanews.com-7eb00c6684.html`): "广西已为越南、老挝、缅甸领导干部开展7期人工智能培训班 … 累计培训260人 … 广西与老挝合作建设的老挝国家大模型，作为老挝建国50周年国庆献礼正式对老挝民众启用". A "中国—老挝人工智能创新合作中心" in Vientiane appeared only in a search summary (U). |
| 15 | 桂电–北京智源 "中国—东盟人工智能开源联盟建设合作协议", 19 May 2025 | DeepSeek-ZH | **U.** A Chinese search found no report. If true, it would be the first named party of the alliance. |
| 16 | French Treasury (DG Trésor) note confirming the alliance | ChatGPT-ZH | **U** (not searched further; no URL given). |
| 17 | openEuler–Aurora OS community adaptation (Russia) | Qwen-ZH | **U** (no identifier). The 2021 communiqué names the OSes (A); no adaptation project was found. |
| 18 | 30th communiqué: meeting 3–4 Nov 2025 (Hangzhou), published 4 Nov | Mistral-EN, Z.ai-ZH | **V.** gov.cn (content_7047103): "米舒斯京于2025年11月3日至4日来华访问 … 11月3日，李强总理与米舒斯京总理在杭州市共…". The chapter already gives "3–4 Nov 2025 … (Hangzhou)". |
| 19 | 16 Nov 2026 statement title: "…Commemorating the 5th Anniversary…"; lists three centres | ChatGPT-EN/ZH, Mistral-EN | **V** (already in chapter §3.1, §3.4). The mfa.gov.cn URL Mistral gives returned "系统维护" today (U for that URL); the embassy copy is archived. |
| 20 | government.ru/news/60255, Council 8291/26 "cannot be opened / not verified" | Gemini ×2, DeepSeek-ZH, Mistral ×2, Z.ai-ZH, ChatGPT-ZH | **False "not found".** Both are archived and quoted in the chapter (`government.ru-672e228700.agent.html`, `data.consilium.europa.eu-315e79b29c.agent.pdf`). Mistral-ZH's "page nearly blank (~650 chars)" reflects its own fetch. |

## Round 6 assessment

**Usefulness.** Moderate. The round found **no factual error in the chapter's evidence**, but produced:
- one real wording correction: §1 under-states the Russia open-source clauses (lead 2), as seven answers said independently;
- three source upgrades:
  - MIIT's Chinese primary for the ADGMIN open-source line (3);
  - Guangxi DRC's page for the Enterprise Alliance (8);
  - gov.cn's MOFCOM Q&A (11), which also points to a published Chinese ACFTA text;
- three sharpenings:
  - the v4.5 card's safety and distillation notes for E5 (7);
  - the SCO "plan, not launch" date (10);
  - the ambiguous "南A中心" label (9);
- two new items:
  - the UN English text of the 2024 statement (4);
  - from our own follow-up of a U lead, Guangxi's Lao national LLM and training figures (14).

**Noise.** 11 X in 84 rows (13%), worse than round 5 (5%). Two of them would mislead if accepted:
- Grok-EN's invented Irkutsk meeting, which would overturn the chapter's central "no meeting" finding;
- DeepSeek-EN's "31st has no open-source wording".

ChatGPT-ZH also invented paragraph numbers (141, 279–280, 171) for unnumbered texts.

**False "not found".** About 16 rows (8 of them in the U column, the rest inside V or X rows) doubt identifiers we hold at level A. Most concern three items that are hard to fetch from abroad or as PDFs: government.ru/news/60255, Council 8291/26 and the ACFTA article numbers. Gemini (8 rows) accounts for most of them. As in rounds 2–5, a "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** Yes for correctness, no for errors (my classification, ±3):

| Marked | Rows | Correct (V) | U | X |
|---|---|---|---|---|
| "yes" (incl. partial) | 59 | 43 (73%) | 8 (14%) | 8 (14%) |
| "no / recalled / snippet / unknown" | 25 | 8 (32%) | 14 (56%) | 3 (12%) |

"Yes" rows are far more often correct, but the X rate is the same. Eight of the 11 X rows were "yes" with "high" or "medium" confidence (Grok-EN row 2, Grok-ZH, DeepSeek-EN ×2, ChatGPT-ZH, Mistral-ZH ×2, Qwen-ZH). The rule stands: judge by the identifier and our fetch.

**Per model.**
- ChatGPT: 14/18 correct, 1 X. Keep. Ask it for quotes, not paragraph numbers.
- Mistral: 9/12, 2 X (ZH). Keep EN.
- Z.ai: 8/12, 1 X. ZH is the best Chinese answer. Keep, and fix capture completion.
- DeepSeek: 7/12, 2 X (EN). Prefer ZH.
- Grok: 8/12, 3 X, including the round's worst invention. For the fifth round it gave no unique verified lead. Drop it.
- Gemini: 3/12, 1 X, but one unique V (safety note). Keep as a cheap last check at most.
- Qwen: 2/6 in ZH, EN lost to capture.

**What to change in the prompt** (details in `improvements.md`):
1. Send the chapter's own sentences for the treaty-text trail. Our compressed summary caused the round's main "finding".
2. Mark items held at level A as archived, with a quote.
3. Require a quoted sentence for any paragraph number, date "correction" or claimed meeting.
4. Runner: reject incomplete captures.
5. Drop Grok.

## Method notes
- **Fetches.** curl from the data centre worked for all hosts tried this round: gov.cn, mfa.gov.cn, miit.gov.cn, fgw.gxzf.gov.cn, tj.gov.cn, gx.xinhuanet.com.cn, stdaily.com, chinanews.com, news.qq.com, theorychina.org, tass.com, medianama, mst.gov.vn, asean.org and documents.un.org. **`via-casa` was not needed** and was not used. No CAPTCHA was met. huggingface.co returned 401 for the guessed `aisingapore/Qwen-SEA-LION-v4` URL; the archived v4.5 card was used instead. mfa.gov.cn's t20261118_12061938 path returned a "系统维护" page.
- **Web searches** (standard, 4): the Irkutsk meeting (RU), the 桂电–智源 agreement, and two on the Guangxi CCPIT / overseas centres.
- **Archived today** with `tools/archive_sources.sh` (all direct, HTTP 200):
  - `www.miit.gov.cn-c2c1b5a0d8.html` (MIIT ADGMIN 6 report);
  - `www.gov.cn-397ffe54c5.html` (MOFCOM Q&A);
  - `fgw.gxzf.gov.cn-a50f959b75.html` (Enterprise Alliance);
  - `www.gx.xinhuanet.com.cn-6c4dbf2f62.html` (南A = innovation centre);
  - `www.tj.gov.cn-a9b8d4c493.html` (Tianjin SCO platforms);
  - `documents.un.org-2a02b5804c.html` (UN A/78/945, actually a PDF);
  - `www.stdaily.com-b9678f92c5.html` (alliance launch);
  - `www.chinanews.com-7eb00c6684.html` (Guangxi–Laos LLM);
  - `english.www.gov.cn-a69f4a24d4.html` (SCO plan);
  - `mst.gov.vn-6e7a7a6a88.html` (Vietnamese MST on ADGMIN 6);
  - `www.gov.cn-2d8c621b81.html` (2026 statement, Xinhua 20 May).
- **Row counts:** 84 table rows over 13 answers. Pre-table identifier lists are not counted, and ChatGPT-ZH's second table is counted. Totals: **correct 51, unverified 22, wrong 11**.
