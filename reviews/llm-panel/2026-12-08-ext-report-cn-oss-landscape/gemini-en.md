# Gemini (web) — EN — 2026-12-08

Prompt file: protocols/llm-panel/ext-report-cn-oss-landscape-en.txt
Page: https://gemini.google.com/app/e5fa3ad47bf70be0
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-s…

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

Gemini ha detto

Identifier check: None of the specific identifiers in the summary were proven wrong in search results, though "State Council General Office Doc. No. 34/2025" is formally issued as 国办发〔2025〕34号. 
Verification status for T/CESA 1248-2023 and commit 6e90b675 is not sure from search results alone.   
湖北汽车工业学院

What is wrong, missing or disputed in the summary	Exact identifier	I opened the page: yes / no (recalled from memory)	How sure you are
Applies to goods in government procurement (effective 1 Jan 2026) and sets a 20% bid-evaluation price deduction for qualifying domestic products; summary omits formal Chinese doc number and effective date, and leaves open how dual-licensed or open-source software bundles are treated when only tangible goods qualify.	国办发〔2025〕34号	no (recalled from memory)	high
Confirms 安全可靠测评结果公告（2026年第3号） was published on 2026-09-20 under 安全可靠测评工作指南V4.0; summary omits whether office suites appear in earlier 2023–2026 announcements or how 2026 notices interact with the 26 Dec 2023 announcement's three-year validity.	安全可靠测评结果公告（2026年第3号） / [https://www.itsec.gov.cn/aqkkcp/cpgg/202609/t20260920_275291.html](https://www.itsec.gov.cn/aqkkcp/cpgg/202609/t20260920_275291.html)	no (recalled from memory)	high
Confirms Apache Fesod graduated as an Apache Top-Level Project on 24 Nov 2026; summary's remaining foundation, commit, and maintainer-removal counts/dates require direct primary inspection to verify.	Apache Fesod graduation (24 Nov 2026); commit 6e90b675 (not sure)	no (recalled from memory)	medium
Confirms RFC 8998 ("ShangMi (SM) Cipher Suites for TLS 1.3") is an Informational RFC on the Independent Submission stream; summary omits whether adoption in commercial or sovereign stacks differs from IETF standards-track consensus.	RFC 8998 ([https://www.rfc-editor.org/info/rfc8998/](https://www.rfc-editor.org/info/rfc8998/))	no (recalled from memory)	high
Confirms 发改数据〔2023〕1779号 (25 Dec 2023) covers integrated national computing power networks; summary notes it alongside other policy texts without detailing specific open-source or commons provisions.	发改数据〔2023〕1779号	no (recalled from memory)	medium
Confirms Big Fund Phase II (RMB 204.15 bn) and Phase III (RMB 344 bn, May 2024) target integrated circuits rather than open-source software; summary does not verify exact tranche disbursements or paid-in schedules.	Big Fund Phase II (RMB 204.15 bn) / Phase III (RMB 344 bn)	no (recalled from memory)	medium

For non-competitive EU–China cooperation on the digital commons, upstream foundations, standards bodies, and academic/non-profit consortia remain viable channels because open-source licensing and technical governance operate differently from hardware procurement or chip subsidies. We would involve neutral open-source foundations (such as ASF and CNCF maintainers), university research labs, European open-source/digital-commons institutes, and technical working groups on interoperability and security disclosure.




Auto

Si apre in una nuova finestra

Fai l'upgrade
Ricerca nel web in corso…
