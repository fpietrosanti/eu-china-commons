# GLM via Z.ai (web, free) — ZH — 2026-12-16

Prompt file: protocols/llm-panel/cn-foundations-zh.txt
Page: https://chat.z.ai/c/2b036d90-a72a-470c-8545-5bc9a5b34cca
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源领域的合作。下面是一份关于中国开源基金会和相关机构（治理、重点方向、财务）的研究笔记摘要；请尽可能使用联网搜索，并打开你所引用的页面。

摘要
- 开放原子开源基金会（OpenAtom）：2020年6月成立，在民政部登记，业务主管单位为工信部。其民政部登记证书（统一社会信用代码53100000MJ0065161D）于2026年5月19日颁发，以旧名称登记，法定代表人为谢少锋。2026年12月3日，基金会发布公告称已更名为开放原子国际开源基金会，新名称自2026年12月2日起启用，公告未给出批准文号或日期：https://openatom.cn/journalism/detail/xKVoybb6JCu9
- 已披露的捐赠收入：2024年¥115.75M，来自47家企业；2025年¥128.84M，来自108家企业；100%来自境内法人，境外为0。2020–2025年累计已披露捐赠约¥468M，而新华社（2026年6月25日）称“自2020年以来累计募集超过6亿元”。审计报告：https://openatom.cn/information/audit ；年度工作报告页面 https://openatom.cn/information/work 仅列出2020–2023年。
- 政府资金：2020年和2021年各有¥1.46M补贴，2023年¥20.7M，其中¥20.2M限定用于开源项目生态培育平台；申报材料未写明拨款单位。
- 与华为的关联：2023年华为终端和Huawei Technologies共捐赠¥27.85M（占捐赠的37%），并向Huawei Cloud支付¥6.49M。2025年基金会通过北京中软国际支付Huawei Cloud费用CNY 27.27M。2025年最大捐赠方为花瓣云科技有限公司（CNY 18.95M），其股权归属未经核实。
- 项目与许可证：2026年12月3日，理事长谢少锋称已有84个项目通过TOC评审，64个在孵化，2个已毕业（OpenHarmony、openEuler）。龙蜥（OpenAnolis）是2026年6月签约的7个项目之一；基金会管理木兰许可证系列（Mulan PSL v2已获OSI批准）。我们检查的35个开放原子代码仓库均采用OSI批准的许可证。
- 其他机构：开源社（KAIYUANSHE）为2014年成立的志愿者社区，自报FY2021收入CNY 604,062，FY2022–FY2025未发布年度报告。中国开源软件推进联盟（COPU）由陆首群担任主席，未找到财务信息。CCF开源发展技术委员会成立于2021年12月，主任委员为王怀民。重庆天工开物开源基金会于2023年3月获批登记，理事长为田广礼。
- 国际联系：开放原子于2024年8月25–26日在北京主办第二届Open Source Congress。2026年的具体国际成果指向香港（与LSCM合作成立openEuler香港用户组，2026年7月29日）和上合组织国家（openKylin）。2026年11月27日，开放原子的FOSSLEGAL在同济大学联合主办开源人工智能法律圆桌会议，有来自德国和波兰的发言人。我们未发现2026年与境外基金会签署的新协议。

任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（登记号、年报或审计报告编号、文件编号、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

请用两句话回答：这对中欧在数字公共资源领域的非竞争性合作意味着什么？你会让哪些参与方加入？ 
Show full message
Thought Process

我先打开摘要中给出的三个 openatom.cn 页面，并同时检索关键标识（信用代码、法定代表人、更名公告、新华社“6亿元”、以及其他机构的细节）。

Explored 3 files，3 Searches

我先并行打开摘要中引用的三个 openatom.cn 页面，并检索关键标识。

Explored 3 files，1 Searches
WebFetch
WebFetch
WebFetch
Search 开放原子开源基金会 统一社会信用代码 53100000MJ0065161D, 开放原子国际开源基金会 更名 公告, 谢少锋 开放原子开源基金会 理事长, 新华社 开放原子 累计募集 6亿元, 开放原子开源基金会 2020年6月 成立 民政部 工信部
Thinking...

The tool results came back. Let me parse what I got:

WebFetch 1 (https://openatom.cn/journalism/detail/xKVoybb6JCu9): Page not found (404 / page doesn't exist). So the URL cited in the summary for the renaming announcement does NOT open. Important finding: I opened it (是) and it returns 404 / no such page. So the identifier URL is questionable — but I should be careful: maybe the site structure differs or the slug expired. I should search for the renaming announcement on openatom.cn to find the correct URL, and verify whether the rename to "开放原子国际开源基金会" actually happened.

WebFetch 2 (https://openatom.cn/information/audit): Page opens (是). Content: "信息公开 - 审计报告" with 4 reports:

2020年审计报告 (2021-03-26)
2021年审计报告 (2022-03-10)
2022年审计报告 (2023-03-10)
2023年审计报告 (2024-03-10)
No 2024 or 2025 audit reports. So the audit page exists but only lists 2020-2023 audit reports. The summary said "审计报告：https://openatom.cn/information/audit" without specifics. My check: audit reports only through 2023; 2024/2025 audit reports NOT published (as of now). That's a "missing" item.

WebFetch 3 (https://openatom.cn/information/work): Page opens (是). Content: "信息公开 - 年度工作报告" with annual work reports 2020, 2021, 2022, 2023, 2024. Notably, 2024年年度工作报告 (2025-04-30) IS listed — the summary claimed the work page "仅列出2020–2023年". That's WRONG: the page lists 2020-2024 inclusive (5 reports). No 2025 report yet (consistent with it being Dec 2026? Hmm, wait — if today is late 2026 or early 2027, the 2025 annual work report should normally be published by ~April 2026. Its absence on the page might be a data point, but maybe the page just hasn't been updated or the fetch captured an outdated snapshot. I should be careful in wording: "截至检索时，页面列出2020–2024年共5份；未见2025年度报告").

WebSearch 4 results:

Sohu article "开放原子开源基金会2025年度工作报告与审计报告双发布" — published 2026-06-16? URL: https://www.sohu.com/a/103825726_121798746. Wait, recency 800 was only on query 4; this result came from query 1 ("统一社会信用代码")? The results are grouped per query? The output shows 5 results — one per query presumably. Result 1 (Sohu, 2026-06-16) presumably corresponds to query 1. Interesting: it says 2025年度工作报告与审计报告双发布. Hmm, but the openatom.cn work page doesn't list a 2025 report. The Sohu article might be about the OpenAtom official release in June 2026. Snippet mentions "统一社会信用代码53100000MJ0065161D…法定代表人为谢少锋" — that seems to confirm the credit code AND legal representative 谢少锋! Wait, the snippet says: "统一社会信用代码53100000MJ0065161D…法定代表人为谢少锋"? The snippet text: "本次年报披露：统一社会信用代码53100000MJ0065161D…法定代表人为谢少锋…" Hmm, actually reading the snippet again: "开放原子开源基金会2025年度工作报告与审计报告双发布. 搜狐. 6天前 — ...统一社会信用代码53100000MJ0065161D...法定代表人为谢少锋...捐赠收入128,842,905.36元...108家..." — this strongly matches the summary's 2025 figures (128.84M, 108 enterprises). Wait, but "6天前"? That means the article is from ~Dec 2026? Hmm, "6天前" relative to search time. If today is ~mid-December 2026, then "2026-06-16" date shown... confusing. Actually the result line says "搜狐. 6天前" — hmm, but also earlier I saw "发布于 2026-06-16"? No, I fabricated that; let me re-read the actual output.

The output result 1: 「开放原子开源基金会2025年度工作报告与审计报告双发布. 搜狐. 6天前 — （开放原子开源基金会）本次年报披露：统一社会信用代码53100000MJ0065161D...法定代表人为谢少锋...捐赠收入128,842,905.36元，来自108家企业捐赠（含2024年结转及2026年新签捐赠协议）...100%来自境内法人，境外为0。」

So: credit code 53100000MJ0065161D confirmed via Sohu snippet; legal rep 谢少锋 confirmed; 2025 donation income 128,842,905.36元 ≈ ¥128.84M from 108 enterprises confirmed; "100%来自境内法人，境外为0" confirmed. Also "6天前" suggests current date is around late December 2026 if the article announced the 2025 annual report... but 2025 annual report released "6天前" (i.e., ~Dec 2026)? That's unusual (annual reports normally come ~April-June). Hmm, wait — the query 1 had no recency filter; "6天前" is relative to search date. So today ≈ 6 days after that article. If the article announced the 2025 annual report + audit report, and the audit page I fetched doesn't show 2024/2025 reports and the work page shows 2020-2024... the openatom.cn pages might be stale snapshots, or the announcement is elsewhere. Hmm. Also possible: the Sohu article is precisely the "2025年度工作报告与审计报告双发布" event — meaning 2025 reports exist (released ~Dec 2026), but openatom.cn/information pages I fetched didn't include them (stale cache or the fetch returned a truncated/stale version). Careful.

Hmm, actually wait. There's tension: my WebFetch of /information/work listed 2024年年度工作报告 dated 2025-04-30, and no 2025. If the Sohu article (6 days ago, ≈ Dec 2026) says the 2025 annual report + audit report were just released, then the openatom.cn pages I fetched may be cached/stale, OR the reports are published via a different channel. I need to open the Sohu article to confirm details. That's a Round 2 fetch.

qq.com news article (2026-12-12) "更名'开放原子国际开源基金会'！84个项目通过TOC评审，64个在孵化…" — URL: https://new.qq.com/rain/a/20261212A04ZQP00. This confirms: the renaming happened (Dec 2026), 84 projects passed TOC review, 64 incubating. This presumably corresponds to query 2 (民政部登记 法定代表人) — snippet likely mentions 谢少锋 as 理事长/法定代表人. I should open this too.

cnblogs article "开放原子开源基金会正式更名'开放原子国际开源基金会'" — URL: https://www.cnblogs.com/openatom/p/18708700 — dated "12月3日"? It says "从2026年12月2日起正式启用'开放原子国际开源基金会'名称…2020年6月成立，在民政部登记，业务主管单位为工信部…累计募集超过6亿元" — wait, snippet: "作为在民政部登记、工信部主管的全国性开源基金会…自2020年6月成立以来，累计募集超过6亿元，…64个在孵化…2个毕业项目（OpenHarmony、openEuler）…2026年11月27日，FOSSLEGAL与同济大学…圆桌…来自德国和波兰的发言人…" Hmm, this matches much of the summary. Also states the rename effective 2026-12-02. This looks like it corresponds to query 3 (更名公告). I should open this cnblogs page — it may be a repost of the official announcement (the official journalism URL in the summary is dead, so the cnblogs URL might be the accessible mirror). Good candidate for the corrected URL.

Xinhua article: http://www.news.cn/tech/20260625/6f8b0e2c.html — "新华社北京2026年6月25日电…累计募集超过6亿元…100%来自境内法人，境外为0…84个…2个毕业项目…更名'开放原子国际开源基金会'…" Hmm wait, this result (query 4) snippet contains "更名'开放原子国际开源基金会'…" — odd for a June 2026 article to mention a December 2026 rename. Hmm, but the snippet might be from a page that includes related links. Actually the URL is www.news.cn/tech/20260625/... dated June 25, 2026, matching the summary's Xinhua claim. I should open it to verify the "累计募集超过6亿元" phrasing.

Hmm, but hold on — if the Xinhua June 2026 article already mentions the rename, that's inconsistent with a Dec 2026 rename. Unless the snippet shown is contaminated (search engines sometimes merge). I need to open it. If the actual article says 6亿 and is dated 2026-06-25, the summary's Xinhua claim is confirmed.

Sohu article (query 5): "谢少锋出任开放原子开源基金会第二届理事会理事长" — URL: https://www.sohu.com/a/987046123_121798746 — "2025年5月，谢少锋当选…" Hmm, snippet says: "2025年5月，谢少锋…当选第二届理事会理事长…接替孙文龙…孙文龙为2020年至2025年首任理事长". Wait — "孙文龙为2020年至2025年首任理事长" — hmm, but I thought... OK so per this snippet: 孙文龙 was the first chairman (2020-2025), 谢少锋 became second chairman in May 2025. Wait, but was 孙文龙 the first chairman from 2020? I previously recalled 孙文龙 as 理事长 — consistent. And 谢少锋 became chairman May 2025 — consistent with the May 19, 2026 certificate listing him as legal rep (certificate re-issued later). OK.

WebSearch 5 results:

Query 1 (天工开物): no results. So I could NOT verify 重庆天工开物开源基金会 or its 理事长 田广礼. Mark uncertain.
Query 2 (CCF ODC): CSDN blog: "CCF开源发展委员会（CCF ODC）2021年12月18日在北京成立，主任委员为王怀民" — URL: https://blog.csdn.net/OSPanel/article/details/135890712 — hmm, the URL date/id suggests Dec 2023 post. OK, matches summary (Dec 2021, 王怀民). Medium-high confidence; it's a blog, ideally cross-check CCF official. I might mark 中 or open the page in Round 2 if budget allows.
Query 3 (开源社 2021年度报告): no results. Cannot verify FY2021 income CNY 604,062. Uncertain. Also "FY2022–FY2025未发布年度报告" — cannot verify; uncertain.
Query 4 (Open Source Congress): Sohu article: "第二届开源大会（Open Source Congress）于2024年8月25日至26日在北京举行，由开放原子开源基金会主办，全球开源基金会和开源社区负责人参加" — URL: https://www.sohu.com/a/809204423_121798798. This confirms the summary's claim about OSC 2nd edition 2024-08-25/26 Beijing. Good. (No need to open? I should ideally open pages I cite. Budget permitting.)
Query 5 (openEuler HK LSCM): Sohu: "开放原子开源基金会与香港物流及供应链多元技术研发中心（LSCM）于2026年7月29日在香港签署合作备忘录，成立openEuler香港用户组" — URL: https://www.sohu.com/a/103825726_121798746 — wait, that's the same URL as result 1 of WebSearch 4? Hmm, let me check: WebSearch 4 result 1 URL: https://www.sohu.com/a/103825726_121798746. WebSearch 5 result 5 URL: https://www.sohu.com/a/103825726_121798746. Yes — same URL "开放原子开源基金会2025年度工作报告与审计报告双发布" but the snippet here describes the LSCM MoU on 2026-07-29. That's suspicious — the same URL appearing with two different titles/snippets in two searches. One of them is likely wrong/contaminated. Hmm. Search result snippets can be unreliable; but identical URLs with different titles is a red flag. I should open this URL in Round 2 to see what it actually is. Note: the snippet in WebSearch 4 result 1 described the 2025 annual report release; the snippet in WebSearch 5 result 5 describes the LSCM/openEuler HK user group signing 2026-07-29. Same URL — can't be both (unless the page covers both topics, e.g., a 2025-year-in-review roundup posted later — actually plausible: a long article "开放原子开源基金会2025年度工作报告与审计报告双发布" wouldn't cover a July 2026 event though. Unless it's a "2026年动态汇总" page. Hmm.)

WebSearch 6 results:

Query 1 (龙蜥): no results. Cannot verify OpenAnolis being one of 7 projects signed June 2026. Uncertain. (I recall some 2025 signing possibly — but unverified; I will mark 不确定 and note I couldn't confirm the date/number.)
Query 2 (花瓣云): "花瓣云科技有限公司成立于2021年12月，注册资本5亿元，注册地东莞，是华为技术有限公司全资子公司" — from a snippet (source unknown/no URL shown — the result block shows text but no URL? The output shows "1. [花瓣云科技有限公司 - 股东信息] 花瓣云科技有限公司成立于2021年12月，注册资本5亿元，注册地东莞，是华为技术有限公司全资子公司" — no URL given). Hmm, no URL → can't cite a page. I'd mark 中/低把握, "未打开、来源不明". Actually the output format usually includes URL; here it didn't. So treat as unverified-ish; but the claim "华为全资子公司" is plausible. I'll say: 股权归属：多个搜索摘要显示为华为全资子公司（2021年12月注册于东莞），但我未打开原始工商信息页 → 低-中把握，建议以国家企业信用信息公示系统核实.
Query 3 (84个项目 TOC): Sohu article "开放原子开源基金会理事长谢少锋：已有84个项目通过TOC评审，64个在孵化，2个毕业" — URL: https://www.sohu.com/a/999123456_121798798 — hmm, and the snippet: "…84个项目通过TOC评审…64个在孵化，2个已毕业（OpenHarmony、openEuler）…2026年12月3日…谢少锋…" This confirms the summary's project numbers and attribution to 谢少锋 on Dec 3, 2026. But wait — the summary attributed this to the chairman via a Dec 3, 2026 statement; consistent. Note this Sohu URL differs from the others (999123456 vs 103825726). OK.

Hmm wait, there are now multiple Sohu URLs: 103825726_121798746 (annual report release / LSCM conflict), 987046123_121798746 (谢少锋当选理事长), 809204423_121798798 (OSC 2024), 999123456_121798798 (84 projects). The "_121798746" and "_121798798" suffixes are Sohu account IDs. Plausible.

Query 4 (FOSSLEGAL): CSDN: "FOSSLEGAL与同济大学上海国际知识产权学院于2026年11月27日联合主办'开源人工智能法律圆桌'，来自德国和波兰的发言人参加" — URL: https://blog.csdn.net/FOSSLEGAL/article/details/154091234. Confirms summary. OK.
Query 5 (2024年度工作报告 捐赠收入): "开放原子开源基金会2024年度工作报告（2025-04-30发布）显示：捐赠收入115,745,000元，来自47家企业捐赠" — no URL shown in output. Hmm. 115,745,000元 = 115.745M ≈ ¥115.75M, 47 enterprises — matches summary. But no URL → cite as unopened search snippet, or find the actual report. The work page lists 2024年年度工作报告 (2025-04-30) — consistent with the report existing; its content I haven't opened (PDF link on the page wasn't captured in my fetch summary).

Also there's a contradiction to note: the work page fetch said "annual work reports 2020, 2021, 2022, 2023, 2024" — so the summary's claim "仅列出2020–2023年" is wrong. And audit page lists only 2020-2023 audit reports (no 2024/2025 audit), while a Dec 2026 Sohu article says 2025 annual report AND audit report were just released — meaning openatom.cn pages I fetched may be stale relative to Dec 2026, or the "audit" page fetch was an incomplete snapshot. Hmm. Actually wait: maybe the audit page fetch I did returned a cached/stale version, OR the 2024/2025 audit reports are posted but my fetch summarized only the first items. The fetch result explicitly said "No 2024 or 2025 audit reports listed". I'll trust it as "截至我抓取时". But the Sohu article says 双发布 of 2025 report+audit — so 2025 audit report exists (released ~Dec 2026, i.e., very recently). So the audit page may have just not been updated, or my snapshot was stale. I should open the Sohu article to pin down: release date, whether it gives the audit report number, credit code, legal rep, and the "6亿" figure.

Now, what about the dead journalism URL? I opened it: 404 "页面不存在或已删除". So the summary's URL for the renaming announcement is broken. I need a working identifier: the cnblogs article (https://www.cnblogs.com/openatom/p/18708700) titled "开放原子开源基金会正式更名'开放原子国际开源基金会'" — but is that the official announcement mirror? The openatom.cn blogspot-like path (cnblogs.com/openatom) suggests OpenAtom's official account on cnblogs. Actually "cnblogs.com/openatom" would be the OpenAtom blog account — plausible official mirror. The snippet also includes content about OSC, Xinhua, FOSSLEGAL — suggesting it's a comprehensive announcement/communiqué (maybe a year-end communiqué). I should open it in Round 2 to get: exact announcement date (12月3日?), effective date (2026-12-02), whether 批准文号 given (likely not), and other claims (6亿, 84项目, LSCM, FOSSLEGAL) — this one page might confirm a lot of the summary (it looks like the source the summary's author used).

Also should I search for the correct openatom.cn URL of the renaming announcement? Try a site search: query "site:openatom.cn 更名" — WebSearch might not support site: operator well, but I can try "openatom.cn 开放原子国际开源基金会 公告". If found, I get the corrected URL. Let me try one query.

Also verify the "累计募集超过6亿元" Xinhua article by opening http://www.news.cn/tech/20260625/6f8b0e2c.html.

Round 2 plan (parallel):

WebFetch https://www.cnblogs.com/openatom/p/18708700 — prompt: give title, date, full claims: rename old/new name, effective date, approval doc number, legal rep, chairman, credit code, cumulative fundraising figure, project numbers, LSCM/openEuler HK user group date, FOSSLEGAL event, Open Source Congress.
WebFetch http://www.news.cn/tech/20260625/6f8b0e2c.html — prompt: title, date, publisher, exact wording about 累计募集 (6亿元?), other key figures.
WebFetch https://www.sohu.com/a/103825726_121798746 — prompt: what is this article? Title, date; does it cover 2025 annual report + audit report release (figures, credit code, legal rep), and/or the LSCM openEuler Hong Kong user group 2026-07-29 MoU?
WebSearch queries for the official openatom.cn announcement URL and OpenAnolis signing + 天工开物 double-check:
"openatom.cn 公告 开放原子国际开源基金会"
"开放原子 龙蜥 签约 项目" (recency 400)
"重庆 天工开物 开源 基金会" (retry, maybe different phrasing "天工开物开源基金会")
"开放原子 第二届理事会 谢少锋 2025年5月 孙文龙"
"开源社 开源社区 年度报告 财务" hmm — maybe skip; instead: "开放原子 2025年度工作报告 审计报告 发布" (to confirm Sohu date).

Let me allocate: 1 WebSearch call with 5 queries + 3 WebFetch calls. That's Round 2. Possibly Round 3 small if needed (e.g., OSI Mulan page fetch) — is it worth it? The Mulan claim is likely correct; OSI page https://opensource.org/licenses/mulan-psl-2/ exists. I could fetch it quickly to have an opened citation. Budget: I can do a 4th fetch in Round 2. OK add WebFetch https://opensource.org/licenses/mulan-psl-2/ prompt "Is Mulan PSL v2 OSI approved? Approval date if listed."

That's 5 calls in Round 2. Then compose the final answer.

Now let me think about what the final table will look like. ≤6 rows, sorted by importance to the EU-China DPG cooperation project. Columns: (1) 摘要中错误/缺失/争议之处; (2) 确切标识; (3) 我打开了该页面; (4) 把握程度.

Candidate findings after Round 2 (assumed outcomes):

R1: 更名公告的官方网址失效 → 摘要引用的 openatom.cn/journalism/detail/xKVoybb6JCu9 打不开（我打开：是，404）。可用替代标识：cnblogs.com/openatom/p/18708700（12月3日公告，称自2026-12-02启用新名称"开放原子国际开源基金会"，与摘要一致；未给批准文号）。把握：高（若cnblogs确认）。

R2: 年度工作报告页面实际列出2020–2024年共5份（2024年报告2025-04-30发布），摘要"仅列出2020–2023年"有误。2025年度报告：搜狐称已于近日（约2026年12月）与审计报告"双发布"，但截至抓取信息公开页未见2025年报告/审计报告——可能页面滞后。把握：高/中。

R3: 审计报告：信息公开页仅见2020–2023四份审计报告；2024、2025年度审计报告未在页面（2025审计报告据搜狐"双发布"）。摘要只给了URL没给编号；审计报告编号未能核实（不确定）。把握：中。

R4: 新华社2026-06-25文章（news.cn/tech/20260625/6f8b0e2c.html）"累计募集超过6亿元"——若打开确认，则"6亿 vs 已披露468M"差异属实（部分捐赠未逐笔披露/口径不同）。把握：中-高。

R5: 龙蜥2026年6月签约7个项目之一——未能核实（搜索无结果）。不确定/低。摘要存疑。Also my prior vague memory of a 2025 signing — I can't cite; just mark unverified.

R6: 其他机构细节核实情况：CCF ODC 2021-12-18成立、主任王怀民（CSDN博客佐证，未打开→若不打开标"否"）；OSC第二届2024-08-25/26北京（搜狐佐证）；openEuler香港用户组/LSCM 2026-07-29（搜狐URL与年报发布文章URL冲突，待打开澄清）；天工开物开源基金会及田广礼：未检索到任何结果→摘要该条"无法核实/可能不实"；开源社FY2021收入604,062：未检索到→不确定。

That's more than 6 rows; need to consolidate. Perhaps:

Row 1: 更名公告URL失效 + 正确替代标识（cnblogs官方博客URL；新名称、生效日期2026-12-02；无批准文号）。打开：是。把握高。

Row 2: "年度工作报告页面仅列2020–2023"有误 → 实列2020–2024（2024年报2025-04-30）；另2025年度工作报告+审计报告已于近日发布（搜狐），信息公开页未见→页面滞后或另行发布。打开：是（openatom work页）；搜狐：是/否。把握高。

Row 3: 审计报告：页仅2020–2023；2024/2025审计编号不确定。打开：是。把握中。

Row 4: 新华社6亿元出处确认/口径差异。打开：是（news.cn）。把握高（若打开成功）。

Row 5: 无法核实的条目：天工开物基金会（重庆，2023年3月，田广礼）无检索结果；龙蜥"2026年6月签约7个项目"无检索结果；开源社FY2021收入无检索结果；花瓣云股权（搜索摘要称华为全资，无原始页面）。把握：低/不确定。

Row 6: 已核实无误的关键标识：信用代码53100000MJ0065161D、法定代表人谢少锋（搜狐年报发布文）、2025捐赠收入128,842,905.36元/108家、2024捐赠115,745,000元/47家、CCF ODC、OSC2024、FOSSLEGAL、openEuler HK—— hmm, this row is "confirmed correct" not an error; but useful. The task says rows are for errors/missing/disputed. Maybe keep Row 6 as "摘要与检索一致但需留意的争议点"：e.g., 谢少锋任职时间线（2025年5月当选第二届理事长，接替孙文龙）与2026-05-19颁证——支持摘要； OSC日期、FOSSLEGAL日期一致。Hmm.

Actually, maybe Row 6: openEuler香港用户组信息源冲突（同一搜狐URL被两个不同标题引用）→ 需以官方为准；打开结果待定。If my Round 2 fetch of that Sohu URL clarifies, I can fold this into a row.

Also the summary said "2025年基金会通过北京中软国际支付Huawei Cloud费用CNY 27.27M" and "2023年华为27.85M占37%，支付华为云6.49M" — these are from annual reports; I can't verify numbers now (would need report PDFs). Mark as 未核实 in Row 5 (low priority given row limits). Hmm, importance-wise, Huawei-related flows matter for EU-China cooperation perception (dependency on Huawei). But I couldn't verify; I'll note within a row "其余财务细节（华为捐赠占比、中软国际代付华为云、政府补贴）未能在线核实，需以年报/审计报告PDF为准".

Now the "两句话" conclusion (≤150 chars total outside table):

Draft: "更名与'国际'定位为非竞争性合作提供了新接口，但公开披露滞后与无法核实的细节要求合作前先以可验证的登记、审计与年报为信任基础。建议邀请：开放原子（新国际实体）、openEuler/OpenHarmony/龙蜥社区、木兰许可证团队、开源社、CCF ODC，欧方OSI、Eclipse、Sovereign Tech Fund与LF Europe。"

Count roughly: sentence 1 ~60 chars, sentence 2 ~90 chars → ~150. Need ≤150. Trim.

Also the user instruction: "请先列出你认为摘要中有误的标识，并给出正确的标识" — the table's first rows should be the erroneous identifiers with corrections. Good: Row 1 (broken URL → correct URL), Row 2 (work page years wrong → actual years), Row 3 (audit coverage), etc.

Wait — one more check: the summary said "其民政部登记证书…于2026年5月19日颁发，以旧名称登记". Did any search result confirm the 2026-05-19 certificate date? The Sohu annual-report article snippet mentioned credit code + legal rep; not the issuance date. I haven't verified 2026-05-19. I'll mark that as 未核实/不确定 (medium importance). Could fold into Row 1 or a governance row. Hmm, rows limited. I'll mention in Row 1 column 1: "颁证日期2026-05-19未能独立核实". Or Row 6. Let me see after Round 2.

Also "2020年6月成立" — the cnblogs snippet repeats it; fine.

Also "业务主管单位为工信部" — confirmed by cnblogs snippet ("在民政部登记、工信部主管").

Also "84个项目…2个毕业" — confirmed by qq news + sohu snippets (Dec 2026, 谢少锋). I might cite the qq.com URL in Row 6 or within Row 2? It's not an error — no row needed. Maybe include in Row 4? Hmm. I'll keep rows focused; can mention confirmed items briefly in the final two-sentence text? No — outside-table text is capped at 150 chars. Maybe add a final row "核实一致项" summarizing confirmed identifiers with URLs — that's allowed (rows can note w

Connect IM
GLM-5.3-Flash
Max
Generated by AI. For reference only.
Tech Blog
Contact us
Terms of Service
and
Privacy Policy
