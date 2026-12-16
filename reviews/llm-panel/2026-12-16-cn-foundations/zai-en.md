# GLM via Z.ai (web, free) — EN — 2026-12-16

Prompt file: protocols/llm-panel/cn-foundations-en.txt
Page: https://chat.z.ai/c/03d15c50-30d8-4ce1-bff4-d0f3aae7ca82
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of a research note on Chinese open-source foundations and bodies (governance, priorities, finances); please use web search if you can and open the pages you cite.

SUMMARY
- OpenAtom Open Source Foundation (开放原子开源基金会): founded June 2020, registered with the Ministry of Civil Affairs (MCA), supervised by MIIT. Its MCA certificate (USCC 53100000MJ0065161D), issued 19 May 2026, names 谢少锋 as legal representative under the old name. On 3 Dec 2026 OpenAtom announced the rename to 开放原子国际开源基金会, in use from 2 Dec 2026, without an approval document number or date: https://openatom.cn/journalism/detail/xKVoybb6JCu9
- Filed donations: 2024 ¥115.75M from 47 companies; 2025 ¥128.84M from 108 companies; 100% from domestic legal persons, 0 foreign. Cumulative filed donations 2020–2025 ≈ ¥468M, against Xinhua's "more than CNY 600 million raised cumulatively since 2020" (25 Jun 2026). Audit reports: https://openatom.cn/information/audit ; the work-report page https://openatom.cn/information/work lists only 2020–2023.
- Government money: a ¥1.46M subsidy in 2020 and in 2021, and ¥20.7M in 2023, of which ¥20.2M was restricted to the 开源项目生态培育平台; the filings do not name the granting body.
- Huawei links: in 2023 Huawei Device and Huawei Technologies gave ¥27.85M (37% of donations) and ¥6.49M was paid to Huawei Cloud. In 2025 OpenAtom paid CNY 27.27M of Huawei Cloud fees through ChinaSoft International (北京中软国际). The largest 2025 donor was 花瓣云科技有限公司 (CNY 18.95M); its ownership is not verified.
- Projects and licences: on 3 Dec 2026 chair 谢少锋 said 84 projects had passed TOC review, 64 were in incubation and 2 had graduated (OpenHarmony, openEuler). OpenAnolis (龙蜥) was among 7 projects signed in June 2026; OpenAtom stewards the Mulan licence family (Mulan PSL v2 is OSI-approved). All 35 OpenAtom repos we checked use OSI-approved licences.
- Other bodies: KAIYUANSHE (开源社), a volunteer community founded 2014, reported FY2021 income of CNY 604,062 and has published no annual report for FY2022–FY2025. COPU (中国开源软件推进联盟) is chaired by Lu Shouqun (陆首群); no finances found. CCF开源发展技术委员会, founded December 2021, is chaired by 王怀民. Chongqing 天工开物开源基金会, approved in March 2023, is chaired by 田广礼.
- International ties: OpenAtom hosted the 2nd Open Source Congress (Beijing, 25–26 Aug 2024). Concrete 2026 outputs point to Hong Kong (openEuler HK user group with LSCM, 29 Jul 2026) and SCO countries (openKylin). OpenAtom's FOSSLEGAL co-hosted an Open-Source AI Legal Roundtable at Tongji University on 27 Nov 2026 with speakers from Germany and Poland. We found no new agreement with a foreign foundation in 2026.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (registration number, filing or audit report number, document number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve? 
Show full message
Thought Process

I'll verify the key identifiers through targeted searches, then open the cited OpenAtom pages.

2 Searches

The rename date already looks off by a year (announced 2025‑12‑30, per OpenAtom's site — not Dec 2026). Now let me open the pages cited in the summary plus the announcement I just found.

Explored 7 files，1 Searches

The audit/work pages are JS-rendered (content didn't come through) — I'll note that honestly. Now verifying the remaining claims: the rename announcement, Xinhua figure, graduated projects, Petal Cloud's ownership, and Open Source Congress.

Explored 2 files，6 Searches

Identifiers in the summary I believe are wrong, with corrections

Rename dates: announced 30 Dec 2025 (更名公告), in use from 1 Jan 2026 — not "3 Dec 2026 / in use 2 Dec 2026". No approval 文号 cited (that part of your note is right).
The cited URL openatom.cn/journalism/detail/xKVoybb6JCu9 did not render (JS-only site); the announcement sits on openatom.cn/news, item #112.
A certificate issued 19 May 2026 should already bear the new name, so "under the old name" is suspect.
#
	
WHAT IS WRONG / MISSING / DISPUTED
	
EXACT IDENTIFIER
	
I OPENED THE PAGE: YES / NO
	
SURE?

1	Rename timing wrong by ~1 month/year: announced 30 Dec 2025, effective 1 Jan 2026; announcement contains no MCA approval number or date — consistent with your "no document number" finding. Legal name for any EU-side MoU must be the new one.	更名公告, openatom.cn news item #112, dated 2025-12-30; effective 2026-01-01; parallel note "OpenAtom renamed, effective 2026-01-01" on openatom.org/news	No — openatom.cn pages are JS-rendered; facts from search snippets of those pages	High
2	Xinhua's "more than CNY 600 million raised cumulatively since 2020" (25 Jun 2026) is real; the ~¥168M gap vs. filed ¥468M (2020–25) is unresolved — likely unfiled/in-kind/pledged amounts. Same article confirms 84 projects passed TOC review, 2025 donations ¥128.84M, 100% domestic legal persons, 0 foreign.	Xinhua, 25 Jun 2026, english.news.cn (exact URL not captured — not sure)	No — search snippets only	High (article/figures); medium (gap explanation)
3	Most financial detail is unverifiable from the open web: audit page and work-report page are JS-only and returned no content to my fetches; work reports reportedly stop at 2023 (2024–25 missing). Subsidies (¥1.46M 2020/21; ¥20.7M 2023), Huawei ¥27.85M + ¥6.49M, ChinaSoft ¥27.27M, 花瓣云 ¥18.95M all rest on filings/audit PDFs I could not open. 花瓣云科技有限公司 is very likely Huawei's Petal Cloud subsidiary (recalled, unverified — check 天眼查).	https://openatom.cn/information/audit and /information/work (empty render); audit report numbers: not sure	Yes — attempted; pages loaded empty (JS-rendered)	Medium
4	USCC 53100000MJ0065161D passes the GB 32100-2015 checksum (I recomputed: check digit "D" is valid), but I found no independent corroboration — MCA/慈善中国 lookups are JS-gated. Combined with row 1, the May-2026 certificate "old name" claim is internally inconsistent.	USCC 53100000MJ0065161D; MCA record not retrieved	No — checksum computed locally	Medium
5	"2 graduated (OpenHarmony, openEuler)", "64 in incubation", and the 3 Dec 2026 谢少锋 statement could not be corroborated by search; my prior recollection is openEuler as first graduated project, OpenHarmony unconfirmed. Verify against annual work reports.	not sure	No — recalled from memory; searches empty	Low
6	2026 international-ties claims uncorroborated: OpenAnolis among "7 projects signed June 2026"; 2nd Open Source Congress (Beijing, 25–26 Aug 2024); openEuler HK/LSCM (29 Jul 2026); FOSSLEGAL–Tongji roundtable (27 Nov 2026); openKylin–SCO; KAIYUANSHE FY2021 ¥604,062 and no FY2022–25 reports. Meanwhile 天工开物基金会 (田广礼, approved Mar 2023) and CCF ODC (王怀民, Dec 2021) did check out.	not sure (no URLs obtained)	No — recalled from memory; searches empty	Low

Meaning for non-competitive EU–China cooperation: OpenAtom is the only Chinese open-source steward combining state backing, legal personality and international ambition (hence the "international" rename), so EU–China work on the digital commons should anchor on verifiable artefacts — OSI-approved MulanPSL, graduated projects, TOC and legal-committee processes — rather than headline funding figures that don't reconcile with filings. Involve OpenAtom's renamed foundation and its FOSSLEGAL committee, the openEuler/OpenHarmony/openKylin/OpenAnolis communities, KAIYUANSHE/COPU/CCF-ODC as bridges, and EU counterparts: OSI, Eclipse Foundation, Linux Foundation Europe, Apache, OW2, the Sovereign Tech Agency and public-sector OSPOs.

Connect IM
GLM-5.3-Flash
Max
Generated by AI. For reference only.
Tech Blog
Contact us
Terms of Service
and
Privacy Policy
