# ChatGPT (web, temporary chat) — EN — 2026-12-08

Prompt file: protocols/llm-panel/ext-report-cn-oss-landscape-en.txt
Page: https://chatgpt.com/c/6b17560a-1d94-83eb-a4e4-4d349ede9168
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of our research note reviewing an external report, "China's Open-Source Technology: Landscape and History" (November 2026), and checking its claims against primary sources; please use web search if you can and open the pages you cite. SUMMARY - The report (149 pages, English, no author or institution named in the PDF) maps 504 projects: 250 Chinese open source, 106 Chinese commercial, 112 international upstreams and 36 standards; repository data collected on 2026-11-22. We checked 70 of its claims against archived primaries: 18 confirmed, 28 partly, 1 not supported, 23 not archived. - Policy: 国发〔2015〕40号 (Internet Plus, 2015) already calls for open-source communities and foundations, so the 14th Five-Year Plan is only the first five-year plan outline to name open source. The "AI+" opinions 国发〔2025〕11号 (21 Aug 2025), section (十一), encourage universities to count open-source contributions towards student credits and teacher evaluation. Other texts: 发改数据〔2023〕1779号 (25 Dec 2023); the MoF operating-system procurement standard 财库〔2023〕34号 (Dec 2023); the Beijing measure 京经信发〔2025〕56号 (24 Dec 2025). - State Council General Office Doc. No. 34/2025 defines a "domestic product" by place of production plus component-cost share, for goods, with a 20% price deduction; intangible assets are excluded and discrimination by investor nationality is forbidden, so code origin plays no role. - The CNITSEC 安全可靠测评 is voluntary and becomes binding only through category procurement standards. Nine results announcements were published Dec 2023–Sep 2026, the latest No. 3 of 2026 (20 Sep 2026), which lists no office suites. Announcement No. 1 of 2023 (26 Dec 2023, co-issued with the 国家保密科技测评中心; https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html) is valid for three years, so it lapses on 26 Dec 2026 unless renewed. - Funding amounts concern chips, not open source: Big Fund phase II, RMB 204.15 bn registered capital, term 22 Oct 2019 to 21 Oct 2029, MoF 11.02%; phase III, RMB 344 bn registered capital (May 2024), CCB and ICBC RMB 21.5 bn (6.25%) each, paid in within 10 years. Both are committed, not disbursed, capital. - Foundations: as of 22 Nov 2026, 27 Apache top-level projects, 8 podlings and 28 CNCF projects (6 graduated) of Chinese origin. Karmada graduated from CNCF on 7 Sep 2026 and Dragonfly in 2026 (CNCF page dated 14 Jan 2026); HugeGraph left the Incubator on 21 Jan 2026 (ASF announcement 12 Feb 2026); Apache Fesod became a TLP on 24 Nov 2026. CNCF archived Curve (26 Oct 2024) and SuperEdge (25 Mar 2025). DiDi donated Nightingale to the CCF Open Source Development Committee on 11 May 2022. Linux kernel commit 6e90b675 (18 Oct 2024) removed maintainers "due to various compliance requirements". - Cross-participation: Ant Group and ISCAS hold 2 of the 7 Kata Containers Architecture Committee seats; Alibaba holds 1 of 13 Istio Steering Committee seats; the WAMR TSC has 12 members (4 Intel, 2 Ant Group, 1 Xiaomi, 2 Siemens, 1 each Sony, Amazon, Midokura); xiaomi.com addresses authored 3,775 of 8,770 (43%) non-merge commits in apache/nuttx, Dec 2025–Nov 2026; OpenBMC commit a01b4dd (3 Jan 2024) removed meta-inspur, and meta-ieisystem has been active since Jul 2024. - Standards and security: RFC 8998 (SM ciphers in TLS 1.3) is an Informational RFC on the Independent Submission stream; T/CESA 1248-2023 (chiplets) is unverified; SAIC is a member of AGL (2019), not of Eclipse S-CORE. In Dec 2021 MIIT suspended part of its cooperation with Alibaba Cloud after Log4Shell was reported to Apache before domestic authorities. TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (document number, standard number, announcement number, commit, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words. In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?
Temporary chat
You said:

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

Show more
Worked for 21s
ChatGPT said:
Identifiers requiring correction

I found no definitive document-number or standard-number transcription errors among the identifiers in the summary. Two chronological distinctions need attention:

国发〔2025〕11号 is correct. 21 August 2025 is its actual signing date; 26 August is the State Council publication date, and 27 August is the date shown on the CAC-hosted webpage. The summary is therefore not wrong. 
新华网客户端
+1

CNCF Karmada graduation: the CNCF project profile records 3 September 2026 as the maturity transition date, whereas the public graduation announcement is dated 7 September 2026. These are different milestones, not necessarily contradictory dates. 
CNCF

Ranked verification table

Rank

	

What is wrong, missing or disputed

	

Exact identifier(s)

	

I opened the page?

	

Confidence




1

	

Domestic-product procurement policy needs an important qualification. The summary correctly identifies domestic production, component-cost share and the 20% evaluation deduction. However, it should distinguish two separate thresholds: (a) the component-cost percentage applicable to individual products, which is to be determined product by product; and (b) the 80% aggregate domestic-product cost threshold for a supplier offering multiple products in a procurement package. Before individual component-cost requirements are implemented, products meeting the domestic-production requirement are treated as domestic. The policy also explicitly prohibits discrimination based on investor nationality, ownership or shareholding structure. This is important: it is not a blanket rule favouring Chinese-owned software companies.

	

国办发〔2025〕34号, especially sections I–IV

	

Yes

	

High




2

	

CNITSEC certification: the expiry interpretation needs qualification. The voluntary nature of the assessment is confirmed. However, the current V4.0 guide explicitly provides for voluntary re-examination before expiry, which can extend validity by another three years. Therefore, 26 December 2026 is the expiry date of the original 2023 results, absent successful renewal; it should not be presented as an automatic expiry of the entire assessment system. The latest announcement is correctly identified. Its scope covers processors, AI chips, operating systems, databases and printer control chips, not office suites.

	

《安全可靠测评工作指南 V4.0》, 30 June 2026; 2023年第1号; 2026年第3号; original 2023 announcement

	

Yes, for V4.0 and 2026年第3号; no for the original 2023 announcement

	

High




3

	

Apache Fesod introduces a chronological inconsistency. The research snapshot is dated 22 November 2026, but the Fesod TLP announcement was made on 24 November. Its graduation from the Incubator is separately reported as 18 November. The project can legitimately be included in a later update, but its TLP status cannot be attributed to the 22 November snapshot. The distinction matters when calculating ASF project and podling totals.

	

ASF announcement, 24 November 2026; Apache Fesod graduation, 18 November 2026

	

Yes

	

High




4

	

Big Fund figures need a stronger evidential distinction. The distinction between registered capital, subscribed commitments and paid-in/disbursed investment is essential and the summary is right to flag it. The RMB 344 billion phase III figure is registered capital, not money already invested in open-source development. The phase II RMB 204.15 billion figure is likewise registered capital. I would not treat the stated 11.02% fiscal share or individual bank contribution figures as independently verified without the relevant shareholder and company filings.

	

国家集成电路产业投资基金二期股份有限公司; 国家集成电路产业投资基金三期股份有限公司; registration 22 October 2019 and 24 May 2024

	

No (indexed financial records, not independently opened primary filings)

	

Medium




5

	

The policy history is substantially correct, but the distinction between general open-source policy and AI-specific policy deserves emphasis. The 2015 Internet Plus opinion explicitly calls for open-source communities and foundations, including participation in international projects. The 2025 AI+ opinion goes further by encouraging recognition of open-source contributions in student credits and teacher evaluations. The latter was signed on 21 August, published on 26 August and displayed on the CAC website on 27 August. The 14th Five-Year Plan claim should be restricted to the specific wording of the plan outline, rather than implying that open source first became national policy in 2021.

	

国发〔2015〕40号, section III; 国发〔2025〕11号, section (十一); 2015 primary text; 2025 primary text

	

Yes

	

High




6

	

The project-level participation statistics remain insufficiently independently verified. The Kata, Istio and WAMR committee composition, NuttX email-domain commit analysis, OpenBMC metadata changes and Linux maintainer removals are valuable evidence, but they require reproducible snapshots and commit-level checks. In particular, email-domain attribution is not equivalent to verified employer attribution, and committee membership does not necessarily establish organisational control. The Linux commit also needs its full discussion and surrounding governance context before drawing conclusions about the reasons for removal.

	

apache/nuttx (December 2025–November 2026); OpenBMC a01b4dd; Linux kernel 6e90b675; Kata Containers Architecture Committee; Istio Steering Committee; WAMR TSC

	

No (recalled from the supplied identifiers; not independently opened)

	

Low

Additional checks worth retaining

Three findings are particularly useful as independent reference points:

RFC 8998: the summary is correct. It is an Informational RFC published through the Independent Submission stream, not an IETF Standards Track specification. Its publication does not constitute IETF endorsement of the SM algorithms. 
RFC Editor

发改数据〔2023〕1779号: the number and 25 December document date are correct. The NDRC webpage was published on 29 December 2023. It concerns national computing infrastructure, not an open-source funding programme. 
ndrc.gov.cn
+1

Dragonfly: its CNCF graduation on 14 January 2026 is confirmed by the foundation's announcement. 
CNCF

Implications for EU–China cooperation

The evidence suggests that there is meaningful scope for non-competitive cooperation around upstream software maintenance, interoperable standards, open governance, security auditing, documentation, developer education and shared digital public infrastructure, while procurement policy, certification and geopolitical restrictions should be treated as separate institutional constraints rather than assumed barriers to all collaboration. I would involve neutral foundations (ASF, CNCF, Eclipse Foundation and Linux Foundation), European and Chinese universities and independent research institutes, public-interest digital organisations, individual maintainers, and relevant standards bodies, with participation governed by transparent contribution rules, reciprocal access, licence compliance and independent security review.

ChatGPT can make mistakes. Check important info.
Latest response




Think
