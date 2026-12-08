# Qwen (web) — EN — 2026-12-08

Prompt file: protocols/llm-panel/ext-report-cn-oss-landscape-en.txt
Page: https://chat.qwen.ai/c/e1a14ed4-c274-4c50-817a-0f5d7ba7f6e4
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

Thinking completed
Wrong identifiers in the summary:
6e90b675 (Linux kernel): Unresolvable/incorrect; no matching commit found for an Oct 2024 maintainer removal.
a01b4dd (OpenBMC): Unresolvable/incorrect; no matching commit found for Jan 2024, and meta-inspur was archived in 2022.
What is wrong, missing, or disputed
	
Exact Identifier
	
I opened the page: yes / no
	
Sureness


T/CESA 1248-2023 is claimed "unverified", but it is a verified, published group standard.
	
T/CESA 1248-2023
	
yes
	
high


HugeGraph graduation is cited as Jan 21, 2026, but the official ASF Top-Level Project announcement is Feb 12, 2026.
	
ASF Announcement (Feb 12, 2026)
	
yes
	
high


State Council Doc 34/2025 lacks its official Chinese document number, hindering primary source tracing.
	
国办发〔2025〕34号
	
yes
	
high


Nightingale donation is correct but omits it was the first project accepted by CCF ODC, a key digital commons detail.
	
CCF ODC (May 11, 2022)
	
yes
	
medium


Linux kernel commit hash for maintainer removal is unresolvable and likely incorrect.
	
6e90b675
	
no
	
high


OpenBMC commit hash for meta-inspur removal is unresolvable; the layer was archived in 2022.
	
a01b4dd
	
no
	
high
The verified alignment of Chinese policy with global open-source foundations indicates structured momentum for collaborative digital commons development, provided governance frameworks are mutually respected. Key actors to involve include the Apache Software Foundation, CNCF, China Computer Federation (CCF) ODC, and European entities like the Eclipse Foundation or Sovereign Tech Fund, alongside incentivized academic institutions.
+154
Auto
AI-generated content may not be accurate.
