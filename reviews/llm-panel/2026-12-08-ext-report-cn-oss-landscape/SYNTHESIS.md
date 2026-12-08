# Synthesis: LLM panel round 4 on EXT-REPORT-CN-OSS-LANDSCAPE (8 Dec 2026)

Level D throughout: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V below were checked by us against a page we fetched or an archived copy, on 8 Dec 2026.
Prompt: `protocols/llm-panel/ext-report-cn-oss-landscape-{en,zh}.txt` (prompt v3: a summary of `docs/EXT-REPORT-CN-OSS-LANDSCAPE.md` plus a task asking for a ranked table of at most 6 rows with identifier, "I opened the page: yes/no" and confidence, wrong identifiers first, and a two-sentence mission question). Chapter: `docs/EXT-REPORT-CN-OSS-LANDSCAPE.md`. Answers: `reviews/llm-panel/2026-12-08-ext-report-cn-oss-landscape/` (14 files, 11 with an answer). Earlier rounds: `../2026-12-07-pilot-gpl-case-law/`, `../2026-12-07-cra-sbom-cn/`, `../2026-12-07-contribution-flows/`.

Check labels: **V** verified on a page we fetched or an archived copy (quote given); **R** reported by a third party we fetched; **U** could not verify; **X** the model's claim is wrong or invented (reason given). Archive file names are in `sources/archive/` (see `index.tsv`).

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes | yes | complete |
| DeepSeek | yes | yes | complete. First round with DeepSeek in the runner (web search on, "Found 27 web pages") |
| GLM (Z.ai) | yes | yes | complete (GLM-5.2, search on) |
| Mistral Le Chat | yes | yes | complete |
| Gemini | yes | yes | complete |
| Qwen | yes | **empty** | ZH captured during the "Reading sources… / Skip" retrieval phase: no answer text. Same failure as round 3. No quota or login message visible. |
| Grok | **quota** | **quota** | Both captures show "Free tier limit reached. Try again later or upgrade". No answer. |
| Kimi | – | – | Not attempted (free credits used up, per LLM-PANEL-REVIEW). |

11 usable answers, 66 table rows. Chinese-vendor answers: DeepSeek ×2, Z.ai ×2, Qwen-EN (5 of 11), so the Chinese-vs-Western comparison is better covered than in round 3.

## A. Per model

**ChatGPT** (EN, ZH). The most useful answer again. EN: Doc. 34 has two thresholds (per-product component-cost share, set product by product, and an 80% aggregate for multi-product packages) and, until the per-product ratios are set, goods produced in China count as domestic (V). The CNITSEC guide V4.0 (30 Jun 2026) provides a voluntary re-examination before expiry that extends validity by three years, so "lapses on 26 Dec 2026" must read "unless re-examined" (V). Fesod left the Incubator on 18 Nov 2026 (V). AI+ signed 21 Aug, published 26 Aug 2025 (V). Karmada maturity change 3 Sep 2026 (V). Its Big Fund row ("would not treat 11.02% or the bank figures as verified") is an honest non-check of figures we hold at A. Outside the table it says Dragonfly's "graduation on 14 January 2026 is confirmed", which is the announcement date only. ZH: the best single correction of the round. The CNCF Dragonfly profile dates the maturity change to **28 Oct 2025**, and 14 Jan 2026 is the press release (V). This reverses our own §7 correction 11. It also gives the Doc. 34 number 国办发〔2025〕34号 and the 1 Jan 2026 start (V), and the Karmada release body dated 8 Sep (V). Its T/CESA 1248—2023 title 《小芯片接口总线技术要求》 (2023-01-13 / 2023-02-13, ccita.net PDF) is U: the standard's name and its Dec 2022 approval are confirmed by press (B), but the number–title link is not, and ttbz.org.cn blocked us. No wrong row in either language.

**DeepSeek** (EN, ZH; first appearance). EN is the most assertive answer and the most wrong one. It says it opened the full gov.cn texts ("Yes (gov.cn full text)") and then claims (a) that 国发〔2015〕40号 has no explicit language on open-source communities and foundations, and (b) that the AI+ credit clause is "not numbered as (十一)". Both are false on the very pages: 40号 reads "支持组建开源社区和开源基金会", and AI+ has the heading "（十一）促进开源生态繁荣" (X ×2). It also dates AI+ "issued 2025-08-20 (published 2025-08-21)" (X: 成文 21 Aug, 发布 26 Aug). Correct: 财库〔2023〕34号 dated 16 Dec 2023, published 26 Dec (V), and the Beijing 56号 full title (V). ZH is more careful and contradicts its own EN answer: 40号 "确实明确写了'支持组建开源社区和开源基金会'" (V). Its other five rows are honest "not opened / not confirmed" (U), all on items we already hold at A. In its framing it argues that "the verifiable policy surface is narrower than the external report implies" (EN).

**GLM / Z.ai** (EN, ZH). Searched heavily in both languages. ZH has three correct date-type corrections: Dragonfly 28 Oct 2025, Karmada 3 Sep 2026 and Fesod 18 Nov 2026 (all V, with the project-page quotes). It is the only model besides ChatGPT-ZH that caught Dragonfly. Its other rows are false "not found" on the Big Fund term and the bank subscriptions, both of which are in our archived filings (U for the model, A for us). EN: Doc. 34 signed 28 Sep 2025, in force 1 Jan 2026, with the MoF implementing opinion **财库〔2025〕30号** (V); RFC 8998 author P. Yang (Ant Group), Mar 2021 (V). But it claims that Dragonfly "graduated in October 2020" (X: incubating from 9 Apr 2020, graduated 28 Oct 2025). It also could not find the Curve/SuperEdge archive dates, which are on the CNCF pages we archived (false negative).

**Mistral Le Chat** (EN, ZH). ZH is clean, with six rows all holding up. It gives the gov.cn URLs for AI+ and Doc. 34 (V); the exact AI+ wording "学分认证和教师成果认定", which our summary paraphrases loosely (V); Karmada 3 Sep (V); the 财库〔2023〕34号 scope, with the star indicator mandatory only for Party and government bodies at township level and above (V); and the MIIT/Alibaba Cloud 6-month suspension (V, B). EN opened little ("no (recalled)" on all rows). It flags Dragonfly's year as doubtful (right in substance) and lists 京经信发〔2025〕56号, 国办发34 and T/CESA as unverified: two false negatives, one genuine U.

**Gemini** (EN, ZH). EN marks every row "no (recalled from memory)" yet all six rows are correct confirmations, including the exact URL of CNITSEC No. 3/2026 and its reference to guide V4.0 (V). Useful but nothing new beyond the effective date of Doc. 34. ZH: the MIIT sanction was a 6-month suspension as a "网络安全威胁信息共享平台合作单位" (V, China Daily 22 Dec 2021). It also calls the AI+ date of 21 Aug "suspected wrong" (X: 21 Aug is the signing date, 26 Aug the publication date, and both are right). It misattributes our own verification counts (23 not archived) to the report's robustness.

**Qwen** (EN only). The worst answer of the round. It lists both commits as "wrong identifiers". It calls 6e90b675 "unresolvable; no matching commit" and says a01b4dd is unresolvable and "meta-inspur was archived in 2022". Both are X: the archived patches show `From 6e90b675… Date: Fri, 18 Oct 2024 … MAINTAINERS: Remove some entries due to various compliance requirements` and `From a01b4dd… Date: Wed, 3 Jan 2024 … Remove meta-inspur`. It also says HugeGraph "is cited as Jan 21, 2026, but the ASF announcement is Feb 12", although the summary gives both dates (X, misreading). Correct: the Doc. 34 Chinese number, and Nightingale as the CCF ODC's first project (in our archived README, A). Both commit rows were marked "no" with "high" confidence.

**Grok**: no answer (quota). Section 0.

## B. Agreements across models
- **The Chinese document number of Doc. 34** is 国办发〔2025〕34号, raised by 7 answers (ChatGPT-ZH, DeepSeek ×2, Gemini-EN, Mistral-ZH, Qwen-EN, Z.ai-EN). Five add that it is **in force from 1 Jan 2026**. V.
- **Announcement vs status dates:** five answers separate announcement dates from status-change dates (Karmada: ChatGPT ×2, Mistral-ZH, Z.ai ×2; Fesod: ChatGPT-EN, Mistral-EN, Z.ai ×2; Dragonfly: ChatGPT-ZH, Z.ai-ZH; AI+: ChatGPT ×2, Mistral-ZH, Gemini-ZH). This was the main yield of the round, and all of it is V.
- **Identifiers confirmed by several models:** 财库〔2023〕34号, RFC 8998 (Informational / Independent Submission), CNITSEC No. 3/2026 (no office suites), Big Fund figures, kernel commit 6e90b675. Only Qwen disputed a commit (X).
- **Kernel commit 6e90b675:** three answers say it concerned Russia-linked maintainers (Mistral-ZH, Z.ai-EN, Z.ai-ZH implicitly). The chapter already holds this at C ("from later explanations and press").
- **Mission question (two sentences):** every answer says "neutral foundations + universities + standards bodies, away from procurement and subsidies". Names proposed: ASF, CNCF/LF, Eclipse, OpenAtom, CCF ODC, NGI, Sovereign Tech Fund/Agency, CNLL, ISCAS. Nothing new for the chapter.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **When did Dragonfly graduate?** The answers give 2026 (summary; ChatGPT-EN outside its table), 28 Oct 2025 (ChatGPT-ZH, Z.ai-ZH), "earlier" (Mistral-EN) and Oct 2020 (Z.ai-EN). The CNCF project page says: "Dragonfly was accepted to CNCF on November 13, 2018, moved to the Incubating maturity level on April 9, 2020, and then moved to the Graduated maturity level on October 28, 2025". The press release is dated "SAN FRANCISCO, Calif. – January 14, 2026". **The chapter's original §2 "Dragonfly in 2025" was right on the status date, and §7 correction 11 should be re-worded.** Z.ai-EN is X.
2. **Does 国发〔2015〕40号 call for open-source foundations?** DeepSeek-EN says no. DeepSeek-ZH, Z.ai ×2 and Mistral-ZH say yes. gov.cn: "引导教育机构、社会团体、企业或个人发起开源项目，积极参加国际开源项目，支持组建开源社区和开源基金会" (section "4.大力发展开源社区"). **The summary is right; DeepSeek-EN is X.**
3. **AI+ date.** Gemini-ZH (wrong) and DeepSeek-EN (wrong dates) dispute 21 Aug. ChatGPT and Mistral-ZH give both dates. gov.cn metadata: "成文日期： 2025年08月21日 … 发布日期： 2025年08月26日 索引号： 000014349/2025-00070". The summary is right; adding the publication date avoids the dispute.
4. **Is the CNITSEC lapse automatic?** Only ChatGPT ×2 raised the V4.0 re-examination clause; Z.ai-EN and DeepSeek accept the lapse. V4.0 says: "测评结果有效期满前，送测单位按照自主自愿原则…提交《安全可靠测评结果复核申请表》… 通过复核的，测评结果有效期延长3年 … 未通过复核的，测评结果到期终止". **ChatGPT is right; the chapter should say "unless re-examined".**
5. **Big Fund II "committed, not disbursed".** Z.ai-EN says the label is misleading for phase II because the fund has invested since 2020 ("63+ portfolio companies", U). Our wording concerns registered capital, which is correct as stated (A). This is a framing difference, not an error; the chapter could add "disbursement not documented" rather than "not disbursed".
6. **EN vs ZH of the same model.**
   - ChatGPT: both clean. ZH found Dragonfly, EN found the V4.0 renewal and the 80% rule (ZH also has 80%).
   - DeepSeek: largest gap of the round. EN invents two "absences" in texts it says it opened; ZH quotes the same text correctly and stays cautious.
   - Z.ai: ZH correct on all three CNCF/ASF dates; EN wrong on Dragonfly (2020) but better on Doc. 34 (date, 财库〔2025〕30号).
   - Mistral: ZH opened 15 sources and is fully correct; EN opened almost nothing.
   - Gemini: EN safe confirmations with no new information; ZH adds the MIIT detail and one wrong date "correction".
   - Qwen: only EN.

   Pattern: in 4 of 5 models the ZH answer was the more accurate one on Chinese policy texts, which suggests that Chinese-language retrieval reaches gov.cn originals more often.
7. **Framing, Chinese vs Western models.**
   - Chinese models (DeepSeek, Z.ai, Qwen) are more willing to draw political lines. Z.ai-ZH explicitly separates "政治敏感议题（国密算法、本国产品政府采购标准）" from cooperable technical public goods. Z.ai-EN would "explicitly exclude the Big Fund and procurement-standard bodies" but include MIIT/CNITSEC technical staff. DeepSeek-ZH steers cooperation away from "政府采购合规判定" towards academic credit recognition.
   - DeepSeek-EN is the most sceptical of the report's policy narrative ("grand strategy documents retrofitted to say open source"). Ironically, the two "over-readings" it alleged were its own errors.
   - Western models: ChatGPT adds "geopolitical restrictions" and "independent security review" as constraints. Mistral-ZH stresses separating "代码来源" from "产品产地". Gemini-ZH speaks of "合规边界". No model raised export controls or sanctions beyond the kernel case. No model refused or deflected a question; the Log4Shell/MIIT case was discussed factually by both Chinese and Western models.

## D. Leads table
Checks made on 8 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | Dragonfly: Graduated maturity on 28 Oct 2025; 14 Jan 2026 is only the CNCF press release | ChatGPT-ZH, Z.ai-ZH; Mistral-EN (doubt) | **V.** CNCF project page (archived `www.cncf.io-5afe93212b.html`): "moved to the Graduated maturity level on October 28, 2025". Release (archived `www.cncf.io-3be575a6f7.html`): "January 14, 2026 – … today announced the graduation of Dragonfly". The chapter's §7 correction 11 ("graduated in 2026, not 2025") is itself wrong on the status date. |
| 2 | Dragonfly graduated in Oct 2020 | Z.ai-EN | **X.** Same page: incubating from 9 Apr 2020, graduated 28 Oct 2025. |
| 3 | CNITSEC guide V4.0 (30 Jun 2026): voluntary re-examination before expiry extends validity by 3 years | ChatGPT-EN/ZH | **V.** itsec.gov.cn guide page (archived `www.itsec.gov.cn-1c96d0de5a.html`, title "安全可靠测评工作指南（V4.0） 2026-06-30"): "四、结果复核 1.测评结果有效期满前，送测单位按照自主自愿原则…提交《安全可靠测评结果复核申请表》… 4.…通过复核的，测评结果有效期延长3年…未通过复核的，测评结果到期终止". Applications are accepted "1月第一个工作日至2月最后一个工作日和7月第一个工作日至8月最后一个工作日". Also: "由企业自愿…申请…测评结果由企业和用户自主选择使用" (the voluntary quote). |
| 4 | Doc. 34 = 国办发〔2025〕34号; signed 28 Sep 2025, published 30 Sep, in force 1 Jan 2026 | ChatGPT-ZH, DeepSeek ×2, Gemini-EN, Mistral-ZH, Qwen-EN, Z.ai-EN | **V.** gov.cn (archived `www.gov.cn-b50917521f.html`): "发文字号： 国办发〔2025〕34号 发布日期： 2025年09月30日 索引号： 000014349/2025-00081"; text: "本通知自2026年1月1日起施行 … 国务院办公厅 2025年9月28日". |
| 5 | Doc. 34: 80% aggregate rule for multi-product packages; per-product ratios set by MoF; until then goods produced in China count as domestic; goods include goods within service projects | ChatGPT-EN/ZH | **V.** Same text (also MoF copy `www.mof.gov.cn-dd9ba0d2ee.html`): "产品成本之和…的比例达到80%以上时…给予20%的价格扣除"; "在分产品的中国境内生产的组件成本占比相关要求实施前，符合本通知第一条第（一）项条件的产品在政府采购活动中视同本国产品"; "适用于货物，包括政府采购货物项目和服务项目中涉及的货物"; 3–5-year transition periods per product. Prohibition: "不得以所有制形式、组织形式、股权结构、投资者国别…实行差别待遇". |
| 6 | MoF implementing opinion 财库〔2025〕30号 | Z.ai-EN | **V.** gks.mof.gov.cn (archived `gks.mof.gov.cn-ba92c47c2a.agent.html`): "关于贯彻落实《国务院办公厅关于在政府采购中实施本国产品标准及相关政策的通知》的意见 2025年12月22日 … 财库〔2025〕30号". Already cited in INDUSTRIAL-POLICY.md, not in this chapter. |
| 7 | Karmada: Graduated maturity 3 Sep 2026; release URL dated 7 Sep, body dated 8 Sep (Shanghai, KubeCon China) | ChatGPT-EN/ZH, Mistral-ZH, Z.ai-EN/ZH | **V.** Project page (archived `www.cncf.io-8125d36098.html`): "moved to the Graduated maturity level on September 3, 2026". Release (archived `www.cncf.io-19b2443eed.html`): "SHANGHAI, China – KubeCon + CloudNativeCon + OpenInfra Summit + PyTorch Conference China 2026 – September 8, 2026". TOC vote "cncf/toc#1572" (Z.ai-EN): **U**. |
| 8 | Fesod graduated from the Incubator on 18 Nov 2026; ASF announcement 24 Nov | ChatGPT-EN, Mistral-EN, Z.ai-EN/ZH | **V.** Incubator status page (archived `incubator.apache.org-c3540e950d.html`): "The Fesod project graduated on 2026-11-18". Project blog (archived `fesod.apache.org-4d8737cd82.html`): "graduated from the Apache Incubator on November 18, 2026". So graduation precedes the report's 22 Nov data date; the report's `projects.tsv` does not list Fesod/FastExcel at all (our grep). ChatGPT's "snapshot inconsistency" therefore does not apply to the report. Vote result 2026-11-19 (DeepSeek-EN): **U**. |
| 9 | AI+ opinions: 成文 21 Aug 2025, 发布 26 Aug 2025, index 000014349/2025-00070; clause wording "学分认证和教师成果认定"; gov.cn URL content_7037861 | ChatGPT-EN/ZH, Mistral-ZH; Z.ai-EN (wording) | **V.** gov.cn (archived `www.gov.cn-2241dbd9fb.html`): "成文日期： 2025年08月21日 … 发布日期： 2025年08月26日 索引号： 000014349/2025-00070"; "（十一）促进开源生态繁荣 … 鼓励高校将开源贡献纳入学生学分认证和教师成果认定". |
| 10 | AI+ "not numbered (十一)"; dated 20/21 Aug | DeepSeek-EN | **X.** Heading "（十一）促进开源生态繁荣" is in the text; dates as lead 9. |
| 11 | AI+ date 21 Aug "suspected wrong", should be 26/27 Aug | Gemini-ZH | **X** as a correction: 21 Aug is the signing date (成文日期), stated on gov.cn. MEE URL given: U (not fetched). |
| 12 | 国发〔2015〕40号 does not explicitly call for open-source communities/foundations | DeepSeek-EN (says it opened the full text) | **X.** gov.cn (archived `www.gov.cn-6d4abc495b.html`, 发布日期 2015-07-04): "4.大力发展开源社区。…积极参加国际开源项目，支持组建开源社区和开源基金会". DeepSeek-ZH, Z.ai ×2, Mistral-ZH quote it correctly. |
| 13 | MIIT suspended Alibaba Cloud as a 网络安全威胁信息共享平台合作单位 for 6 months (Dec 2021) | Gemini-ZH, Mistral-ZH, Z.ai-EN | **V (B).** China Daily, 22 Dec 2021 (archived `cn.chinadaily.com.cn-ff5ccdd17c.html`): "工信部网络安全管理局决定暂停阿里云作为上述合作单位6个月。暂停期满后，根据阿里云整改情况，研究恢复其上述合作单位". The MIIT notice itself: not fetched (U). |
| 14 | 财库〔2023〕34号 = 《操作系统政府采购需求标准（2023年版）》, MoF + MIIT, signed 16 Dec 2023, published 26 Dec 2023; CNITSEC requirement only for Party/government bodies at township level and above | DeepSeek-EN, Mistral-ZH | **V.** MoF (archived `www.mof.gov.cn-367b5c6e12.html`): "发布日期：2023年12月26日 … 财 政 部 工业和信息化部 2023 年 12 月16 日"; "乡镇以上党政机关…在采购操作系统时，应当将操作系统符合安全可靠测评要求纳入采购需求，其他单位可不在采购需求中提出此项要求". ccgp.gov.cn date 27 Dec (Mistral-ZH): U. |
| 15 | 京经信发〔2025〕56号 = 《北京市开源生态体系建设实施方案（2026—2028年）》, 成文 and 发布 24 Dec 2025 | DeepSeek-EN; Mistral-EN "unverified" | **V.** jxj.beijing.gov.cn (archived `jxj.beijing.gov.cn-1933de6c46.html`): "[成文日期] 2025-12-24 [发文字号] 京经信发 〔2025〕 56号 … [发布日期] 2025-12-24". Mistral-EN's doubt is a false negative. |
| 16 | T/CESA 1248-2023 = 《小芯片接口总线技术要求》, released 2023-01-13, in force 2023-02-13 (ccita.net PDF) | ChatGPT-ZH; Qwen-EN ("verified, published"); Z.ai-ZH, Mistral-EN (not found) | **U** for the number–title link and the dates. **B** for the standard itself: STCN, 16 Dec 2022 (archived `www.stcn.com-8f16a1fc14.html`): "《小芯片接口总线技术要求》团体标准，正式通过工信部中国电子工业标准化技术协会的审定并发布" (no number given). ttbz.org.cn PDF: "请求已被阻断" both direct and via the residential line (one request, stopped). |
| 17 | Kernel commit 6e90b675 and OpenBMC commit a01b4dd are "unresolvable/incorrect"; meta-inspur archived 2022 | Qwen-EN | **X.** Archived patches `github.com-9b785ccecd.agent.patch` ("From 6e90b675cf94… Date: Fri, 18 Oct 2024 … Remove some entries due to various compliance requirements") and `github.com-97e5bbaa3a.agent.patch` ("From a01b4dd3935a… Date: Wed, 3 Jan 2024 … Remove meta-inspur"). |
| 18 | HugeGraph "cited as Jan 21, but ASF announcement is Feb 12" | Qwen-EN | **X** (misreading): the summary gives both dates. |
| 19 | Nightingale was the first project accepted by the CCF ODC | Qwen-EN | **V** (already in chapter §2; archived README `github.com-64b2483417.agent.md`). |
| 20 | RFC 8998: Informational, Independent Submission, P. Yang (Ant Group), March 2021 | all except Qwen/Grok; author from Z.ai-EN | **V.** rfc-editor.org (archived `www.rfc-editor.org-3a3e01c6cb.html`): "Independent Submission … P. Yang … Ant Group … Category: Informational … March 2021". |
| 21 | CNITSEC No. 3/2026 URL t20260920_275291.html; issued "根据《安全可靠测评工作指南 V4.0》" | Gemini-EN, Mistral-ZH | **V** (archived `www.itsec.gov.cn-84a807e957.html`). |
| 22 | Big Fund II term end 2029-10-21 and CCB/ICBC RMB 21.5 bn (6.25%) "not confirmed in primaries" | Z.ai-ZH, DeepSeek-ZH, ChatGPT-EN, Mistral-EN | **False "not found".** cninfo filing (archived `static.cninfo.com.cn-7f31273fa6.agent.pdf`): "2019-10-22 至 2029-10-21", MoF "11.02%"; ICBC HKEX filing (archived `www1.hkexnews.hk-3d99483cf8.agent.pdf`): "出資人民幣215億元，持股比例 6.25%，預計自基金註冊成立之日起10年內實繳到位". MoF RMB 22.5 bn in phase II (DeepSeek-ZH): **U** (not stated in the filing; arithmetically 11.02% × 204.15 = 22.5). |
| 23 | Big Fund II "not disbursed" is misleading: invested in 63+ companies since 2020 | Z.ai-EN | **U** (portfolio count not checked). Framing point, see C.5. |
| 24 | Curve/SuperEdge archive dates cannot be found | Z.ai-EN | **False "not found".** CNCF pages archived (A, chapter §2). |
| 25 | 发改数据〔2023〕1779号: NDRC page published 29 Dec 2023 | ChatGPT-EN; Mistral-ZH ("original not found") | **U** for the NDRC page (the chapter records that the ndrc.gov.cn link 404s); the document itself is A on gov.cn (archived `www.gov.cn-f1a05af069.agent.html`). Mistral-ZH: false negative. |
| 26 | Kernel removal concerned Russia-linked maintainers | Mistral-ZH, Z.ai-EN | Already in chapter at C. No action. |

## Round 4 assessment

**Usefulness.** High for a review chapter, the best round so far. Seven verified leads change or sharpen the chapter:
- Dragonfly status date (1). This reverses one of our own corrections.
- CNITSEC re-examination clause (3). It qualifies the "lapses on 26 Dec 2026" watch item in 17.3, which is due in 18 days.
- Doc. 34 number, dates, 80% rule and transitional rule (4, 5), plus 财库〔2025〕30号 (6).
- Karmada and Fesod status dates (7, 8).
- AI+ publication date and exact wording (9).
- The MIIT sanction's scope and duration (13).

Most of it is a single kind of correction: announcement or publication dates presented as status or signing dates. That is a systematic weakness of the chapter's date handling, and the models were good at spotting it. Discovery of new sources remained thin: only 财库〔2025〕30号 and the V4.0 guide, both already in our archive but not linked to this chapter.

**Noise.** 7 X in 66 rows (11%), lower than round 3. Unlike round 3, the worst errors were **invented absences** rather than mis-computed figures. DeepSeek-EN claimed that two passages were missing from texts it said it had opened. Qwen-EN declared two archived commits "unresolvable", with high confidence. Gemini-ZH and Z.ai-EN "corrected" correct dates. Unchecked, the DeepSeek and Qwen rows would have removed true, A-level statements from the chapter.

**False "not found".** The commonest non-answer: 12 of 23 U rows are "could not verify" on items we hold at level A (Big Fund term and bank shares, Curve/SuperEdge, Nightingale, 1779号, Beijing 56号, Doc. 34 details). Plus Qwen's and DeepSeek-EN's affirmative "does not exist / not in the text" claims (X). As in rounds 2–3, a model's "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** Yes, more than in round 3, but not enough to rely on (my classification, ±2):

| Marked | Rows | Correct (V) | U | X |
|---|---|---|---|---|
| "yes" (incl. partial) | 36 | 27 (75%) | 6 (17%) | 3 (8%) |
| "no / recalled" | 30 | 9 (30%) | 17 (57%) | 4 (13%) |

The three wrong "yes" rows are the most dangerous ones: DeepSeek-EN's two invented absences and Qwen's HugeGraph misreading. Gemini-EN marked all six rows "no" and all six were correct. The rule stands: judge by the identifier and our fetch.

**Per model.**
- ChatGPT: keep (11/12 correct, 0 wrong; the two most useful leads).
- Mistral: keep, ZH especially (6/6).
- Z.ai: keep, ZH especially. Correct on all three CNCF/ASF dates; one X in EN.
- DeepSeek: keep the ZH run, treat EN corrections as suspect (2 invented absences). It is useful as a second Chinese-vendor voice.
- Gemini: cheap confirmations, low novelty; ZH added the MIIT detail.
- Qwen: 3 of 6 rows wrong in EN and ZH empty for the second round running: fix the runner, and treat its "wrong identifier" claims as suspect.
- Grok: hit the free-tier limit in both languages. Consistent with the round-3 proposal to drop it.

**What to change in the prompt** (details in `improvements.md`):
1. Say in the summary which items we hold at level A with an archived primary, and ask models to spend rows only on items they can contradict or extend. 12 rows went to "could not verify" items we already hold at A.
2. Any claim that something is absent ("not in the text", "unresolvable") must quote the nearest heading or give the URL tried. Two invented absences and two false "unresolvable commit" rows would have been caught.
3. Ask for each date which kind it is (signing / publication / status change / press release). This was the main kind of correction this round.
4. Runner: detect "Free tier limit reached" (Grok) and "Reading sources…" (Qwen-ZH) and retry later instead of saving.

## Method notes
- Direct curl from the data centre worked for gov.cn, cncf.io, apache.org, rfc-editor.org, chinadaily.com.cn and stcn.com. `via-casa` was used once, for ttbz.org.cn (WAF block, "请求已被阻断"). The tunnel was up (`via-casa stato`: active). The request was blocked from the residential line too, so I stopped. No CAPTCHA was met.
- Already archived and read without re-fetch: Doc. 34 (MoF copy), 财库〔2023〕34号, 财库〔2025〕30号, CNITSEC V4.0 guide and No. 3/2026, AI+ (gongbao copy), Beijing 56号, Big Fund filings, both commit patches.
- Archived today with `tools/archive_sources.sh`:
  - `www.cncf.io-5afe93212b.html` (Dragonfly project page) and `www.cncf.io-8125d36098.html` (Karmada project page);
  - `fesod.apache.org-4d8737cd82.html` and `incubator.apache.org-c3540e950d.html` (Fesod);
  - `www.gov.cn-6d4abc495b.html` (国发〔2015〕40号), `www.gov.cn-2241dbd9fb.html` (AI+, gov.cn policy library) and `www.gov.cn-b50917521f.html` (国办发〔2025〕34号);
  - `cn.chinadaily.com.cn-ff5ccdd17c.html` (MIIT/Alibaba Cloud), `www.stcn.com-8f16a1fc14.html` (chiplet standard press) and `www.rfc-editor.org-3a3e01c6cb.html` (RFC 8998 text, saved with an .html extension).
  - The two CNCF releases were already archived.
- Row counts: 66 table rows over 11 answers (Qwen-ZH, Grok ×2 empty). Totals: **correct 36, unverified 23, wrong 7**.
