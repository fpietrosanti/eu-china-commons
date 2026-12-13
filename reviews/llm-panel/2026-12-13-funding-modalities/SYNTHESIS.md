# Synthesis: LLM panel round 9 on FUNDING-MODALITIES (13 Dec 2026)

Everything here is level D: model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V were checked by us on 13 Dec 2026, against a page we fetched or an archived copy.

- **Prompt:** `protocols/llm-panel/funding-modalities-{en,zh}.txt` (prompt v3). It sends a 9-bullet summary of `docs/FUNDING-MODALITIES.md` and asks for a ranked table of at most 6 rows. The columns are: what is wrong, missing or disputed; the identifier; "I opened the page: yes/no"; and confidence. Wrong identifiers or figures are to be listed first. A two-sentence mission question follows.
- **Chapter:** `docs/FUNDING-MODALITIES.md` (updated to 12 Dec 2026).
- **Answers:** `reviews/llm-panel/2026-12-13-funding-modalities/` (6 files; 4 with a table).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim (this includes the models' own "cannot verify" rows).
- **X**: the model's claim is wrong or invented (reason given).

**Pages archived this round** with `tools/archive_sources.sh`, all fetched directly with HTTP 200:
- `eur-lex.europa.eu-efc64dcb5b.html`: COM(2026) 503 with annexes;
- `www.assemblee-nationale.fr-a087e3561f.html`: PLF 2027, T.A. n° 362;
- `www.bundestag.de-38277e418f.html`: third reading of the Haushaltsgesetz 2027.

**Archived copies re-read:**
- Bundestag EP24 page `www.bundestag.de-7da5b6faeb.agent.html`;
- hib 653/2026 `www.bundestag.de-08a101905b.agent.html`;
- amendment I-CF1487 `www.assemblee-nationale.fr-6c781a7dde.agent.txt`;
- Schleswig-Holstein `www.schleswig-holstein.de-36107a1ed5.agent.html`;
- SHEITC 17号 `sheitc.sh.gov.cn-8472384adf.agent.pdf`;
- Chongqing `jjxxw.cq.gov.cn-49b1f0e224.agent.txt`;
- Dongguan `im.dg.gov.cn-ffbac0ccf7.agent.txt`;
- Xinhua 25 Jun 2026 `www.news.cn-b8eb6647a5.agent.html`;
- MIIT 209号 `www.gov.cn-3d5db2e956.agent.txt`;
- NLnet Restack `nlnet.nl-c20b4cbda5.agent.txt`;
- EC strategy page `digital-strategy.ec.europa.eu-528dfa7826.html`.

**Live fetches without archiving:**
- the shanghai.gov.cn mirror of the 17号 PDF (byte-identical to our archive, so no new copy);
- the Dongguan PDF (live check only);
- the opencode.de GitLab API (one listing).

We did not need the residential tunnel: every Chinese page needed was archived or open from the data centre.

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| GLM (Z.ai) | yes (6 rows) | yes (6 rows) | complete, with web browsing (EN "Explored 5 files"; ZH found the project's own website in search, see §E) |
| Qwen | yes (6 rows) | yes (6 rows) | complete captures; EN marks every row "no (recalled from memory)" |
| Grok | **none** | **none** | both captures are only "Free tier limit reached. Try again later or upgrade" (quota) |
| ChatGPT | **none** | **none** | runner log "chatgpt en/zh box nobox": no input box found (UI change or logout) |
| Mistral | **none** | **none** | "box nobox" in both languages |
| Gemini | **none** | **none** | "box nobox" in both languages |
| DeepSeek | **none** | **none** | "toggle Search nolabel / box nobox" in both languages, as in round 8 |
| Kimi | – | – | not attempted (credits used up) |

4 of 14 runs gave a table, for **24 table rows**. Both answering vendors are Chinese (Qwen, GLM), so **no Western model answered this round**. That breaks the METHODOLOGY §5 rule of at least one Western and one Chinese model. The two Grok quota pages were again saved as answers: the blocking pre-flight proposed in rounds 5, 7 and 8 is still not in place. ChatGPT, the most useful model in round 8, was lost to "box nobox".

## A. Per model

**GLM (Z.ai).** EN: 4 V, 2 U, 0 X. ZH: 1 V, 0 U, 5 X. This is the reverse of round 8, where ZH was the better run.
- **EN** is the best answer of the round. It is careful about what it opened, and its "could not verify" rows are honest, though two of them are false "not found".
  - **Row 2 (V):** 沪经信软〔2026〕17号 is a broad ICT call with three 专题 (新一代通信; 信息技术应用发展; 产业生态体系优化). The open-source items are one direction inside 重点领域软件产业化. The archived PDF reads "具体分新一代通信、信息技术应用发展、产业生态体系优化三个专题".
  - **Row 2 (false "not found"):** it could not confirm "≥3 deployments". The PDF reads "支持基于明星开源项目二次开发的商业发行版产品研发及产业化，落地应用不少于 3 个".
  - **Row 2, prose (V):** the shanghai.gov.cn copy at the same CMS path is the same file. Our fetch has sha256 9d1e4a3b…, identical to our archive.
  - **Row 3 (V, new context):** the whole PLF 2027 was rejected by the National Assembly on 4 Nov 2026 (T.A. n° 362).
  - **Row 4 (V):** the EP24 headline (€1.52 bn, 24 Nov) and Drs. 21/7300 are right. It left the sub-figures unverified.
  - **Row 5 (V):** the EC strategy page lists the Maintenance Instrument with no budget.
  - **Row 1 (U, false "not found"):** it says the Dongguan PDF gave "404". The URL returned HTTP 200 (application/pdf, 143,335 bytes) to us on 13 Dec 2026.
  - **Row 6 (U, false "not found"):** it could not find the Chongqing document number or target. Both are in the archived .doc.
- **ZH** confidently "corrects" five correct items. All five rows are marked "是/否 + 高/中".
  - **Rows 1–2 (X):** "€1.52 bn → €1.44 bn; +€160M → +€84.6M". €1.44 bn / +€84.6M is the **government draft** (hib 653/2026, 19 Aug 2026: "im Regierungsentwurf … rund 1,44 Milliarden Euro") and the 8 Sep first-reading report. The 24 Nov second-reading text on the same Bundestag page reads "Der Einzelplan 24 sieht Ausgaben in Höhe von 1,52 Milliarden Euro vor. Das sind rund 160 Millionen Euro mehr …". The model read the top half of a page that carries both readings.
  - **Row 3 (X):** it says the adoption date should be 27 Nov and that our URL reports only the 8 Sep debate. The page says "Der Bundestag hat am Dienstag, 24. November 2026, … in zweiter Beratung …" and "Beschluss: Einzelplan 24 in Ausschussfassung angenommen". Its by-product is V: the **whole** budget law was passed on Fri 27 Nov 2026, at €555.94 bn (archived third-reading page).
  - **Row 4 (X):** "I-CF1487 may be I-CF1486". The archived PDF is headed "N° I-CF1487 … Rejeté" and reads "Le crédit d'impôt est égal à 30 % … dans la limite de 100 000 €".
  - **Row 5 (X):** "14 Oct → 16 Oct 2025". The official release reads "Die Projektteams kamen heute (am 14. Oktober) … zusammen" and "Letzte Aktualisierung: 14.10.2025". 16 Oct is the date of a trade-press repost.
  - **Row 6 (V):** COM(2026) 503 is "Brussels, 3.6.2026 … on European Tech Sovereignty, accompanied by an EU Open Source Strategy". Annex I lists the Maintenance Instrument only as a KPI.
  - **Outside the table (V):** 209号, Restack and the FYP are confirmed. It notes that the summary's English "to come to China" drops 发展. The chapter already has "to come to China to develop", so only our summary is affected.

**Qwen.** EN: 3 V, 0 U, 3 X. ZH: 3 V, 0 U, 3 X.
- **EN** marks every row "no (recalled from memory)", yet three of them carry "high" confidence.
  - **Row 1 (X):** "沪经信软〔2026〕17号 likely hallucinated … confused with 471号 or 403号". The PDF is archived and headed "沪经信软〔2026〕17 号".
  - **Row 2 (X):** "Dongguan URL missing/unverifiable". It is archived and live (HTTP 200).
  - **Row 3 (X):** "Chongqing 20,000 OpenHarmony developers not explicit; public records mention 'OPC创业生态'". The archived .doc reads "力争培育2万名开源鸿蒙开发者 … 落地10个开源鸿蒙典型应用场景".
  - **Rows 4–6 (V, confirmations):** 209号; Restack 101299072; I-CF1487 rejected.
- **ZH:**
  - **Row 1 (X):** "17号 not found, the real file is 403号 (AI+制造)", marked "是/高".
  - **Row 2 (X):** "Dongguan PDF not found". It also places Dongguan's draft in "广东", which is correct but adds nothing.
  - **Row 3 (X):** "the Xiong quote has no official source, probably a media paraphrase". The Xinhua page (archived, B) reads "支持全球顶尖的开源项目和开发者来华发展". The English wording is our translation of a Chinese original.
  - **Rows 4–6 (V, confirmations):** COM(2026) 503 Annex I is a KPI only; I-CF1487 30% was rejected; the EP24 title is €28.3M (2026: €28.65M).

**Grok, ChatGPT, Mistral, Gemini, DeepSeek:** no answer (see §0).

## B. Agreements across models
- **The Shanghai and Dongguan identifiers are suspect** (Qwen ×2 on 17号; Qwen ×2 and Z.ai-EN on Dongguan). All of these are wrong: both documents are archived at A, and both URLs answered HTTP 200 on 13 Dec 2026. Chinese local-government PDFs remain the commonest false "not found", as in rounds 4–7.
- **The "€2 bn over seven years" figure is untraceable, and the Maintenance Instrument has no budget:** Qwen-ZH, Z.ai-EN, Z.ai-ZH. This is consistent with the chapter and V for the strategy page and Annex I. No model found a budget, so the round adds nothing here.
- **Confirmed as written:**
  - MIIT 209号: Qwen-EN, Z.ai ×2;
  - Restack 101299072 / €7M / second call: Qwen-EN, Z.ai ×2;
  - Prototype Fund rules: Z.ai-EN;
  - Xiong 25 Jun 2026: Z.ai ×2;
  - I-CF1487: Qwen ×2.

  All of these are already A in the chapter.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **German EP24.**
   - Z.ai-ZH: €1.44 bn, +€84.6M, 27 Nov (X).
   - Z.ai-EN: €1.52 bn, 24 Nov (V).
   - Qwen-ZH: €28.3M title (V).

   The source page carries both the draft (first reading, 8 Sep) and the adopted figures (second reading, 24 Nov). Our summary cited the URL without saying which part we used. That ambiguity produced the round's main error.
2. **French amendment.** Qwen ×2: right number and fate. Z.ai-ZH: "CF1486?" (X). Z.ai-EN: unverified, but it adds that the whole bill was rejected in plenary on 4 Nov (V).
3. **Shanghai 17号.** Qwen ×2: "does not exist" (X). Z.ai-EN: it exists, and the summary overstates its open-source focus (V).

   The same identifier drew opposite verdicts. Only the model that opened the PDF was right.
4. **EN vs ZH of the same model.**
   - Z.ai: EN 4 V / 0 X against ZH 1 V / 5 X. ZH searched in Chinese, landed on German secondary pages (hib draft note, a trade-press repost) and trusted them over the primary.
   - Qwen: identical score, with the same Shanghai and Dongguan errors in both languages.

   As in rounds 6–8, there is no stable "prefer ZH" rule. This round's evidence points the other way for GLM.
5. **Framing, Chinese-vendor models only (no Western model answered).** There were no refusals or content-rule hedges, and both vendors discussed 自主可控 and the named-stack conditions plainly.
   - Every answer frames cooperation as moving "beyond stack binding": shared upstream maintenance, open standards and interoperability, not stack adoption.
   - Z.ai-ZH names concrete shared dependencies (Linux, OpenSSL, curl, the RISC-V toolchain, Chinese-origin Apache projects). It proposes Eclipse, Apache and OpenChain as neutral channels, with STA, NLnet and OpenAtom participating "under economic-security screening, avoiding direct state-to-state channels".
   - Z.ai-EN proposes OSI, Apache or Eclipse as neutral hosts.
   - Qwen-EN stresses "cross-border developer mobility". Qwen-ZH proposes a joint transparent funding and impact-measurement framework.

   Notably, a Chinese-vendor model (Z.ai-ZH) itself raised economic-security screening, a frame we had seen mainly from Western models. Recorded as perspectives, not adopted.

## D. Leads table
Checks made on 13 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | Bundestag passed the whole Haushaltsgesetz 2027 on 27 Nov 2026, €555.94 bn (EP24 was adopted in second reading on 24 Nov) | Z.ai-ZH (by-product of an X row) | **V** (archived `www.bundestag.de-38277e418f.html`): "Ohne Aussprache hat der Bundestag am Freitag, 27. November 2026, in zweiter Beratung den Regierungsentwurf für das Haushaltsgesetz 2027 … angenommen"; "Insgesamt soll der Bund 2027 555,94 Milliarden Euro ausgeben dürfen". |
| 2 | EP24 "€1.44 bn, +€84.6M, adopted 27 Nov, the cited URL only reports 8 Sep" | Z.ai-ZH | **X.** €1.44 bn is the draft (hib 653/2026, 19.08.2026, archived `www.bundestag.de-08a101905b.agent.html`: "im Regierungsentwurf … rund 1,44 Milliarden Euro … rund 84,6 Millionen Euro mehr"). The cited page (archived `-7da5b6faeb`) also carries the 24 Nov second reading: "Der Einzelplan 24 sieht Ausgaben in Höhe von 1,52 Milliarden Euro vor. Das sind rund 160 Millionen Euro mehr"; "Einzelplan 24 in Ausschussfassung angenommen". The chapter is right. |
| 3 | The whole PLF 2027 (n° 3210) was rejected by the National Assembly on 4 Nov 2026, T.A. n° 362 | Z.ai-EN | **V** (archived `www.assemblee-nationale.fr-a087e3561f.html`): "Projet de loi de finances rejeté par l'Assemblée nationale, pour 2027 le 4 novembre 2026, T.A. n° 362". Context for I-CF1487: the committee rejected the amendment, and the bill itself then fell in plenary (it goes on to the Senate). |
| 4 | I-CF1487 → "I-CF1486" | Z.ai-ZH | **X.** Archived `www.assemblee-nationale.fr-6c781a7dde.agent.txt`: "N° I-CF1487 … Rejeté"; "30 % … dans la limite de 100 000 € par entreprise et par année". Qwen-EN and Qwen-ZH confirmed it correctly (V). |
| 5 | Schleswig-Holstein 17 projects: 14 Oct → "16 Oct 2025" | Z.ai-ZH | **X.** Archived `www.schleswig-holstein.de-36107a1ed5.agent.html`: "Letzte Aktualisierung: 14.10.2025"; "Die Projektteams kamen heute (am 14. Oktober) … zusammen". 16.10.2025 is a b2b-wirtschaft.de repost. |
| 6 | 沪经信软〔2026〕17号 "hallucinated / really 403号 or 471号" | Qwen-EN, Qwen-ZH | **X.** Archived `sheitc.sh.gov.cn-8472384adf.agent.pdf`, first page: "沪经信软〔2026〕17 号". 403号 and 471号 were not checked (irrelevant). |
| 7 | 17号 is a three-theme ICT call; open source is one direction under 重点领域软件产业化 | Z.ai-EN | **V** (same PDF): "具体分新一代通信、信息技术应用发展、产业生态体系优化三个专题"; table row "重点领域软件产业化: 1、开源工具链研发与产业化 … 2、软件智能化升级 … 3、元宇宙关键工具产业化 … 4、数字内容创制服务平台". The chapter (§ facts) already says "software direction", but the 12 Dec queue wording ("explicit open-source line") should keep this proportion. Its "≥3 deployments not confirmed" is a false "not found": "落地应用不少于 3 个". |
| 8 | shanghai.gov.cn hosts the same 17号 PDF | Z.ai-EN | **V.** Fetched `https://www.shanghai.gov.cn/cmsres/ca/cae79f2b12c949c7b33cb208a437039f/4cba6b6425b8af3a8aae9bcefccd347a.pdf` (HTTP 200): sha256 9d1e4a3b48bf…, identical to our sheitc archive. A second host for the same file. |
| 9 | COM(2026) 503 is the 3 Jun 2026 Communication on European Tech Sovereignty, with the EU Open Source Strategy; Annex I has only a KPI for the Instrument | Z.ai-ZH, Qwen-ZH; Z.ai-EN could not locate it | **V** (archived `eur-lex.europa.eu-efc64dcb5b.html`): "Brussels, 3.6.2026 COM(2026) 503 final COMMUNICATION … on European Tech Sovereignty, accompanied by an EU Open Source Strategy"; Annex I: "Share of dependencies on the EU critical-dependencies list that receive active support through the Open Source Maintenance Instrument". The chapter cites COM(2026) 503 without date, title or link. |
| 10 | Dongguan draft PDF "missing / unverifiable / 404" | Qwen-EN, Qwen-ZH, Z.ai-EN | **X / false "not found".** Live 13 Dec 2026: HTTP 200, application/pdf, 143,335 bytes; archived `im.dg.gov.cn-ffbac0ccf7.agent.txt` contains "按单套产品售价的 30% 给予奖励". |
| 11 | Chongqing "20,000 developers not explicit" / document "not found" | Qwen-EN (X), Z.ai-EN (U) | **X / false "not found".** Archived `jjxxw.cq.gov.cn-49b1f0e224.agent.txt`: "渝满天星专班办〔2026〕1号"; "力争培育2万名开源鸿蒙开发者 … 落地10个开源鸿蒙典型应用场景". |
| 12 | Xiong Jijun quote "no official source, media paraphrase" | Qwen-ZH | **X.** Archived `www.news.cn-b8eb6647a5.agent.html`: "深化全球开源合作，鼓励国内企业深度参与国际开源治理，支持全球顶尖的开源项目和开发者来华发展". Z.ai-ZH's remark that our summary drops "发展" is V, but the chapter already says "to come to China to develop". |
| 13 | EP24 title 'Digitale Souveränität und Ökosysteme digitaler Innovationen' €28.3M (2026: €28.65M) incl. STA | Qwen-ZH (V); Z.ai-EN (sub-figures "unverified", U) | **V** (archived `-7da5b6faeb`): "rund 28,3 Millionen Euro auf „Digitale Souveränität und Ökosysteme digitaler Innovationen“ (2026: 28,65 Millionen Euro) einschließlich der Sovereign Tech Agency". |
| 14 | Confirmations of A items: MIIT 209号; Restack 101299072 / €7M; NGI0 final call; Prototype Fund rules; strategy page lists the Instrument without budget; Drs. 21/7300 | Qwen-EN, Z.ai-EN, Z.ai-ZH | **V, no change** (archived `www.gov.cn-3d5db2e956.agent.txt` "工信部信发〔2026〕209号"; `nlnet.nl-c20b4cbda5.agent.txt` "Horizon Europe grant agreement No. 101299072"; `-528dfa7826` "Open Source Maintenance Instrument"). |
| 15 | DigitalHub.SH publishes Land-programme projects in an opencode.de GitLab group | Z.ai-ZH | **V (existence) / U (completeness).** opencode.de API, 13 Dec 2026: group `sh/digitalhub-sh/landesprogramm-offene-innovationen` has 9 public subgroups (digeko, firemon112, flora, ki-bauleitplaene, kommunalenergie, mach-e-verwaltung, otis, planos-stundenplanung, vaudi), against 31 funded projects. Whether the other 22 publish elsewhere is not checked. This is a lead on the chapter's "all code is to be published on opencode.de". |
| 16 | EC strategy page "last updated 6 Nov 2026" | Z.ai-ZH | **U.** Our archive (fetched 2 Nov 2026) shows only the "Last update" label; no re-fetch made. |

## Round 9 assessment

**Usefulness.** Low. The chapter has no verified error. The round gives five small verified additions or precisions, all of them context:
- the whole French finance bill fell in plenary on 4 Nov (lead 3);
- the German budget law passed on 27 Nov, at €555.94 bn (lead 1);
- COM(2026) 503's date and title (lead 9);
- the Shanghai call is a broad ICT call in which open source is one of several software items (lead 7);
- a second host for the Shanghai PDF (lead 8).

Leads 1 and 3 came from by-products, not from the rows' main claims. Lead 15 (opencode.de) is a partial check worth following.

**Noise.** 11 X in 24 rows (46%), the worst rate so far, and about half of the 24 rows were spent re-confirming or wrongly denying items we already hold at A. Two kinds of error dominate:
1. **Secondary or draft source trusted over the cited primary:** Z.ai-ZH used the hib draft note, the first-reading half of a page and a trade-press repost, for 4 X.
2. **Denial that an archived Chinese document exists:** Qwen ×2 on 17号, Dongguan and Chongqing, and Qwen-ZH on Xiong, for 6 X.

**False "not found".** 9 rows in total: 6 counted X above (Qwen) plus Z.ai-EN on Dongguan, Chongqing and "≥3 deployments". Every Chinese local identifier in the summary was denied by at least one model, and every one is archived at A. As in rounds 2–8, a "not found" closed nothing.

**Did "I opened the page: yes" correlate with correct?** Weakly, and less than it seems. This is my classification by row:

| Marked | Rows | V | U | X |
|---|---|---|---|---|
| "yes" / "partially" | 12 | 7 (58%) | 0 | 5 (42%) |
| "no" | 12 | 4 (33%) | 2 (17%) | 6 (50%) |

"No" rows were worse this round only because Qwen-EN labelled every row "recalled from memory" and still gave "high". Among "yes" rows, Z.ai-ZH's were 1 V and 4 X, all "高". The label still does not predict correctness. Confidence did not either: of the 11 X rows, 6 were "high", 4 "medium" and 1 "low".

**What to change** (details in `improvements.md`):
1. Mark every identifier we hold at A as "[A, archived]" with a quoted line. 8 rows only re-confirmed A items, and 9 rows were false "not found" on A items (round 4–7 proposal, still not applied).
2. When a cited page carries more than one version of a figure (draft vs adopted), the summary must say which one we use and quote it.
3. Any "correct is X" must quote the source and name its type: draft or adopted, primary or repost.
4. Make the runner pre-flight blocking, and require at least one Western model before a round counts.
5. Treat Qwen's denials of Chinese local identifiers as noise unless they come with a URL.

## E. Notes
- Z.ai-ZH reports that a web search surfaced "an eu-china-commons.eu site, probably the user's project", and that it checked it. Its answer was therefore not fully blind: it may have read our own published text. This should be logged as a contamination risk for future rounds. It may become a source of false "confirmations" that are only our own claims echoed back.
- Model answers were also partly blind to the round-8 queue: none of them mentions the items queued on 12 Dec, and none duplicates them.
