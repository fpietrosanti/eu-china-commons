# Synthesis: LLM panel round 7 on FUNDING-CHAPTER (11 Dec 2026)

Level D throughout: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V below were checked by us, on 11 Dec 2026, against a page we fetched or an archived copy.
Prompt: `protocols/llm-panel/funding-chapter-{en,zh}.txt` (prompt v3). It sends a 9-bullet summary of `docs/FUNDING-CHAPTER.md` and asks for a ranked table of at most 6 rows with these columns: what is wrong, missing or disputed; the identifier; "I opened the page: yes/no"; and confidence. Wrong identifiers are to be listed first. A two-sentence mission question follows.
Chapter: `docs/FUNDING-CHAPTER.md` (v1.0 plus the 7 Dec 2026 review-queue changes). Answers: `reviews/llm-panel/2026-12-11-funding-chapter/` (8 files, 6 with a table).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim.
- **X**: the model's claim is wrong or invented (reason given).

Archive file names are in `sources/archive/` (see `index.tsv`). Pages archived in this round: `cordis.europa.eu-1c191fab02.html`, `eurohpc-ju.europa.eu-d213c4a7c4.html`, `gdii.gd.gov.cn-94df810ac9.html`, `www.beijing.gov.cn-470d0dfc3d.html`, `www.sohu.com-313710879c.html`, `digital-strategy.ec.europa.eu-6001d888d2.html`. The desktop c114 copy (`www.c114.com.cn/4app/3542/a1321818.html`) returned 200 to our curl but the archive script fell back to the relay, which failed (HTTP 422). The mobile copy of the same article is already archived (`m.c114.com.cn-2ecbd7ab3a.agent.html`).

The residential tunnel (`via-casa`) was **down** during the checks ("tunnel SPENTO: il PC di casa non e' collegato"). Following the rule, we stopped using it. So `open.beijing.gov.cn` (unreachable from the data centre) was not fetched, and the document number of the 2026 Beijing E-Town measures stays U.

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes (6 rows) | yes (6 rows) | complete; both list corrections before the table, as asked |
| DeepSeek | yes (6 rows) | yes (6 rows) | complete; web search on (27 / 22 pages) |
| Grok | yes (6 rows) | **none** | ZH capture is only "Free tier limit reached. Try again later or upgrade…" (quota) |
| Qwen | yes (4 rows) | **none** | ZH capture is "有误/待核实：OpenAtom +157": the runner saved a collapsed or unfinished answer. This is Qwen's fifth capture failure in seven rounds. |
| GLM (Z.ai) | **none** | **none** | runner log: "zai en/zh box nobox" (input box not found; probably logged out or a UI change) |
| Mistral | **none** | **none** | "mistral en/zh box nobox" |
| Gemini | **none** | **none** | "gemini en/zh box nobox" |
| Kimi | – | – | Not attempted (free credits used up). |

Only 6 of 14 runs produced a table, giving **34 table rows**. Two vendors are Chinese, but only DeepSeek gave usable answers (Qwen-EN's four rows were all wrong). The "box nobox" failure of round 5 has returned for the same three models, so the round-5 pre-flight proposal either was not run or did not stop the round. The Chinese-vs-Western comparison rests on DeepSeek alone this round.

## A. Per model

**ChatGPT** (EN 6 rows, ZH 6 rows). This is the best answer of the round in both languages, and ZH is the richer one.
- **EN**:
  - Right: the annual "EU" series is a German budget series, not EU-level money (V against our own records).
  - Right: DARE's €120M is a ceiling, and the signed SGA1 EU contribution on CORDIS is €102,262,283.43 (V).
  - Right: it gives the 2025 audit numbers CAC京审字[2026]0056号 and CAC京专字[2026]0014号, which the chapter lacks (V).
  - Its "TRISTAN + ISOLDE ≈ €27M" for Chips JU and "武政规〔2024〕13号, ¥3M" for Wuhan are U.
  - It says the ¥30M Wuhan cap "relates to establishing an open-source service platform". Our B record (yicai) says "major open-source native apps", so that is U at best.
  - Row 6 is a false "not found": it could not open the Shantou PDF, the Beijing DOCX or c114. All three are archived.
- **ZH**: all six rows check out. It adds four items:
  - 麒麟软件 ¥8M in the 2025 donor table (V);
  - openEuler 2025 project spending ¥14,451,242.81 (V);
  - Xinhua's "¥600M+" dated 25 Jun 2026 (V);
  - OpenEuroLLM's total €37.4M (V).

  It also names the 2 Nov 2026 Beijing E-Town measures as "京技管发〔2026〕16号". The content is V (relay), the number is U.
- ZH errors, all in the text before the table:
  - It claims the DOCX URL "could not be opened" (false "not found"; it is archived).
  - It says the c114 article is at a1321818 "not the mobile address". X: both URLs carry the same article.
  - It "corrects" DARE to EuroHPC rather than Chips JU. Our summary never attributed DARE to Chips JU (a misreading).

**DeepSeek** (EN, ZH). Unlike rounds 4–6, **EN is clearly better**.
- **EN**: 5 of 6 rows are correct.
  - Its top row is right in substance (V): the April 2026 DOCX is a call guide (办事指南), and the measures were reissued on **2 Nov 2026**.
  - But it says the April notice "does not contain the substantive reward clauses". It does: "对将优质开源软件项目捐赠给国家级开源组织并被接收的，给予最高300万元一次性奖励".
  - It adds the Guangdong qualifiers: the Jul 2024–Jun 2025 cost period and the third-party audit (V, already in the chapter).
  - Row 6 is a false "not found" on the OpenAtom PDFs.
- **ZH**: 1 of 6 rows correct, 1 X, 4 U.
  - X: it states that the Guangdong notice is "实为粤工信规字〔2025〕6号" and that "最多5个项目" is not in the official text. Both parts are wrong.
    - 32号 exists (archived Shantou PDF header: "粤工信信软函〔2025〕32 号").
    - 32号 says "支持项目数量不超过 5 个".
    - 6号 is the parent rule it implements. The reference to the parent rule is still a useful lead (V; lead 6).
  - The other rows are "cannot verify" on items we hold at A: NLnet, report 3054, the OpenAtom filings.

**Grok** (EN only, 6 rows).
- 3 rows simply confirm the summary.
- 1 X: it says the NLnet URL "is slightly off" and the real page is "/NGI0/eu-dimension". We archived `https://nlnet.nl/OIS/european-dimension/` on 30 Nov 2026 (`nlnet.nl-49212562f5.agent.html`).
- 2 U.
- In prose it says China's corporate money via OpenAtom is "larger". That is not supported: the chapter finds OpenAtom and Eclipse of similar size in 2025.
- ZH was lost to quota. Sixth round without a unique verified lead.

**Qwen** (EN only, 4 rows). All four "corrections" are X, each marked "yes / high":
- 2024 donations "¥75.5M" and subsidy "¥20.7M in 2024, ¥0 in 2025": these are the 2023 comparatives. The 2024 audit (`file.oafimg.cn-13c6d08a94.agent.pdf`) gives ¥115.75M for 2024 and ¥75.50M for 2023, and no subsidy in 2024. The 2025 accounts give ¥4.88M.
- Guangdong "correct is 粤工信信软函〔2025〕29号": 32号 is archived. 29号 is a different call notice, already logged in the chapter's updates.
- The Beijing "202604 URL is hallucinated": it is archived (`www.beijing.gov.cn-e4149e4057.agent.txt`).

Its replacement URL (`…/202507/t20250725_4158418.html`) is real, though: it is the 2025 parent measures 京技管发〔2025〕3号, now marked invalid (lead 7). The model was wrong, but the pointer was useful.

## B. Agreements across models
- **Separate money by kind.** ChatGPT ×2 and DeepSeek-EN say the summary mixes ceilings, call budgets, signed grants, budgets and audited receipts, and call this the main methodological point. Our checks confirm three concrete cases (leads 1–3, 11).
- **The Beijing E-Town reward was reissued on 2 Nov 2026** and keeps the ¥3M donation reward: DeepSeek ×2 and ChatGPT-ZH (V via relay). Qwen-EN independently points to the 2025 parent measures. Four answers converge on the legal basis of a single clause the chapter cites only through its call guide.
- **The EU-STF timeline and "no budget published" are correct.** All answers that checked agree (ChatGPT ×2, DeepSeek ×2, Grok).
- **The headline conclusion stands.** No answer disputes "any China X vs Europe Y headline is unfounded". ChatGPT-EN asks to keep it explicitly.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **Guangdong document number.** Chapter: 32号 (A). DeepSeek-ZH says 6号, Qwen-EN says 29号. Both are X as corrections, because 32号 exists and has the 5-project cap. But all three numbers are real and do different jobs:
   - 6号 is the implementing rules (A, archived this round);
   - 29号 is a sibling call notice;
   - 32号 is the open-source call.
2. **OpenAtom 2024 figures.** Qwen-EN swaps the years (X). ChatGPT-ZH quotes the right values from the same audit.
3. **Is the April DOCX the source?** DeepSeek-EN says no (wrong: it contains the clause), DeepSeek-ZH says the number is missing, and the chapter cites it as A. All three are partly right: the DOCX is an implementing guide that quotes its parent measures, which have since been replaced.
4. **EN vs ZH of the same model.**
   - ChatGPT: ZH found four more verified items (donors, openEuler spending, Xinhua date, OpenEuroLLM total), with the same 0 X in the table.
   - DeepSeek: EN 5 correct, 0 X; ZH 1 correct, 1 X, 4 U. This is the first round where DeepSeek-ZH was worse. Round 4's "prefer ZH" rule now fails for DeepSeek as well as Mistral (round 6).
5. **Framing, Chinese vs Western models.**
   - No refusals or hedges on content rules.
   - DeepSeek-ZH calls OpenAtom "中国最大中立基金会" (China's largest **neutral** foundation). The chapter's [F] is "state-supervised (MIIT)", and its §4.4 treats it as a vehicle to screen. This is a clear perspective difference, to be recorded and not adopted.
   - DeepSeek (both languages) proposes overlap mapping and comparing eligibility rules **rather than joint funding**, and includes Chinese local industry bureaus (Guangdong, Beijing E-Town) as actors.
   - The Western models add a constraint frame. Grok cites "eligibility rules, export controls and stack-specific incentives". ChatGPT adds security audits, vulnerability disclosure and "independent technical governance and transparent funding arrangements", and lists Huawei and Intel as corporate maintainers.
   - Qwen-EN frames the two sides as complementary ("China supporting large-scale industrial adoption of shared open standards"), the same complementarity reading as chapter §4.1.

## D. Leads table
Checks made on 11 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | The annual "EU public money" series (€11.5M / €36M / €19M) is German federal budget lines, not EU-level money, and "budgeted", not disbursed | ChatGPT-EN, ChatGPT-ZH | **V against our own records** (`docs/FUNDING-COMPARISON.md` §1 and the record table): 2023 = Sovereign Tech Fund "Bundeshaushalt 2023 · 11.5 M · budgeted ✓ · B"; 2024 = STF €17.0M + ZenDiS budget €19.0M (+ BlueHats €40k, France); 2025 = STF €19.0M. All are netzpolitik, B. "Germany and France only" overstates France (≈€40k in 2024; La Suite's €40M is cumulative and not in the annual series). ChatGPT's OSOR case-study figures (€11.5M 2023, €17M 2024) match. The OSOR page itself was not fetched (U). |
| 2 | DARE: €120M is the ceiling; the signed SGA1 EU contribution is €102.26M | ChatGPT-EN; ChatGPT-ZH (EuroHPC JU) | **V.** CORDIS 101202459 (archived `cordis.europa.eu-1c191fab02.html`): "Start date 1 March 2025 · End date 29 February 2028 … Total cost € 239 995 859,50 · EU contribution € 102 262 283,43". EuroHPC (archived `eurohpc-ju.europa.eu-d213c4a7c4.html`): "The DARE consortium will receive European Union funding from the EuroHPC JU with a total budget of up to € 120 million … matched by additional co-funding from the participating states"; "The FPA will run for six years, until 2030." |
| 3 | Chips JU RISC-V "€60M" | ChatGPT-EN (TRISTAN+ISOLDE ≈€27M), ChatGPT-ZH (Spanish government, ">€60M mobilised by two chip initiatives") | **V for an internal inconsistency found while checking.** `data/funding/eu.json` now holds two Chips JU RISC-V call budgets: €20M (2024 topic, B) and €80M (HORIZON-Chips-JU-2025-IA-FT1, "one envelope for phases 1 and 2", A; "replaces the earlier €40M"). The chapter's €60M seems to be the old €40M + €20M. **U** for both models' figures (no fetch). |
| 4 | OpenEuroLLM: €20.6M is the Digital Europe share of a €37.4M total | ChatGPT-ZH | **V.** digital-strategy.ec.europa.eu (archived `digital-strategy.ec.europa.eu-6001d888d2.html`): "OpenEuroLLM has a total budget of €37.4 million of which €20.6 million comes from the Digital Europe Programme". The chapter's figure is right; the total adds context. |
| 5 | NGI Zero ≈€65.5M "could not be confirmed" | ChatGPT-ZH | **U** (no counter-evidence given). The chapter's figure is a sum of CORDIS records. |
| 6 | Guangdong: the parent rule is 粤工信规字〔2025〕6号 (not "instead of" 32号) | DeepSeek-ZH (as a correction: X) | **V for 6号.** gdii.gd.gov.cn (archived `gdii.gd.gov.cn-94df810ac9.html`): "文号：粤工信规字〔2025〕6号 · 成文日期 2025-08-11 · 发布日期 2025-08-14 · 现行有效". Art. 13: "对符合申报条件的开源社区和生态中心，按不超过其上一年度审定运营费用30%的比例予以支持，奖补资金最高800万元". Eligibility: communities need "所有项目（社区）平均月活跃用户之和不低于100万"; ecosystem centres need "年度生态中心服务企业数量之和不少于200家". Validity: "自2025年9月1日起实施，有效期至2027年12月31日". The 32号 notice cites it ("（粤工信规字〔2025〕6 号）等要求") and has "支持项目数量不超过 5 个" (archived `www.shantou.gov.cn-a616384556.agent.pdf`). **X** for "32号 is wrong / no 5-project cap" (DeepSeek-ZH) and "correct is 29号" (Qwen-EN). |
| 7 | Beijing E-Town: the April 2026 DOCX implements 京技管发〔2025〕3号, which is now invalid; the measures were reissued on 2 Nov 2026 with the ¥3M donation reward kept | DeepSeek-EN, DeepSeek-ZH, ChatGPT-ZH; Qwen-EN (3号 URL) | **V** for the basis: archived DOCX `www.beijing.gov.cn-e4149e4057.agent.txt`, "根据《…若干措施》（京技管发〔2025〕3号）第五条". **V** for the 2025 text and status: beijing.gov.cn (archived `www.beijing.gov.cn-470d0dfc3d.html`), "[成文日期] 2025-03-28 [发文字号] 京技管发〔2025〕3号 [废止日期] 2029-12-31 [发布日期] 2025-03-31 [有效性] 否". **R/B** for the reissue: Sohu relay (archived `www.sohu.com-313710879c.html`), "北京经济技术开发区管理委员会 2026年11月2日 … 对优质开源项目，给予最高100万元一次性奖励；对将优质开源软件项目捐赠给国家级开源组织并被接收的，给予最高300万元一次性奖励". In this relay text the 2025 wording "经评审认定" (before the project award) and "按照活动实际支出的50%" (event support) are gone. The 2025 "软硬件自主可控的国家人工智能开源社区" becomes "国家人工智能开源社区". **U** for the number "京技管发〔2026〕16号": it is not in the relay text, and an exact-number search found nothing. `open.beijing.gov.cn` was not reachable (tunnel down). **X** for DeepSeek-EN's "the April notice does not contain the reward clauses" and Qwen-EN's "202604 URL hallucinated". |
| 8 | OpenAtom 2025 identifiers: audit CAC京审字[2026]0056号; special report CAC京专字[2026]0014号; no individual donations | ChatGPT-EN, ChatGPT-ZH | **V.** Archived `file.oafimg.cn-c098e2ca35.agent.pdf`: "CAC京审字[2026]0056号". Archived `file.oafimg.cn-2461bb4e6b.pdf`: "2025 年度 专项信息审核报告 CAC 京专字[2026]0014 号"; it refers to "无保留意见的审计报告，报告文号为 CAC 京审字 [2026]0056 号". |
| 9 | 2025 donors: 麒麟软件 ¥8M ties with Huawei; 北京中软国际 also ¥8M | ChatGPT-ZH (麒麟) | **V.** Archived `file.oafimg.cn-2461bb4e6b.pdf`, donor table: "华为技术有限公司 3,000,000.00 5,000,000.00 8,000,000.00"; "麒麟软件有限公司 3,000,000.00 5,000,000.00 8,000,000.00"; "北京中软国际信息技术有限公司 6,000,000.00 2,000,000.00 8,000,000.00"; also "海光信息技术股份有限公司 … 6,200,000.00", "湖南麒麟信安 … 6,000,000.00", "中国南方电网有限责任公司 … 5,000,000.00". Huawei is one of three ¥8M donors, joint second after 花瓣云. |
| 10 | openEuler 2025 project spending ¥14,451,242.81 (vs OpenHarmony ¥34,494,709.80) | ChatGPT-ZH | **V.** Same report, expense table: "openEuler 开源项目 19,970,000.00 … 14,451,242.81". The Huawei Cloud line of ¥8,623,637.29 ("华为云 2024 年 12 月-2025 年 11 月费用") is therefore ≈60% of openEuler spending. The OpenHarmony line of ¥18.65M is ≈54% of ¥34.49M. |
| 11 | Xinhua "¥600M+" is dated 25 Jun 2026, so it covers part of 2026 and is not comparable 1:1 with the 2020–25 filings | ChatGPT-ZH | **V.** Archived `www.news.cn-0f73aa7044.agent.html` ("2026-06-25 16:39:36 来源：新华网"): "自2020年成立以来，开放原子开源基金会深耕开源根技术培育与生态建设，累计募集资金超6亿元，吸纳198家捐赠单位". "募集资金" (funds raised) may also include pledges and multi-year agreements not yet booked. The ≈¥132M gap to the ¥468M filed for 2020–25 is therefore partly a timing and definition effect [I]. |
| 12 | c114 article: desktop URL; "经批准，基金会正式更名" (officially renamed) | ChatGPT-ZH | **V** for the content (fetched 200): "经批准，基金会正式更名为"开放原子国际开源基金会"" and "今年已投入近1亿元用于开源鸿蒙生态建设，今后几年每年投入将不少于1.5亿元". **X** for "not the mobile address": the mobile URL serves the same article and is archived. The summary's "is renaming itself" understates "正式更名". The chapter's Updates entry already says "approved". |
| 13 | Wuhan: ¥30M is not a community-operations cap; 武政规〔2024〕13号 gives ¥3M (30%) for community operating costs | ChatGPT-EN, ChatGPT-ZH | **U** for 13号 (a search found no text with that number and clause). For ¥30M our own B record (yicai) reads "major open-source native apps"; ChatGPT-ZH matches it, while ChatGPT-EN's "service platform" does not. The chapter calls it a cap, not a community grant, so no correction is needed. A clause-level label (lead for §2.1 pt 2) would help. |
| 14 | Wuhan/Shanghai caps "not current or comparable" | ChatGPT-EN/ZH | **U** (no identifier for Shanghai). |
| 15 | French report 3054 reproduced in a Zenodo audit annex | DeepSeek-EN | **U** (not fetched). The chapter has the primary (A). |
| 16 | NLnet page "is at /NGI0/eu-dimension" | Grok-EN | **X.** `https://nlnet.nl/OIS/european-dimension/` is archived (`nlnet.nl-49212562f5.agent.html`, 30 Nov 2026). |
| 17 | OpenAtom 2024 donations "¥75.5M", subsidy "2024 ¥20.7M, 2025 ¥0" | Qwen-EN | **X.** 2024 audit (archived `file.oafimg.cn-13c6d08a94.agent.pdf`): 2024 donations ¥115.75M, with ¥75.50M as the 2023 comparative, and no 2024 subsidy. 2025 accounts: "政府补助" ¥4,882,853.23. |
| 18 | "Cannot verify": OpenAtom PDFs, NLnet, report 3054, Shantou/DOCX/c114 | DeepSeek-EN, DeepSeek-ZH (×3), Grok-EN (×2), ChatGPT-EN, ChatGPT-ZH (DOCX) | **False "not found".** All these items are archived at A. |

## Round 7 assessment

**Usefulness.** Moderate to good for a chapter already reviewed on 7 Dec. As in round 6, **no factual error in the chapter's evidence was found**. But the round gave:
- three verified corrections of how amounts are labelled:
  - the "EU" annual series is German budget lines (1);
  - DARE's signed SGA1 grant is €102.26M, against a €120M ceiling (2);
  - the chapter's Chips JU €60M disagrees with its own data file, which has €20M + €80M (3);
- a change of legal basis: the Beijing E-Town measures were reissued on 2 Nov 2026 and the 2025 text is marked invalid (7);
- a parent rule for Guangdong with eligibility thresholds and validity (6);
- four OpenAtom additions:
  - audit identifiers (8);
  - Huawei is a joint, not sole, second donor (9);
  - openEuler spending, with Huawei Cloud fees at ≈60% of it (10);
  - the date and definition of Xinhua's "¥600M+" (11).

Nearly all of it came from ChatGPT, mostly ZH, plus DeepSeek-EN on Beijing.

**Noise.** 6 X in 34 rows (18%), worse than round 6 (13%), plus 9 U, most of them false "not found". Four of the six X are Qwen-EN's, a full row set of confident year swaps and wrong document numbers. If any of them were accepted, they would corrupt A-level figures. The two X that read as most plausible are the document-number "corrections" (DeepSeek-ZH 6号, Qwen-EN 29号): both picked a real sibling or parent document and declared ours wrong.

**False "not found".** 9 rows, plus 2 statements before the tables, doubt items we hold at A: OpenAtom PDFs ×3, NLnet, report 3054, the Chinese URLs ×3, the DOCX. As in rounds 2–6, a "not found" closed nothing. The file.oafimg.cn PDFs appear to be unreadable to DeepSeek and Grok search.

**Did "I opened the page: yes" correlate with correct?** Partly. The X rate was higher for "yes" (my classification):

| Marked | Rows | Correct (V) | U | X |
|---|---|---|---|---|
| "yes" | 25 | 18 (72%) | 1 (4%) | 6 (24%) |
| "no / partial / recalled" | 9 | 2 (22%) | 7 (78%) | 0 |

All 6 X rows were "yes" with "high" confidence. "No" rows were honest but empty. The round-2 rule stands: judge by the identifier and our fetch.

**Per model.**
- ChatGPT: 10/12 correct, 0 X in tables. Most useful by far. Keep both languages; ZH found more.
- DeepSeek: 6/12, 1 X (ZH). EN was better this round, so keep both.
- Grok: 3/6, 1 X; ZH lost to quota. Drop, as proposed in rounds 3, 4 and 6.
- Qwen: 0/4, 4 X; ZH lost to capture. Its only value was a real URL attached to a wrong claim.
- Z.ai, Mistral, Gemini: no answer (box nobox).

**What to change in the prompt** (details in `improvements.md`):
1. Fix the runner pre-flight.
2. Label every amount by kind and date.
3. Ask for the legal-basis chain and the validity of Chinese local instruments.
4. Put identifiers we hold at A in the summary.
5. Treat number "corrections" without a quote as suspected; drop Grok.
