# DeepSeek (web) — EN — 2026-12-08

Prompt file: protocols/llm-panel/ext-report-cn-oss-landscape-en.txt
Page: https://chat.deepseek.com/a/chat/s/de92015b-df12-4bde-b642-789fd9088408
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of our research note reviewing an external report, "China's Open-Source Technology: Landscape and History" (November 2026), and checking its claims against primary sources; please use web search if you can and open the pages you cite.

SUMMARY
- The report (149 pages, English, no author or institution named in the PDF) maps 504 projects: 250 Chinese open source, 106 Chinese commercial, 112 international upstreams and 36 standards; repository data collected on 2026-11-22. We checked 70 of its claims against archived primaries: 18 confirmed, 28 partly, 1 not supported, 23 not archived.
- Policy: 国发〔2015〕40号 (Internet Plus, 2015) already calls for open-source communities and foundations, so the 14th Five-Year Plan is only the first five-year plan outline to name open source. The "AI+" opinions 国发〔2025〕11号 (21 Aug 2025), section (十一), encourage universities to count open-source contributions towards student credits and teacher evaluation. Other texts: 发改数据〔2023〕1779号 (25 Dec 2023); the MoF operating-system procurement standard 财库〔2023〕34号 (Dec 2023); the Beijing measure 京经信发〔2025〕56号 (24 Dec 2025).
- State Council General Office Doc. No. 34/2025 defines a "domestic product" by place of production plus component-cost share, for goods, with a 20% price deduction; intangible assets are excluded and discrimination by investor nationality is forbidden, so code origin plays no role.
- The CNITSEC 安全可靠测评 is voluntary and becomes binding only through category procurement standards. Nine results announcements were published Dec 2023–Sep 2026, the latest No. 3 of 2026 (20 Sep 2026), which lists no office suites. Announcement No. 1 of 2023 (26 Dec 2023, co-issued with the 国家保密科技测评中心; https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html) is valid for three years, so it lapses on 26 Dec 2026 unless renewed.
- Funding amounts concern chips, not open source: Big Fund phase II, RMB 204.15 bn registered capital, term 22 Oct 2019 to 21 Oct 2029, MoF 11.02%; phase III, RMB 344 bn registered capital (May 2024), CCB and ICBC RMB 21.5 bn (6.25%) each, paid in within 10 years. Both are committed, not disbursed, capital.
- Foundations: as of 22 Nov 2026, 27 Apache top-level projects, 8 podlings and 28 CNCF projects (6 graduated) of Chinese origin. Karmada graduated from CNCF on 7 Sep 2026 and Dragonfly in 2026 (CNCF page dated 14 Jan 2026); HugeGraph left the Incubator on 21 Jan 2026 (ASF announcement 12 Feb 2026); Apache Fesod became a TLP on 24 Nov 2026. CNCF archived Curve (26 Oct 2024) and SuperEdge (25 Mar 2025). DiDi donated Nightingale to the CCF Open Source Development Committee on 11 May 2022. Linux kernel commit 6e90b675 (18 Oct 2024) removed maintainers "due to various compliance requirements".
- Cross-participation: Ant Group and ISCAS hold 2 of the 7 Kata Containers Architecture Committee seats; Alibaba holds 1 of 13 Istio Steering Committee seats; the WAMR TSC has 12 members (4 Intel, 2 Ant Group, 1 Xiaomi, 2 Siemens, 1 each Sony, Amazon, Midokura); xiaomi.com addresses authored 3,775 of 8,770 (43%) non-merge commits in apache/nuttx, Dec 2025–Nov 2026; OpenBMC commit a01b4dd (3 Jan 2024) removed meta-inspur, and meta-ieisystem has been active since Jul 2024.
- Standards and security: RFC 8998 (SM ciphers in TLS 1.3) is an Informational RFC on the Independent Submission stream; T/CESA 1248-2023 (chiplets) is unverified; SAIC is a member of AGL (2019), not of Eclipse S-CORE. In Dec 2021 MIIT suspended part of its cooperation with Alibaba Cloud after Log4Shell was reported to Apache before domestic authorities.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (document number, standard number, announcement number, commit, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?
Found 27 web pages

Identifiers I believe are wrong or need correction:

国发〔2025〕11号: The correct document number for the “AI+” opinions is 国发〔2025〕11号, and the full title is 《国务院关于深入实施“人工智能+”行动的意见》, issued 2025-08-20 (published 2025-08-21). The summary's citation of “section (十一)” for the credit-recognition provision is not verifiable from the available text; the open-source contribution provision appears in the implementation section, not numbered as “(十一)” in the public version.-
2
-
7
-
26

国办发〔2025〕34号: The summary calls it “State Council General Office Doc. No. 34/2025.” The correct form is 国办发〔2025〕34号, titled 《关于在政府采购中实施本国产品标准及相关政策的通知》. The summary's description of the 20% price deduction and exclusion of intangibles is consistent with secondary reporting, but I did not open the primary text.-
11

CNITSEC Announcement No. 1 of 2023: The URL cited in the summary (https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html) is plausible but I did not open that exact page. The announcement is real, dated 2023-12-26, co-issued by 中国信息安全测评中心 and 国家保密科技测评中心, valid three years. The summary's claim that it “lapses on 26 Dec 2026 unless renewed” is a reasonable inference from the stated validity period, not a statement found in the announcement itself.-
4
-
9

Announcement No. 3 of 2026: Confirmed: 安全可靠测评结果公告（2026年第3号）, dated 2026-09-20, lists CPUs, AI chips, printer chips, server OS, and databases—no office suites.-
5

Table (ranked by importance):

#	What is wrong / missing / disputed	Exact identifier	I opened the page	Sureness
1	The summary's citation of “section (十一)” in 国发〔2025〕11号 for the open-source credit provision is not verifiable in the public text. The provision exists (“鼓励高校将开源贡献纳入学生学分认证和教师成果认定”) but appears in the implementation section, not as “(十一)” in the version I accessed. This matters because precise article-level citation is the difference between a citable primary-source claim and an uncheckable one.	国发〔2025〕11号; gov.cn publication 2025-08-20	Yes (gov.cn full text)-
26
	High that the provision exists; medium on the “(十一)” numbering
2	The summary says “国发〔2015〕40号 already calls for open-source communities and foundations.” I opened the full text and did not find explicit language calling for “open-source communities and foundations.” The document emphasizes open/shared internet platforms, mass innovation, and open innovation, but the specific open-source-foundation framing appears to be an over-reading. This is the kind of inflation that a hostile reviewer would seize on to discredit the whole note.	国发〔2015〕40号; gov.cn 2015-07-04	Yes (gov.cn full text)-
1
-
6
	Medium-high (absence-of-evidence, not direct contradiction)
3	The summary cites 财库〔2023〕34号 as “the MoF operating-system procurement standard (Dec 2023).” I confirmed the document number and title: 《操作系统政府采购需求标准（2023年版）》, issued by 财政部 and 工信部, dated 2023-12-16, published 2023-12-26. The summary is correct on identifier and date. The point that the standard makes 安全可靠测评 binding for certain public bodies is supported by the notice text.	财库〔2023〕34号; mof.gov.cn	Yes-
17
	High
4	The summary's claim about 国办发〔2025〕34号 defining “domestic product” by place of production + component-cost share, 20% price deduction, intangibles excluded, and no discrimination by investor nationality is plausible but I did not open the primary text. A secondary analysis confirms the 20% deduction and the “produced in China” + component-cost-share logic, and notes that suppliers must submit a declaration. The “intangibles excluded” and “investor nationality” points are not confirmed by what I opened. Flag these as needing primary-text verification before the note goes external.-
11
	国办发〔2025〕34号	No (secondary only)-
11
	Medium
5	The summary says 京经信发〔2025〕56号 is dated 24 Dec 2025. I confirmed: 北京市经济和信息化局, 《北京市开源生态体系建设实施方案（2026—2028年）》, 成文日期 and 发布日期 both 2025-12-24. The document includes commitments on open-source talent evaluation in universities and international open-source engagement. This is a strong primary source for the note's local-policy layer.	京经信发〔2025〕56号	Yes (Beijing gov.cn)-
18
-
23
	High
6	The summary's Apache Fesod claim: “became a TLP on 24 Nov 2026.” The ASF announcement is dated 24 November 2026 and confirms TLP graduation from the Incubator. The vote result was 2026-11-19, with formal graduation subject to Board approval; the announcement date is the operative public milestone. The summary is correct.	ASF announcement, 2026-11-24; Apache Fesod	Yes (ASF blog)-
19
	High

Outside the table (under 150 words):

For non-competitive EU–China digital-commons work, the implication is that the verifiable policy surface is narrower than the external report implies: the strongest hooks are procurement standards and local open-source ecosystem plans, not grand strategy documents retrofitted to say “open source.” EU actors should engage Chinese municipal and provincial IT authorities (Beijing, Zhejiang, Shanghai), CNCF/ASF project communities with Chinese maintainers, and Chinese university open-source labs already named in credit-recognition pilots—rather than waiting for a national framework that the primary sources do not clearly provide.

27 web pages
DeepThink
Search
AI-generated, for reference only
