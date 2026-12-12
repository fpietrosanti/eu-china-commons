# Synthesis: LLM panel round 8 on FUNDING-COMPARISON (12 Dec 2026)

Everything here is level D: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V below were checked by us, on 12 Dec 2026, against a page we fetched or an archived copy.

- **Prompt:** `protocols/llm-panel/funding-comparison-{en,zh}.txt` (prompt v3). It sends a 9-bullet summary of `docs/FUNDING-COMPARISON.md` and asks for a ranked table of at most 6 rows. The columns are: what is wrong, missing or disputed; the identifier; "I opened the page: yes/no"; and confidence. Wrong identifiers are to be listed first. A two-sentence mission question follows.
- **Chapter:** `docs/FUNDING-COMPARISON.md` (generated 7 Dec 2026), with its data files `data/funding/{cn,eu}.json`.
- **Answers:** `reviews/llm-panel/2026-12-12-funding-comparison/` (11 files, 10 with a table).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim (this includes the models' own "cannot verify" rows).
- **X**: the model's claim is wrong or invented (reason given).

**Pages archived this round** with `tools/archive_sources.sh`, all fetched directly with HTTP 200:
- `www.yicai.com-ca5dfed5c3.html` (Yicai, 17 Mar 2025, East Lake measures);
- `cordis.europa.eu-3f86b7a09d.html` (NGI0 Commons Fund 101135429);
- `blog.documentfoundation.org-fce2a1f5bc.html` (TDF 2025 financials);
- `data-api.ecb.europa.eu-718d85d20a.html` (ECB EXR/A.CNY.EUR.SP00.A, CSV).

**Archived copies re-read:**
- OpenAtom 2025 audit `file.oafimg.cn-c098e2ca35.agent.pdf`;
- 2025 special report `file.oafimg.cn-2461bb4e6b.pdf`;
- Cour des comptes `www.vie-publique.fr-7cab4a281e.agent.pdf`;
- Beijing guide `jxj.beijing.gov.cn-3a64630cf6.agent.txt`;
- Wuhan notice `jxj.wuhan.gov.cn-wuhan2024oss.html`;
- Guangdong notice `gdii.gd.gov.cn-dda27a5d02.html` and its xlsx attachments;
- Eclipse 2026 annual report `www.eclipse.org-e4bae0e823.agent.html`.

We did not need the residential tunnel: every Chinese page we needed was already archived, or was open from the data centre (yicai.com, jxj.wuhan.gov.cn).

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes (6 rows) | yes (6 rows) | complete; EN lists 5 corrections before the table |
| GLM (Z.ai) | yes (6 rows) | yes (6 rows) | complete, with web browsing ("Explored 9 files, 8 Searches"); back after "box nobox" in rounds 5 and 7 |
| Qwen | yes (6 rows) | yes (6 rows) | complete; **first round since round 2 with two usable Qwen captures** |
| Gemini | yes (6 rows) | yes (6 rows) | both answers say it could not open pages ("only inspect search snippets"); every row is "no" |
| Grok | yes (6 rows) | yes (6 rows) | complete |
| Mistral | **none** | **none** | EN: runner log "mistral en box nobox". ZH: the capture is only the prompt plus "You've used your messages for now. More messages unlock on Sunday at 11:00 PM (in 2 days)" (quota). |
| DeepSeek | **none** | **none** | runner log "deepseek en/zh toggle Search nolabel / box nobox": the web-search toggle label and the input box were not found (probably a UI change or logout) |
| Kimi | – | – | not attempted (free credits used up) |

10 of 14 runs gave a table: **60 table rows**. Two Chinese vendors answered in both languages (Qwen, GLM). DeepSeek, which was the only usable Chinese vendor in round 7, was missing. The round-7 proposal for a blocking pre-flight was again not applied: Mistral-ZH was saved as an answer although it held only a quota banner.

## A. Per model

**ChatGPT.** EN: 4 V, 1 U, 1 X. ZH: 4 V, 2 X. Once again the most useful model.
- **EN** gives the round's best new item: the 2025 OpenAtom audit lists government subsidies of ¥4,882,853.23, including "开放原子开源大赛-汽车软件开源赛补助款 3,000,000.00" (V). The chapter has a subsidy record only for 2023.
- **EN** also says the OpenAtom filings show donations from "domestic legal entities or organisations", not necessarily private companies (V). Our check of the donor table makes the point stronger (lead 3).
- **EN** repeats DARE's €102.26M (V, already queued in round 7). It notes that the 2026 Guangdong euros use the 2025 rate (V; the chapter marks this with "*").
- **EN error:** it says the Cour des comptes report "does not support" four fifths to Microsoft and that it "could not verify €61M". The report's summary says exactly "61 M€ … (dont les quatre cinquièmes en faveur de Microsoft …)". Its nuance from the body, "Microsoft ou assimilés (Bleu)", is right (V), so the row is mixed and counted X.
- **ZH** confirms the 2025 donation figure to the yuan, the audit numbers, the German budget lines and the "Germany + France only" scope (V).
- **ZH errors:**
  - It says the Beijing page "cannot confirm 50% / ¥1M". The archived page contains "对人工智能开源创新项目的企业，按照不超过补贴期内算力合同额50%予以补贴，最高不超过100万元" (X). Its remark that the page shows "发文字号 〔〕号" is right.
  - It says Yicai "does not prove ¥30M is a single-project cap". Yicai reads "单个项目最高不超过 3000万 元" (X).
  - The same Wuhan row, however, lists the ¥10M platform cap, which the chapter lacks (V; lead 1).

**GLM (Z.ai).** EN: 2 V, 1 U, 3 X. ZH: 4 V, 1 U, 1 X. ZH is clearly better.
- **EN** is right that 武推新工〔2024〕02号 is the implementation plan, not the award list (V, lead 4).
- **EN errors:**
  - Eclipse 2025 "€15.4M does not appear in any source; €14.7M projected". It read the 2025 report. The 2026 annual report reads "Total revenues 15.4 13.5 11.3" (X).
  - The Guangdong ¥8.0M "may be a cap counted as a disbursement". The attachment lists it as an allocation to "广州智算开源融合赋能中心" (X).
  - The Wuhan ¥6.0M "cannot be reconciled" (X). The pre-allocation notice already in cn.json gives 10 × ¥300k + ¥3.0M deepin community grant. Its 公示 URL `…/202412/t20241206_2494363.html` returns HTTP 404.
  - TDF €2.2M "could not be verified": a false "not found". TDF's own blog has €2,175,997.
- **ZH** adds a precise point on Beijing (V, lead 5): the ¥1M/50% voucher is only the AI open-source category, while the same direction gives ¥30M (50%) to AI 新型研发机构 and ¥5M (20%) to 揭榜挂帅 firms. It also repeats the DARE and OpenEuroLLM totals (V).
- **ZH error:** an ECB 2024 rate of 7.7893 taken from clal.it. The ECB API gives 7.787469921875 (X).

**Qwen.** EN: 2 V, 1 U, 3 X. ZH: 1 V, 3 U, 2 X. Both captures worked for once, but the content is weak.
- **EN errors:**
  - France "plus de la moitié", not four fifths. That phrase is the heading for all office-tool spending (licences, services and salaries), not for licences (X).
  - DARE "€240 million". That is total cost with state co-funding; the EU contribution is €102.26M (X).
  - "2024/2025 OpenAtom URLs suspect, official page lists only to 2023". Both PDFs are archived and match (X).
- **EN, right:** the Guangdong and Shenzhen instruments are broader than open source (V against our records; the chapter already selects rows and marks Shenzhen "partial").
- **ZH:** right that 粤财工〔2024〕17 is a general fund-management rule (V, lead 7).
- **ZH errors:**
  - The ¥20.7M subsidy "is 2024, in the 上年累计 column of the 2025 audit". That column reads "政府补助 收入 0.00 0.00 0.00" (X).
  - ECB 2025 "8.1180" instead of 8.1185. The API gives 8.1185043137255 (X).

**Gemini.** EN: 6 U. ZH: 2 V, 4 U. Both answers say plainly that they could not open live pages. EN is six "cannot verify from snippets" rows, so it carries no information. ZH's two V rows (2026 rate missing; "¥600M raised" ≠ audited donations) duplicate ChatGPT and round 7. Its mission line is the only one to name KAIYUANSHE.

**Grok.** EN: 1 V, 3 U, 2 X. ZH: 2 V, 3 U, 1 X.
- **EN errors:**
  - It says NGI0 is "€23.73M, not €27.5M". €23,734,406 is the coordinator NLnet's share. CORDIS gives the project "€ 27 499 305,50" (X; lead 11 keeps the useful by-product).
  - Wuhan "≈¥10.4M overstated vs ¥300k per project". It merges two records and ignores the ¥3M deepin grant (X).
- **ZH error:** it says the Guangdong URL is "post_4858030". The archived post_4858029 is the notice (X).
- The ZenDiS doubts (EN and ZH) are U.
- **Ninth round without a unique verified lead.**

**Mistral, DeepSeek:** no answer (see §0).

## B. Agreements across models
- **DARE's €120M is not the EU grant:** ChatGPT-EN, Z.ai-EN, Z.ai-ZH, and in substance Grok-ZH and Qwen-EN (both with the wrong €240M). This is V and already queued in round 7 (CORDIS: €102,262,283.43; 1 Mar 2025–29 Feb 2028). Five answers spent a row on an item the summary had not been updated for. Our summary still said "DARE SGA1 €120.0M (2025-2027)".
- **The Guangdong 2026 allocations need care:** six answers (ChatGPT-EN, Z.ai ×2, Qwen ×2, Grok ×2, Gemini-ZH). What is right: the amounts sit in attachments, the framework 粤财工〔2024〕17 is a general fund rule, and 2026 uses the 2025 rate. Two answers wrongly suspected a cap or a wrong URL. Our A record from the attachments stands.
- **The OpenAtom "private corporate" label is too strong:** ChatGPT-EN and ChatGPT-ZH, with Gemini-ZH on "funds raised" vs donations. V (lead 3).
- **Confirmations:** several models confirm NGI0 €27.5M, the KDE figures, STF 11.5/17/19, the Bundestag lines and Xinhua's ¥600M, and none disputes the "never sum caps" rule.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **France.** Summary: €61M, four fifths Microsoft (A).
   - ChatGPT-EN: "80% Microsoft or assimilés (Bleu)". Right that the body says so, wrong that the summary is unsupported.
   - Qwen-EN: "plus de la moitié" (X).
   - ChatGPT-ZH and Z.ai-EN: correct as written.

   The report contains both formulations, on different pages and with different denominators. Gemini-EN could not check.
2. **ECB rates.** Z.ai-ZH (7.7893) and Qwen-ZH (8.1180) "corrected" correct rates using secondary sites. ChatGPT-EN and Gemini-ZH raised the real issue, that there is no 2026 rate. Z.ai-EN confirmed both rates.
3. **Wuhan.**
   - Z.ai-EN: right on the document's role, wrong on the amount.
   - Grok-EN: wrong on the amount.
   - ChatGPT-ZH: wrong on "not a single-project cap", but found the missing ¥10M platform cap.

   None of them noticed what the Yicai text shows: the ¥30M is for native apps on an open-source OS, including closed-source components (lead 1).
4. **EN vs ZH of the same model.**
   - ChatGPT: equal V (4/4), ZH 2 X against EN 1 X.
   - Z.ai: ZH much better (4 V, 1 X vs 2 V, 3 X).
   - Qwen: EN slightly better.
   - Grok: ZH less wrong.
   - Gemini: ZH has a little content, EN none.

   As in rounds 6–7, there is no stable "prefer ZH" rule.
5. **Framing, Chinese vs Western models.** No refusals or content-rule hedges.
   - The Chinese-vendor models (Qwen, GLM) frame the asymmetry as two **complementary** systems: "EU decentralised project grants vs China ecosystem-directed subsidies" (Qwen-EN). Qwen-ZH proposes "互补性投入" with **OpenHarmony** listed as shared base infrastructure next to RISC-V.
   - GLM is the most concrete. Z.ai-ZH proposes a "栈无关、注册地无关的联合基金" and includes the Shanghai, Shenzhen and Wuhan 经信局. Z.ai-EN calls the asymmetry "partly artefactual" but takes OpenAtom's money as "private donations" without question.
   - ChatGPT (both languages) also says "complementary", and it alone questions the "private" label.
   - Grok and Gemini add a constraint frame: "avoids sovereignty-conditioned funding", "mutual auditability" (Grok), and "rather than state grant programmes tied to domestic registration" (Gemini).
   - Recorded as perspectives, not adopted.

## D. Leads table
Checks made on 12 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | Wuhan East Lake ¥30M is the cap for "major native-app projects" on open-source systems (≤3 a year, 50% of R&D), which can include closed-source components, so it is not an open-source-project cap. A ¥10M cap for open-source service platforms is missing from §1c. | ChatGPT-ZH (¥10M platform cap; its "not a single-project cap" claim is X) | **V** (Yicai, 17 Mar 2025, archived `www.yicai.com-ca5dfed5c3.html`, B): "鼓励企业开发基于开源系统的原生应用软件与工具软件（三方引擎、闭源库等）… 每年遴选不超过3个具有行业影响力的重大原生应用开发项目，按企业研发费用投入的50%进行支持，单个项目最高不超过 3000万 元"; "搭建开源创新中心、开源社区、开源开发测试、开源代码托管等开源服务平台，对经过备案的平台，按项目建设费用的30%给予支持，单个平台支持金额不超过 1000万 元". Also MAU awards "最高 500万元…20万元". cn.json marks the ¥30M record `oss_share: exclusive`, which this text does not support. |
| 2 | OpenAtom 2025 government subsidy ¥4,882,853.23 (incl. ¥3M for the automotive-software open-source contest); 2024 was zero | ChatGPT-EN, ChatGPT-ZH (total) | **V** (archived `file.oafimg.cn-c098e2ca35.agent.pdf`, note 15): "政府补助 收入 0.00 0.00 0.00 [上年累计] 0.00 4,882,853.23 4,882,853.23 [本年累计]"; "生态大会补助 1,882,853.23"; "开放原子开源大赛-汽车软件开源赛补助款 3,000,000.00". ≈€601k at 8.1185. The granting body is not named, the same reason the 2023 record is `summable:false`. The queue already has a follow-up "add cn-openatom-gov-subsidy-2025". |
| 3 | OpenAtom donations are not all private corporate money | ChatGPT-EN, ChatGPT-ZH | **V** for the classification. The 2025 audit reads "来自境内法人或者其他组织的捐赠 … 128,840,000.00". The 2025 special report donor table (archived `file.oafimg.cn-2461bb4e6b.pdf`) lists "中国南方电网有限责任公司 … 5,000,000.00", "浦江县城市建设投资集团有限公司 3,000,000.00" and "温州臻龙建设投资集团有限公司 3,000,000.00", plus a foundation, "北京臻益科技基金会 3,500,000.00", and two anonymous firms (A/B 公司, ¥3M each). By name, at least ¥11M (≈8.5%) comes from state-owned or local-government investment companies [I: ownership inferred from names, not stated in the filing]. |
| 4 | 武推新工〔2024〕02号 is the implementation plan, not the award list | Z.ai-EN | **V** (archived `jxj.wuhan.gov.cn-wuhan2024oss.html`, "发布日期：2025-02-11"): "根据《市推进新型工业化领导小组办公室印发关于促进武汉市开源体系建设的实施方案的通知》（武推新工〔2024〕02号）… 现将2024年武汉市优秀开源软件项目和开源社区名单予以公示". The chapter's record label "(award list, 武推新工〔2024〕02号)" is a mislabel. **X** for Z.ai-EN's URL `…/202412/t20241206_2494363.html` (HTTP 404 on 12 Dec 2026) and for "¥6.0M cannot be reconciled" (cn.json pre-allocation rows 41–51: 10 × ¥300k + ¥3.0M, A). **U** for 武政规〔2024〕13号: raised by ChatGPT-EN in round 7 and Z.ai-EN here, but WebSearch (zh) found 武政规〔2024〕1–5号 and no 13号. |
| 5 | Beijing 算力券: ¥1M/50% is only the AI open-source category; the same direction gives ¥30M and ¥5M to non-OSS categories; the guide expired on 1 Jul 2026 and has no document number | Z.ai-ZH; ChatGPT-ZH (number) | **V** (archived `jxj.beijing.gov.cn-3a64630cf6.agent.txt`): "[发文字号] 〔〕 号 [失效日期] 2026-07-01"; "重点支持在京注册的新型研发机构…对北京市人工智能领域的新型研发机构…最高不超过3000万元；对入围工业和信息化部创新任务"揭榜挂帅"名单的企业…20%…最高不超过500万元。对人工智能开源创新项目的企业…50%…最高不超过100万元". **X** for ChatGPT-ZH's "page cannot confirm 50%/¥1M". |
| 6 | Cour des comptes: "four fifths to Microsoft" vs "80% Microsoft or similar (Bleu)" | ChatGPT-EN; Qwen-EN ("plus de la moitié") | **V for both formulations.** Archived `www.vie-publique.fr-7cab4a281e.agent.pdf`, synthesis: "En 2025, 61 M€ étaient consacrés aux licences logicielles bureautique et collaborative (dont les quatre cinquièmes en faveur de Microsoft…), 26 M€ à l'achat de prestations et 13 M€ à la masse salariale". Body: "80 % des achats de licences ont concerné des produits Microsoft ou assimilés (Bleu)"; "les achats de licences réalisés en 2025 intègrent 1,3 M€ pour Bleu". The summary is correct. **X** for Qwen-EN: "plus de la moitié" is the heading for all office-tool spending (licences, services and salaries). |
| 7 | 粤财工〔2024〕17 is a general fund-management rule, not an open-source framework | Qwen-ZH; Qwen-EN, Z.ai-ZH (notice broader than OSS) | **V** (archived `gdii.gd.gov.cn-dda27a5d02.html`): "根据《广东省工业和信息化厅经管省级财政专项资金管理办法（2024年修订）的通知》（粤财工〔2024〕17）等有关规定". The three open-source rows were selected by us from the attachments (A); no change to amounts. |
| 8 | 2026 records are converted at the 2025 rate; no 2026 ECB annual average yet | ChatGPT-EN, Gemini-ZH | **V** (ECB API, archived `data-api.ecb.europa.eu-718d85d20a.html`: "2023,7.6600223529412 … 2024,7.787469921875 … 2025,8.1185043137255"; no 2026 row). The chapter marks this with "*" ("latest available ECB rate used"), but the Method line lists rates only to 2025 and our prompt dropped the asterisk. ChatGPT-EN's "7.8356" (a trailing 12-month figure, as it noted itself) is U. |
| 9 | ECB 2024 "7.7893" / 2025 "8.1180" | Z.ai-ZH, Qwen-ZH | **X** (same ECB file: 7.7875 and 8.1185). |
| 10 | Eclipse 2025 "€15.4M not in any source; €14.7M projected" | Z.ai-EN | **X.** Archived 2026 annual report `www.eclipse.org-e4bae0e823.agent.html`: "Revenue and expenses (millions of Euro) 2025 2024 2023 Total revenues 15.4 13.5 11.3". The chapter's link is the generic `annual_report.php`; citing `/annual-reports/2026/` would avoid this confusion. |
| 11 | NGI0 Commons Fund "€23.73M, not €27.5M" | Grok-EN | **X** as a correction. CORDIS (archived `cordis.europa.eu-3f86b7a09d.html`): "Start date 1 January 2024 End date 30 June 2027 … € 27 499 305,50"; "€ 23 734 406,00" is the coordinator NLnet's (Amsterdam) share, ≈86%, among 12 participants. Useful context: most of the envelope passes through one cascade funder. |
| 12 | TDF €2.2M (2025) "cannot be verified" | Z.ai-EN | **False "not found".** TDF blog, 13 Jul 2026 (archived `blog.documentfoundation.org-fce2a1f5bc.html`): "Total income for 2025 reached € 2,175,997, a substantial increase on the € 1,387,589 recorded in 2024". The record could be raised from B to A: it is the foundation's own report. |
| 13 | FreeBSD €464,160 "not on the STA page" | Z.ai-EN | **V, no change.** The chapter already says so and cites the FreeBSD Foundation (B). Our summary compressed the two sources into one URL. |
| 14 | Guangdong ¥8.0M "may be a cap counted as disbursement"; URL "post_4858030" | Z.ai-EN; Grok-ZH | **X.** Archived xlsx attachment row "广州智算开源融合赋能中心" (cn.json: ¥8M to 广州数据集团, A); archived notice is post_4858029. |
| 15 | OpenAtom ¥20.7M subsidy is 2024, not 2023 | Qwen-ZH | **X** (lead 2: 上年累计 column 0.00). |
| 16 | DARE "€240M" | Qwen-EN, Grok-ZH | **X** as the EU figure (€239,995,859.50 is total cost; EU €102,262,283.43; already queued). |
| 17 | OpenAtom 2024/2025 PDFs "suspect"; Xinhua "cannot fetch" | Qwen-EN, Qwen-ZH, Z.ai-ZH | **X / false "not found"** (all archived, A/C). |
| 18 | Wuhan "≈¥10.4M overstated vs ¥300k per project" | Grok-EN | **X** (two different records, ¥6.0M municipal + ¥4.4M East Lake; the municipal one includes a ¥3.0M community grant). |
| 19 | ZenDiS €19M (2024) is not a stable or disbursed open-source budget; 2023 residual of €34M unpaid | Grok-EN, Grok-ZH | **U.** The chapter already labels it "budgeted" (B, netzpolitik: "das Budget für 2024 beläuft sich auf gut 19 Millionen Euro") and notes the €34M. No new source given. |
| 20 | 深府办规〔2026〕1号 is a broad equipment-renewal measure | Qwen-EN | **V against our record** (already "partial"); no change. |
| 21 | Six Gemini-EN rows, Gemini-ZH rows 3–5, Grok-EN row 3, Qwen-ZH row 4: "cannot verify" | Gemini ×2, Grok-EN, Qwen-ZH | **U / false "not found"**: all are items archived at A or B. |

## Round 8 assessment

**Usefulness.** Moderate. No headline figure in the chapter is wrong, but the round found five verified changes to labels or scope, all in the Chinese column:
- the largest Chinese "open-source" cap (Wuhan ¥30M) is a native-app cap that admits closed-source components, and a ¥10M open-source platform cap is missing (lead 1);
- OpenAtom received ¥4.88M of government subsidies in 2025 and none in 2024 (lead 2);
- about 8.5% of OpenAtom's "private corporate" donations by name come from state-owned or local-government investment companies (lead 3);
- the Wuhan award-list identifier is the basis plan, not the list (lead 4);
- the Beijing voucher's ¥1M is the smallest of three tiers, and the guide expired on 1 Jul 2026 (lead 5).

ChatGPT gave 2 of these, ChatGPT-ZH 1 (partly), Z.ai 2. Leads 1 and 3 came out of our own checks of a model's pointer, not out of the model's claim.

**Noise.** 15 X in 60 rows (25%), the worst rate since round 3. A further 23 U rows, of which about 15 are false "cannot verify" on archived items. Two kinds of X dominate:
1. "Corrections" of exact figures taken from secondary or out-of-date sources: ECB rates from clal.it, Eclipse from the 2025 report, NGI0 using the coordinator's share, DARE using total cost.
2. Over-reading a page: Qwen's "plus de la moitié" and "2024 subsidy"; ChatGPT-ZH's "page cannot confirm".

**False "not found".** About 15 rows: Gemini-EN ×6, Gemini-ZH ×3, Grok-EN, Qwen-ZH ×2, Z.ai-ZH (OpenAtom PDFs), Z.ai-EN (TDF), ChatGPT-EN (€61M, in prose). As in rounds 2–7, a "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** No, in the bad direction. This is my classification:

| Marked | Rows | V | U | X |
|---|---|---|---|---|
| "yes" | 42 | 20 (48%) | 7 (17%) | 15 (36%) |
| "no / partial" | 18 | 2 (11%) | 16 (89%) | 0 |

All 15 X rows were "yes", 12 of them with "high" or "medium-high" confidence. "No" rows were honest and almost empty. This is the third round running in which "yes" rows carry all the errors.

**Per model.**
- ChatGPT: 8 V, 3 X / 12. Keep both languages.
- Z.ai: 6 V, 4 X / 12. Keep ZH; treat EN corrections as suspected.
- Qwen: 3 V, 5 X / 12. Its captures now work, but most corrections are wrong.
- Grok: 3 V, 3 X, no unique lead. Drop, as proposed in rounds 3–7.
- Gemini: 2 V / 12, none unique. Pointer only.
- DeepSeek and Mistral: none (UI or quota).

**What to change in the prompt and the method** (details in `improvements.md`):
1. Regenerate the summary from the chapter plus the open review-queue items. Five answers spent a row on DARE, which round 7 had already settled.
2. Require a quote and the source's own date or edition for any "correct is <number>".
3. For each Chinese cap, send the clause text (beneficiary, open-source condition) and ask whether it is open-source-specific.
4. Label donor and funder ownership (private, SOE, local-government platform) in private-money comparisons.
5. Make the runner pre-flight blocking and fix DeepSeek's search toggle.
