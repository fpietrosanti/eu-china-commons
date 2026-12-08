# Mistral Le Chat (web) — EN — 2026-12-08

Prompt file: protocols/llm-panel/ext-report-cn-oss-landscape-en.txt
Page: https://chat.mistral.ai/work/62ed2626-0ebe-4e1b-81dd-6a6c13c61602
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software and the digital commons. Below is a short summary of our research note reviewing an external report, "China's Open-Source Technology: Landscape and History" (November 2026), and checking its claims against primary sources; please use web search if you can and open the pages you cite.




SUMMARY

\- The report (149 pages, English, no author or institution named in the PDF) maps 504 projects: 250 Chinese open source, 106 Chinese commercial, 112 international upstreams and 36 standards; repository data collected on 2026-11-22. We checked 70 of its claims against archived primaries: 18 confirmed, 28 partly, 1 not supported, 23 not archived.

\- Policy: 国发〔2015〕40号 (Internet Plus, 2015) already calls for open-source communities and foundations, so the 14th Five-Year Plan is only the first five-year plan outline to name open source. The "AI+" opinions 国发〔2025〕11号 (21 Aug 2025), section (十一), encourage universities to count open-source contributions towards student credits and teacher evaluation. Other texts: 发改数据〔2023〕1779号 (25 Dec 2023); the MoF operating-system procurement standard 财库〔2023〕34号 (Dec 2023); the Beijing measure 京经信发〔2025〕56号 (24 Dec 2025).

\- State Council General Office Doc. No. 34/2025 defines a "domestic product" by place of production plus component-cost share, for goods, with a 20% price deduction; intangible assets are excluded and discrimination by investor nationality is forbidden, so code origin plays no role.

\- The CNITSEC 安全可靠测评 is voluntary and becomes binding only through category procurement standards. Nine results announcements were published Dec 2023–Sep 2026, the latest No. 3 of 2026 (20 Sep 2026), which lists no office suites. Announcement No. 1 of 2023 (26 Dec 2023, co-issued with the 国家保密科技测评中心; https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html) is valid for three years, so it lapses on 26 Dec 2026 unless renewed.

\- Funding amounts concern chips, not open source: Big Fund phase II, RMB 204.15 bn registered capital, term 22 Oct 2019 to 21 Oct 2029, MoF 11.02%; phase III, RMB 344 bn registered capital (May 2024), CCB and ICBC RMB 21.5 bn (6.25%) each, paid in within 10 years. Both are committed, not disbursed, capital.

\- Foundations: as of 22 Nov 2026, 27 Apache top-level projects, 8 podlings and 28 CNCF projects (6 graduated) of Chinese origin. Karmada graduated from CNCF on 7 Sep 2026 and Dragonfly in 2026 (CNCF page dated 14 Jan 2026); HugeGraph left the Incubator on 21 Jan 2026 (ASF announcement 12 Feb 2026); Apache Fesod became a TLP on 24 Nov 2026. CNCF archived Curve (26 Oct 2024) and SuperEdge (25 Mar 2025). DiDi donated Nightingale to the CCF Open Source Development Committee on 11 May 2022. Linux kernel commit 6e90b675 (18 Oct 2024) removed maintainers "due to various compliance requirements".

\- Cross-participation: Ant Group and ISCAS hold 2 of the 7 Kata Containers Architecture Committee seats; Alibaba holds 1 of 13 Istio Steering Committee seats; the WAMR TSC has 12 members (4 Intel, 2 Ant Group, 1 Xiaomi, 2 Siemens, 1 each Sony, Amazon, Midokura); xiaomi.com addresses authored 3,775 of 8,770 (43%) non-merge commits in apache/nuttx, Dec 2025–Nov 2026; OpenBMC commit a01b4dd (3 Jan 2024) removed meta-inspur, and meta-ieisystem has been active since Jul 2024.

\- Standards and security: RFC 8998 (SM ciphers in TLS 1.3) is an Informational RFC on the Independent Submission stream; T/CESA 1248-2023 (chiplets) is unverified; SAIC is a member of AGL (2019), not of Eclipse S-CORE. In Dec 2021 MIIT suspended part of its cooperation with Alibaba Cloud after Log4Shell was reported to Apache before domestic authorities.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (document number, standard number, announcement number, commit, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.




In two sentences: what does this mean for non-competitive EU–China cooperation on the digital commons, and which actors would you involve?

Show more
2:06am
Ran a web search · Ran 6 searches

I verified the most load-bearing identifiers against primary sources. All of the headline identifiers in the summary that I could check are correct: 国发〔2025〕11号 (dated 21 Aug 2025), the CNITSEC 安全可靠测评公告 (2023年第1号) URL with three-year validity, Big Fund III's RMB 344 bn registered capital (company registered 24 May 2024), Karmada's CNCF graduation (7 Sep 2026), Apache Fesod's TLP (announced 24 Nov 2026), and kernel commit 6e90b675cf942e50c70e8394dfb5862975c3b3b2 (18 Oct 2024, "due to various compliance requirements"). No identifiers need correcting; the items below are the ones I could not confirm or find disputed.

#
	
What is wrong, missing or disputed
	
Identifier
	
Opened the page?
	
Confidence

1	Dragonfly's CNCF graduation is dated "2026" with a CNCF page of 14 Jan 2026; Dragonfly is generally reported as having graduated earlier, so the graduation year may be wrong or conflated with a page update	CNCF Dragonfly graduation announcement (URL not verified)	no (recalled from memory)	medium
2	"State Council General Office Doc. No. 34/2025" defining "domestic product" (production location + component-cost share, 20% price deduction, goods only): the substantive criteria match reporting on the government-procurement "本国产品" standard, but I could not confirm the exact document number/issuer	国办发〔2025〕34号 (number not sure)	no (recalled from memory)	medium
3	Big Fund II figures (RMB 204.15 bn registered capital, term 22 Oct 2019–21 Oct 2029, MoF 11.02%) are consistent with my memory of the establishment filing, but I did not verify them this session	国家集成电路产业投资基金二期股份有限公司 registration	no (recalled from memory)	medium
4	国发〔2015〕40号 (Internet Plus) does contain open-source language ("开源" in the action items), but the summary's specific claim that it "calls for open-source communities and foundations" should be quoted against the text; document number itself is correct	国发〔2015〕40号	no (recalled from memory)	medium
5	T/CESA 1248-2023 (chiplet standard) — unverified; I found nothing this session and do not confirm the number	T/CESA 1248-2023	no (recalled from memory)	low
6	京经信发〔2025〕56号 (Beijing measure, 24 Dec 2025) — unverified; number and date not confirmed	京经信发〔2025〕56号	no (recalled from memory)	low

Pages I opened and confirmed: the CNITSEC announcement ( https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html, 26 Dec 2023, co-issued with 国家保密科技测评中心, valid three years), the CNCF Karmada graduation announcement, gov.cn's 国发〔2025〕11号 text, CCTV/中证网 reporting on Big Fund III, the ASF blog/Incubator pages on Fesod (graduated from Incubator 18 Nov 2026 per status page; ASF announcement 24 Nov 2026), and the Linux commit patch.

Implication: the verified picture shows deep, structural Chinese integration into global commons governance (CNCF/ASF seats, kernel maintainership, procurement rules) running alongside instrument-based state levers that govern goods and chips but not code origin, which means non-competitive EU–China cooperation on the digital commons is institutionally feasible today. Involve the neutral, shared-governance venues where both sides already sit and have reciprocity: ASF, CNCF, the Linux Foundation, OpenBMC and Kata Containers communities, plus European actors (Eclipse Foundation, EU policy units) and Chinese counterparts (ISCAS, OpenAtom, CCF ODC) on project-governance terms rather than state-to-state procurement terms.

Sources
2:06am
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
EU–China open-source research review
