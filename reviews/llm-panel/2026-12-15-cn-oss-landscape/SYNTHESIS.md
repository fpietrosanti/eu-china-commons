# Synthesis: LLM panel round 11 on CN-OSS-LANDSCAPE (15 Dec 2026)

Everything here is level D. Model answers are leads, not facts (METHODOLOGY §4–5). Only items labelled V were checked by us on 15 Dec 2026, against a page we fetched or an archived copy.

- **Prompt:** `protocols/llm-panel/cn-oss-landscape-{en,zh}.txt` (prompt v3). It sends an 8-bullet summary of `docs/CN-OSS-LANDSCAPE.md` (rankings, AI models, stars, contributors, platforms, migration, Gitee/ASF, official aggregates). It asks for a ranked table of at most 6 rows with these columns: wrong/missing/disputed item; identifier; "I opened the page"; confidence. Wrong identifiers come first. The round had no mission question.
- **Chapter:** `docs/CN-OSS-LANDSCAPE.md` (research note of 3 Nov 2026, Updates to 10 Dec 2026).
- **Answers:** `reviews/llm-panel/2026-12-15-cn-oss-landscape/` (11 files; 8 with a table).

Check labels:
- **V**: verified on a page we fetched or an archived copy (quote given).
- **R**: reported by a third party we fetched.
- **U**: could not verify, or the model gave no checkable claim. This includes the models' own "cannot verify" rows.
- **X**: the model's claim is wrong or invented (reason given).

**Pages archived this round** with `tools/archive_sources.sh` into `sources/archive/` (all direct, HTTP 200):
- `huggingface.co-d556a48bac.html`: HF "State of Open Models: Summer 2026" (14 Aug 2026);
- `huggingface.co-e093bb0035.html`: HF "State of Open Source on Hugging Face: Fall 2026" (30 Nov 2026);
- `huggingface.co-dbb2285f26.html`: HF blog "Welcome Qwen 4" (4 Dec 2026);
- `huggingface.co-14b03144c3.html`: commit log of `Qwen/Qwen4-35B-A3B` (JSON);
- `paper.people.com.cn-6d3a60cd29.html`: People's Daily print edition, 21 Nov 2026, the original of the Guangming relay;
- `english.cctv.cn-2d414e9602.html`: CCTV English, 30 Jul 2026;
- `docs.gitcode.com-c94e8d3bbf.html`: AtomGit/GitCode "About Us" (development history);
- `gitcode.com-a5419356b5.html`: "GitCode 平台升级公告" (discussion #11, 20 Nov 2025);
- `news.gitcode.com-7f2bc93ec4.html`: GitCode October 2025 report (13 Nov 2025);
- `blogs.eclipse.org-ef99a69e05.html`: Eclipse blog on the Florence OpenHarmony Technical Conference.

**Already archived and re-read:**
- COSR25 `data.md` (`raw.githubusercontent.com-c41cdff447.agent.md`) and `ossAI.md` (`-744d473f33`);
- `huggingface.co-2559f45fe3.agent.json` (Qwen4 model API);
- `m.gmw.cn-9aa93ed68b.agent.html`;
- `gitee.com-ac95eed23d.res.html` (Gitee About page);
- `www.openatom.org-e263f5e610.html` (OpenAtom, 21 Nov 2025);
- `www.eventbrite.com-2d3a9f7cd4.agent.html` (Prague);
- `blogs.eclipse.org-1bdd1d7b6f.agent.html` (Paris forum).

**Live fetches without archiving:**
- GitHub API for `deepseek-ai/deepseek-harness` and `kaiyuanshe/2025-China-Open-Source-Report`;
- the live `gitee.com/about_us`;
- `kaiyuanshe.github.io/.../en/preface`;
- `blog.github.com/...octoverse...` (serves the same Octoverse text);
- `baike.baidu.com/en/item/AtomGit/2993770` (it answered from the data centre).

**Not reachable or not found:**
- `huggingface.co/blog/huggingface/state-of-os-hf-summer-2026`: HTTP 404. The Summer report lives at `/blog/state-of-open-models-summer-2026`, the URL Mistral-ZH gave.

The residential tunnel was not needed. Every Chinese page answered from the data centre or was already archived.

## 0. Coverage: which models answered

| Model | EN | ZH | Note |
|---|---|---|---|
| ChatGPT | yes (6 rows) | yes (6 rows) | first ChatGPT pair since round 9; web search with citations |
| Qwen | yes (6 rows) | yes (6 rows) | complete captures in both languages |
| GLM (Z.ai) | yes (6 rows) | **no table** | ZH capture ends during research ("Check AtomGit about page and openeuler/kernel repo"). The runner logged it as "saved" (7,553 chars). It was captured before the answer was written |
| Mistral | **none** | yes (6 rows) | runner log "mistral en box nobox" |
| Gemini | **no answer** | yes (6 rows) | EN capture holds only the prompt and "Auto … Fai l'upgrade", the same failure as Gemini-ZH in round 10. ZH says "本环境仅有网页搜索工具，无法直接打开完整网页" |
| Grok | **no answer** | yes (6 rows) | EN capture is "Free tier limit reached. Try again later or upgrade" |
| DeepSeek | **none** | **none** | "toggle Search nolabel / box nobox" in both languages, the fourth round running |
| Kimi | – | – | not attempted (credits used up) |

8 of 14 runs gave a table, for **48 table rows**. Western vendors (ChatGPT, Mistral, Gemini, Grok) and Chinese vendors (Qwen, GLM) both answered, so the METHODOLOGY §5 diversity rule is met. Of the Chinese vendors, only Qwen answered in both languages.

## A. Per model

Counts are rows V / U / X.

**ChatGPT.** EN 5/0/1. ZH 5/1/0. This was the most useful pair of the round. It is the only model that read the COSR25 data chapter at table level, and it quoted the right sections.
- **ZH row 4 (V, addition).** It gave the full COSR25 Table 2.5 country split: China-led projects CN 79.14%, US 6.27%, Germany 1.35%; US-led projects US 38.21%, CN 7.81%, Germany 6.84%. Lead 1 has the archive quote.
- **EN row 5 (V, addition).** Among 2025 OSPP (开源之夏) projects, GitHub hosts 307, Gitee 86 and AtomGit 30 (COSR25 §4.2.1). The EN wording "Gitee's 14 million registered members … confirmed" is loose: the page says "开发者" (lead 6).
- **EN row 2 (V, addition).** The Spring 2026 Hugging Face report "has since been superseded by the Fall 2026 edition". This is true: the Fall report is dated 30 Nov 2026 and gives "over 180k" Qwen derivatives.
- **ZH row 1 (V, framing).** COSR25 Table 3.7 names OpenAtom Foundation as the initiating organisation. The report text reads "由开放原子开源基金会发起的 OpenHarmony". The chapter's "seeded by Huawei" is therefore not a COSR25 statement, although it cites [COSR25].
- **ZH row 6 and EN row 6 (V).** The Guangming piece is a People's Daily article, and it explains that model 开源 "更多指的是'开放权重'".
- **EN row 3 (X).** It gave the "case-sensitive" identifier as `DeepSeek-ai/DeepSeek-Harness` and could not verify 290,592 stars, the creation date or the MIT licence. The GitHub API returns `full_name: deepseek-ai/deepseek-harness`, `created_at: 2026-08-13T11:56:32Z` and `license: MIT`. The stars are in our 4 Dec archive.
- **Minor slips:**
  - EN cites "Table 3.5" for the project ranking, but 3.5 is the company table (projects are 3.7 and 3.9).
  - ZH says the Gitee page "明确写有超过1400万注册会员", but the page says "开发者超过 1400万".

**Qwen.** EN 4/1/1. ZH 5/0/1. This was its first complete pair in several rounds. It gave the round's date-kind leads but also one invented correction.
- **EN row 1 (X).** "The report was actually released in 2025", citing Baidu Baike. The report covers 2025. The GitHub repository was created on 13 Apr 2026, so the report cannot date from Jun 2025.
- **EN row 2 (V, date kind).** "Qwen4 release 4 Dec, not 3 Dec". The HF blog reads "Published December 4, 2026". The model repo was created at 2026-12-03T02:45 UTC, and its first commits run from 15:29 to 16:54 UTC on 3 Dec, which is 4 Dec in Beijing time. Both dates are right, for different events (lead 4).
- **EN row 3 and ZH row 1 (V, date kind).** AtomGit–GitCode "Nov 2025, not Oct". The OpenAtom release of 2025-11-21 announces the launch of the merged platform ("此次升级将AtomGit与GitCode深度融合"). The chapter's Oct 2025 is the 28 Oct announcement (lead 5).
- **ZH row 2 (X).** "AtomGit >13 m lacks official support; public reports say 11–12 m." Its own source, CCTV of 30 Jul 2026, is older than the operator's Nov 2026 figure we archive. That makes the CCTV page a by-product (lead 3): it dates the 10 bn downloads figure to July 2026.
- **ZH row 3 (V).** deepseek-harness has passed 295k stars: 295,107 on 15 Dec (API).
- The remaining rows confirm items we already hold at A.

**Mistral (ZH only).** 3/3/0. Honest about what it opened, with no X.
- **Row 6 (V, correction).** "Gitee 页面写的是'开发者超过1400万'而非'注册会员'". Both our archive and the live page read "开发者超过 1400万，托管项目超过 4000 万". The chapter's "over 14 million registered members" is not on the page (lead 6).
- **Row 3 (V, addition).** It pointed to the HF Summer 2026 report, with the correct URL, for "约15万衍生模型". The page gives "Qwen-based models now account for 151,448 derivatives on the Hub, 2.6× Meta's total footprint".
- **Row 5 (V, date kind).** Oct 2025 was the "AtomGit 全新升级发布会", and the GitCode upgrade notice is dated 2025-11-20. Both pages confirm this.
- **Rows 1, 2 and 4 (U).** These are false "not found" rows on A-level COSR25 items: exact OpenRank values, the Qwen 20% ("出处存疑"; it is in `ossAI.md`), and star counts.

**GLM (Z.ai, EN only).** 2/3/1.
- **Row 2 (V).** The official wording is "deep integration and upgrade" on 28 Oct 2025, not a merger. The AtomGit docs read: "On October 28, 2025 … GitCode, together with the OpenAtom Open Source Foundation and other ecological partners, has promoted the deep integration and upgrade of GitCode and AtomGit".
- **Row 1 (X).** "AtomGit >13 m is overstated; Baidu Baike says more than 11 million." Baike reads "As of 2026 … more than 11 million registered users. As of the end of May 2026, 1,072 … G-Star". That is a mid-2026 figure. The operator's 20–21 Nov 2026 figure (archived `gitcode.csdn.net-c6bb22b051`) is later.
- **Rows 3–5 (U).** These are false "could not extract" rows for OpenRank values, download shares and 79.14%/38.21%. All are in `data.md`/`ossAI.md`, which it did not open.

**Gemini (ZH only).** 2/4/0. It said it could not open pages, and every row is "否".
- **Row 3 (V, citation).** It found the People's Daily print URL `paper.people.com.cn/rmrb/pc/content/202611/21/content_30192380.html`. That is the original of our Guangming relay, and it carries the same "119.1万亿词元 … 连续29周" and "累计下载量突破100亿次".
- **Row 1 (U).** "Qwen4-Max is API-only." Not on the HF Qwen4 blog we fetched.
- **Rows 4–6 (U).** One is a false "not found" on 79.14%. Another asks for an EU dimension without naming an identifier.

**Grok (ZH only).** 5/1/0. Its best row is a date precision.
- **Row 5 (V).** The Florence conference was "实际9月". The Eclipse blog reads "Date: September 3, 2025 … Location: Palazzo degli Affari, Florence, Italy".
- **Rows 1, 2 and 4 (V).** Qwen4 blog 4 Dec; harness ~295k; Summer report ~151k.
- **Row 6 (U).** "Some sources say 1350万/3600万" for Gitee; it gave no identifier.

**DeepSeek, Mistral-EN, Gemini-EN, Grok-EN, Z.ai-ZH:** no usable answer (see §0).

## B. Agreements across models
- **The Qwen4-35B-A3B date is disputed (4 Dec):** Qwen-EN, Grok-ZH, ChatGPT-ZH (outside the table) and Mistral-ZH (outside the table). The 4 Dec is the HF blog and Beijing date. Our 3 Dec is the UTC repo date. This is a date-kind question, not an error (lead 4).
- **"Merged with GitCode, Oct 2025" is imprecise:** Z.ai-EN, Qwen-EN, Qwen-ZH and Mistral-ZH. Three dated events exist: the 28 Oct 2025 announcement, the 20 Nov 2025 account and data merger notice, and the 21 Nov 2025 launch (lead 5).
- **Star counts are snapshots, and deepseek-harness now has about 295k:** ChatGPT ×2, Qwen-ZH, Gemini-ZH and Grok-ZH (V, 295,107).
- **Newer Hugging Face reports exist:** ChatGPT-EN (Fall 2026), Mistral-ZH and Grok-ZH (Summer 2026). The chapter cites only Spring 2026 (lead 2).
- **Confirmed as written:** HF 41%/113k, Octoverse 12.4 M, the Guangming 10 bn / 29 weeks, the Gitee closure of openeuler/kernel, and the COSR25 numbers (ChatGPT ×2). These confirmations used about 12 rows.

## C. Disagreements, EN vs ZH, framing (perspectives)
1. **Same item, opposite verdicts.**
   - **AtomGit users.** ">13 m overstated" (Z.ai-EN, Qwen-ZH, both X) against "unverified" (ChatGPT, Gemini). The deniers used mid-2026 figures (Baike, CCTV July) against a Nov 2026 figure. This is the round-8 "older edition" error again.
   - **COSR25 values.** "Confirmed in data.md" (ChatGPT ×2, V) against "not extractable" (Z.ai-EN, Mistral-ZH, Gemini-ZH). Only the answers that opened `data.md` were right.
2. **EN vs ZH of the same model.**
   - ChatGPT: ZH was more specific. It gave the table cell values, the People's Daily attribution and the Table 3.7 initiating organisation. EN was more conceptual (OSAID, metric definitions) and had the one X.
   - Qwen: ZH 5 V / 1 X against EN 4 V / 1 X. EN's X was the invented "2025 release". ZH's X was a stale figure.
   - No other model has both languages this round.
3. **Framing.**
   - **Western-vendor answers.** ChatGPT and Gemini put the conceptual critique first: open weights ≠ OSI open source, and OpenRank ≠ use. ChatGPT-ZH asked to separate Huawei's role from OpenAtom governance. ChatGPT and Gemini-ZH also said the summary lacks an EU dimension (Germany, France, Czechia; Eclipse/OW2).
   - **Chinese-vendor answers.** Qwen and Z.ai-EN worked almost only on identifiers and dates of Chinese platforms (AtomGit merger, user counts). They did not question the state framing (MIIT data, "national AI open-source community").
   - Both are perspectives. Notably, the People's Daily article itself makes the open-weights distinction ("与软件'公开源代码'的字面意义不同，模型开源更多指的是'开放权重'"). On this point the official Chinese framing and the Western critique agree.
4. There were no refusals or content-rule hedges.

## D. Leads table
Checks made on 15 Dec 2026. "Models" lists the answers that raise the lead.

| # | Lead | Models | Check status |
|---|---|---|---|
| 1 | COSR25 Table 2.5 country split. **China-led:** CN 79.14%, US 6.27%, CA 1.59%, **DE 1.35%** (#4), SG 1.31%. **US-led:** US 38.21%, CN 7.81%, **DE 6.84%**, GB 5.92% | ChatGPT-ZH (full); ChatGPT-EN (asks for the EU split) | **V** (archived `raw.githubusercontent.com-c41cdff447.agent.md`, §2.2.5): "中国项目仍以内循环为主：本土贡献高达 79.14%，海外贡献整体微弱，仅美国（6.27%）、加拿大（1.59%）等少数国家有微量参与"; the table row "4 德国 DE 427.91 1.35%"; US side "3 德国 DE 21,472.93 6.84%". The table caption says "2025", the text says 2024. Germany is the first EU country in both lists. |
| 2 | Newer Hugging Face reports supersede Spring 2026: Summer 2026 (Qwen 151,448 derivatives) and Fall 2026 (Qwen ">180k") | ChatGPT-EN (Fall); Mistral-ZH, Grok-ZH (Summer, ~150–151k) | **V.** Summer (archived `huggingface.co-d556a48bac.html`, "Published August 14, 2026"): "Qwen-based models now account for 151,448 derivatives on the Hub, 2.6× Meta's total footprint"; also "Of 178 Chinese releases above 20B parameters this year, 59% carry Apache 2.0 and 22% carry MIT", and "Kimi K3 and Qwen 3.8 2.4T starting to include some non-commercial restrictions and revenue share requirements". Fall (archived `-e093bb0035`, "Published November 30, 2026"): "Qwen remains the most popular model for builders to create derivatives on top of, with now over 180k derivatives"; "The majority of the most-liked open models now come from labs based in China". The Fall report gives no new download-share figure to replace 41%. |
| 3 | The 10 bn cumulative downloads figure was already reported in July 2026, not first in Nov 2026 (by-product of an X row) | Qwen-ZH (CCTV URL, cited for AtomGit users) | **V/B** (archived `english.cctv.cn-2d414e9602.html`, 30 Jul 2026): "Cumulative worldwide downloads of Chinese open-weight large language models have surpassed 10 billion, while domestic platforms such as AtomGit have attracted over 11 million registered users, according to the People's Daily on July 24." The chapter's "Aggregate indicators for Nov 2026" should say the milestone predates November. |
| 4 | Qwen4-35B-A3B was published 4 Dec, not 3 Dec | Qwen-EN, Grok-ZH, ChatGPT-ZH, Mistral-ZH | **V (date kind), not an error.** HF API: `createdAt 2026-12-03T02:45:46Z`; commit log (archived `-14b03144c3`): "2026-12-03T15:29:25 init commit" … "16:54:33 update tokenization_qwen4.py"; HF blog (archived `-dbb2285f26`): "Published December 4, 2026". Our 3 Dec is the UTC repo date; 4 Dec is the announcement and Beijing date. |
| 5 | AtomGit–GitCode "merger, Oct 2025" is imprecise: a "deep integration" announced 28 Oct 2025, an account/data merger notice on 20 Nov 2025 and the launch on 21 Nov 2025 | Z.ai-EN (28 Oct, wording); Qwen-EN, Qwen-ZH (Nov, 21 Nov); Mistral-ZH (Oct event + 20 Nov notice) | **V.** docs.gitcode.com (archived `-c94e8d3bbf`): "On October 28, 2025 … promoted the deep integration and upgrade of GitCode and AtomGit". GitCode notice #11 (archived `gitcode.com-a5419356b5`, "Nov 20, 2025"): "我们将对GitCode及AtomGit进行全面融合，此次融合的核心是实现GitCode与AtomGit两个平台的数据同步与账号整合". OpenAtom (archived `www.openatom.org-e263f5e610`, 2025-11-21): "正式宣布新一代AtomGit平台完成全面升级并上线运行。此次升级将AtomGit与GitCode深度融合". By-product: GitCode alone had "770万+" developers at end-Oct 2025 (archived `news.gitcode.com-7f2bc93ec4`). |
| 6 | Gitee's About page says 14 m "developers", not "registered members" | Mistral-ZH (Grok-ZH and ChatGPT-ZH say "members") | **V.** Archived `gitee.com-ac95eed23d.res.html` and the live page, 15 Dec: "Gitee（码云）… 代码托管·协作开发平台，开发者超过 1400万，托管项目超过 4000 万". The string "注册会员" / "registered members" does not occur. The chapter's §2 table and its 29 Nov Update both say "registered members". |
| 7 | COSR25 attributes OpenHarmony and openEuler to OpenAtom as initiating organisation; "Huawei-seeded" is not a COSR25 statement | ChatGPT-ZH (ChatGPT-EN: distinguish Huawei's role from governance) | **V** (archived data.md, Table 3.7): "1 OpenHarmony 60,089.18 6,487 OpenAtom Foundation 中国"; text: "由开放原子开源基金会发起的 OpenHarmony"; "两者均源自开放原子开源基金会". Finding 1 cites [COSR25] for "seeded by Huawei". The Huawei origin needs its own source. |
| 8 | 2025 OSPP projects by platform: GitHub 307, Gitee 86, AtomGit 30 | ChatGPT-EN | **V** (data.md §4.2.1): "大部分社区均托管于 GitHub（307 个）、Gitee（86 个）、AtomGit（30 个）等代码托管平台上。值得注意的是，AtomGit 平台在快速崛起，明显挤压了 Gitee 的项目数量". |
| 9 | People's Daily print original of the Guangming relay | Gemini-ZH (URL); ChatGPT-ZH ("原文来源标注为《人民日报》") | **V** (archived `paper.people.com.cn-6d3a60cd29.html`, 21 Nov 2026): "11月9日至15日，全球开源模型聚合平台OpenRouter上中国模型的周调用量为119.1万亿词元，连续29周稳居全球首位。工业和信息化部数据显示，我国人工智能开源大模型全球累计下载量突破100亿次". Citation upgrade from a relay to the original. |
| 10 | The People's Daily piece itself says model "open source" mostly means open weights | ChatGPT-EN, ChatGPT-ZH; Gemini-ZH (framing) | **V** (same page): "与软件'公开源代码'的字面意义不同，模型开源更多指的是'开放权重'". |
| 11 | The first OpenHarmony global conference in Florence was in September 2025 (3 Sep) | Grok-ZH; Mistral-ZH ("Florence unconfirmed"; Prague 3 Oct 2026) | **V.** Eclipse blog (archived `blogs.eclipse.org-ef99a69e05`): "Date: September 3, 2025 … Location: Palazzo degli Affari, Florence, Italy". Eventbrite (archived): "OpenHarmony Technical Conference(Global) … Saturday, October 3 … 布拉格老城希尔顿酒店". Our own by-product search found that EU-CN-COOPERATION-MAP also records an OpenHarmony Tech Forum in Paris (May 2026, alongside GOSIM). CN-OSS Finding 6 does not mention it. |
| 12 | deepseek-harness now about 295k stars | Qwen-ZH, Gemini-ZH, Grok-ZH | **V** (GitHub API 15 Dec): `stargazers_count 295107`, `forks_count 37114`, `has_issues false`. Already queued (292,960 on 10 Dec); no new proposal. |
| 13 | Case-sensitive identifier is `DeepSeek-ai/DeepSeek-Harness`; stars, date and MIT "could not be verified" | ChatGPT-EN | **X.** API `full_name: deepseek-ai/deepseek-harness`, `created_at 2026-08-13T11:56:32Z`, `license MIT`. |
| 14 | COSR25 was released in 2025, not 2026 | Qwen-EN | **X.** Repo `kaiyuanshe/2025-China-Open-Source-Report` created 2026-04-13 (API). The report covers 2025; ithome 0/968/251 (archived) carries the June 2026 launch. |
| 15 | AtomGit >13 m users overstated (11 m or 11–12 m) | Z.ai-EN (Baike), Qwen-ZH (CCTV) | **X** as a correction. Baike: "As of 2026 … more than 11 million registered users. As of the end of May 2026…". CCTV: People's Daily of 24 Jul. Both predate the Nov 2026 operator figure (archived `gitcode.csdn.net-c6bb22b051`, C). The chapter's series (10.87 m Apr → 11 m Jul → 13 m Nov) is consistent. |
| 16 | COSR25 OpenRank values, Qwen 20%, 79.14%/38.21% "not found / not extractable" | Z.ai-EN ×3, Mistral-ZH ×2, Gemini-ZH ×1 | **U / false "not found".** All are in data.md / ossAI.md (A, archived 29 Nov). |
| 17 | Qwen4-Max is API-only | Gemini-ZH | **U.** Not on the HF Qwen4 blog; no identifier given. |
| 18 | Gitee also reported as "1350万/3600万" elsewhere | Grok-ZH | **U.** No identifier given. |
| 19 | deepseek-harness creation date "slightly uncertain" | Qwen-EN | **U → our A stands** (API `2026-08-13T11:56:32Z`). |
| 20 | Need an EU comparison (Eclipse, OW2, EU OSPOs) | Gemini-ZH | **U** (no identifier). This is partly answered by lead 1 (Germany 1.35% / 6.84%) and by EU-CN-COOPERATION-MAP. |
| 21 | Confirmations: HF 41% / 113k, Octoverse 12.4 M (Sept 2026), Gitee openeuler/kernel → AtomGit, Guangming URL, COSR25 repo URL | ChatGPT ×2, Qwen ×2, Z.ai-EN, Grok-ZH, Mistral-ZH | **V, no change.** |

## Round 11 assessment

**Usefulness.** Medium. The chapter has no verified factual error in its numbers. The round gave two wording corrections, two date precisions and three additions with an EU angle.
- **Wording corrections:**
  - Gitee says "developers", not "registered members" (lead 6).
  - "Huawei-seeded" is attributed to COSR25, but COSR25 says OpenAtom-initiated (lead 7).
- **Date precisions:**
  - The 10 bn milestone was already reported in July 2026 (lead 3).
  - The AtomGit integration has three dates: 28 Oct, 20 Nov and 21 Nov 2025 (lead 5).
  - The Qwen4 date-kind note (lead 4) and the Florence date (lead 11) are smaller.
- **Additions with an EU angle:**
  - Germany's 1.35% share of contributions to China-led projects against its 6.84% of US-led ones. This is the most relevant number for EU–China cooperation that the chapter lacks (lead 1).
  - The Summer and Fall 2026 Hugging Face reports: 151k → 180k Qwen derivatives, the licence mix of Chinese releases, and the first non-commercial terms (lead 2).
  - The OSPP platform split (lead 8).

As in round 10, one useful find came from a by-product. Qwen-ZH's wrong "AtomGit 11–12 m" row cited the CCTV page that dates the 10 bn figure to July.

**Noise.** 4 X in 48 rows (8%), the lowest so far (19% in round 10). About 12 rows confirmed A-level items, and 6 rows were false "not found" on COSR25 figures we hold at A (lead 16). In all, 18 of 48 rows (38%) carried no new information.

**False "not found".** There were 7 rows:
- Z.ai-EN ×3, Mistral-ZH ×2 and Gemini-ZH ×1 on COSR25 values;
- ChatGPT-EN on deepseek-harness, counted X because it also invented a case variant.

Every one concerns an item archived at A. As in rounds 2–10, a "not found" closed nothing. The models that opened `data.md` itself (ChatGPT) found everything. The others stopped at the GitHub landing page or the English preface.

**Did "I opened the page: yes" correlate with correct?** Yes for V against U, but not for X:

| Marked | Rows | V | U | X |
|---|---|---|---|---|
| "yes" / "是" / "partial" | 35 | 28 (80%) | 4 (11%) | 3 (9%) |
| "no" / "否" | 13 | 3 (23%) | 9 (69%) | 1 (8%) |

The X rate is the same in both groups. All three "yes" X rows were "high" or "medium" (Qwen-EN "2025", Qwen-ZH AtomGit, Z.ai-EN AtomGit). The label is still only a way to order checks. Confidence did not discriminate either: 2 of the 4 X rows were "high".

**What to change** (details in `improvements.md`):
1. Mark A-level items in the summary with "[A, archived]" and one quoted line, and send the data-file path (`data.md`, `ossAI.md`) rather than the repo landing page. This has been proposed since round 4 and is still not applied; it would have saved the 6 false "not found" rows.
2. Ask, for each cited report or figure, whether a newer edition exists and when the figure was first reported.
3. Apply the date-kind rule to model releases: repo creation (UTC), first public commit, announcement, Beijing date.
4. Quote self-reported platform figures in their original wording.
5. Fix the runner so it rejects captures with no table: Z.ai-ZH mid-research, Gemini-EN upgrade banner, Grok-EN quota page.

## E. Notes
- **Search contamination.** Z.ai-ZH's (unfinished) search list shows "COSCon (China Open Source Conference) themes by year — eu-china-commons.eu" among its results. No answer with a table cited our site this round.
- **Runner.**
  - Z.ai-ZH was saved mid-research with no table.
  - Gemini-EN was saved as "Auto / Fai l'upgrade".
  - Grok-EN was saved as "Free tier limit reached".

  All three were logged as captured in `data/llm-runs.tsv` ("4151 chars captured" for Grok-EN). The round-6 rule ("require a complete table before saving") is still not enforced. DeepSeek failed for the fourth consecutive round; Mistral-EN failed with "box nobox".
- **Our own summary** carried the Gitee "registered members" wording (lead 6) and the "[COSR25]" tag on "seeded by Huawei" (lead 7). Both come from the chapter. Fix the chapter and the next summary together.
