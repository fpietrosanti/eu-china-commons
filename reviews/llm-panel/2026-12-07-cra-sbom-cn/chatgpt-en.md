# ChatGPT (web, temporary chat) — EN — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-en.txt
Page: https://chatgpt.com/c/6b1682d9-42b4-83ed-84e5-3eb75d356f7c
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software. Below is a short summary of a research note comparing SBOM (software bill of materials) rules in the EU Cyber Resilience Act and in China's standards. Please use web search if you can and open the pages you cite. SUMMARY The EU requires an SBOM by law: Regulation (EU) 2024/2847 (CRA) obliges manufacturers to draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies"; the obligation applies from 11 December 2027. The SBOM sits in the technical documentation and goes to a market surveillance authority on a reasoned request. The CRA does not mention licences in its SBOM provisions. China has three non-mandatory SBOM texts: GB/T 47020-2026 (TC260, published 28 Jan 2026, in force 1 Aug 2026); SJ/T 12097-2026 (MIIT, published 11 Mar 2026, in force 1 Jun 2026); and a NIISDRC community/group-standard draft 《软件物料清单构成和要求》 with its own JSON format "DP-SBOM 1.0". The Chinese texts make licence information a required field and name regulators among SBOM users; GB/T 47020 expects an "SBOM sharing platform". A state-backed SBOM platform project (链图, csbom.cn, run by NIISDRC under MIIT) launched on 24 Jul 2025. Both sides use PURL; the NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6, but we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference. GB/T 47020's only normative reference appears to be GB/T 25069-2022. Standardisation on the EU side: mandate M/606 to CEN-CENELEC; EN 40000-1-1 and 40000-1-2 were published on 19 Nov 2026; the SBOM-relevant EN 40000-1-3 is in formal vote. Binding Chinese rules concern vulnerabilities (not SBOMs). G7 agencies published an "SBOM for AI" document on 12 May 2026. TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (standard number, regulation article, announcement number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.
Temporary chat
You said:
I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software. Below is a short summary of a research note comparing SBOM (software bill of materials) rules in the EU Cyber Resilience Act and in China's standards. Please use web search if you can and open the pages you cite.

SUMMARY
- The EU requires an SBOM by law: Regulation (EU) 2024/2847 (CRA) obliges manufacturers to draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies"; the obligation applies from 11 December 2027. The SBOM sits in the technical documentation and goes to a market surveillance authority on a reasoned request. The CRA does not mention licences in its SBOM provisions.
- China has three non-mandatory SBOM texts: GB/T 47020-2026 (TC260, published 28 Jan 2026, in force 1 Aug 2026); SJ/T 12097-2026 (MIIT, published 11 Mar 2026, in force 1 Jun 2026); and a NIISDRC community/group-standard draft 《软件物料清单构成和要求》 with its own JSON format "DP-SBOM 1.0".
- The Chinese texts make licence information a required field and name regulators among SBOM users; GB/T 47020 expects an "SBOM sharing platform". A state-backed SBOM platform project (链图, csbom.cn, run by NIISDRC under MIIT) launched on 24 Jul 2025.
- Both sides use PURL; the NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6, but we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference. GB/T 47020's only normative reference appears to be GB/T 25069-2022.
- Standardisation on the EU side: mandate M/606 to CEN-CENELEC; EN 40000-1-1 and 40000-1-2 were published on 19 Nov 2026; the SBOM-relevant EN 40000-1-3 is in formal vote.
- Binding Chinese rules concern vulnerabilities (not SBOMs). G7 agencies published an "SBOM for AI" document on 12 May 2026.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (standard number, regulation article, announcement number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.
Show more
Worked for 21s
ChatGPT said:
Identifiers requiring correction or addition

I found no convincing evidence that either Chinese national/industry standard number is incorrect:

GB/T 47020-2026 — correct.

SJ/T 12097-2026 — correct.

Important addition: T/CQAE 19004-2025, 软件物料清单构成和要求 (Software Bill of Materials: Composition and Requirements). This appears to be a published group standard, not merely a draft. It should be investigated before describing the Chinese landscape as three texts consisting of two standards and one draft. 
信息安全知识库
+1

Ranked corrections and research gaps

Rank

	

(1) What is wrong, missing or disputed in the summary

	

(2) Exact identifier / reference

	

(3) I opened the page

	

(4) Confidence




1

	

The Chinese community-standard picture is incomplete and potentially outdated. NIISDRC announced publication of its community SBOM standard, 《软件物料清单构成和要求》, on 24 October 2024. Separately, evidence identifies a published group standard T/CQAE 19004-2025, published on 30 May 2025 and effective 30 June 2025. The latter is particularly important: the summary should distinguish the original community edition, subsequent draft/revision and formally published group standard. I could not establish whether DP-SBOM 1.0 is identical to either document.

	

T/CQAE 19004-2025; NIISDRC announcement: CICS-CERT, 25 October 2024. Publication information: 2025 SBOM developments. DP-SBOM 1.0: not sure.

	

Yes, for CICS-CERT; no, for the complete T/CQAE standard.

	

High for the missing community-standard history; medium for the T/CQAE details.




2

	

The CRA's legal references need greater precision. The SBOM obligation is in Annex I, Part II, point 1, rather than being an independently formulated Article 13 SBOM obligation. Article 13 establishes manufacturers' broader obligations. Annex VII, point 2(b), includes the SBOM in the technical documentation's vulnerability-handling description; point 8 addresses provision on a reasoned request from a market surveillance authority, where applicable. Also, the SBOM need not be made public. The summary is broadly correct about the absence of an express licence-field requirement.

	

Regulation (EU) 2024/2847: Article 13; Annex I, Part II(1); Article 31; Annex VII, points 2(b) and 8; Recital 77. EUR-Lex official text. Article 71(2): 11 December 2027, subject to the separate earlier application dates for other provisions.

	

Yes, attempted; EUR-Lex's browser page returned an anti-bot screen. The official text was retrieved in search results.

	

High.




3

	

EN 40000-1-3's status is more problematic than the summary suggests. As of 7 December 2026, it appears not to have been ratified or delivered. The available status is final draft (FprEN), not simply an unspecified standard in formal vote. Its delivery deadline was reportedly extended to 30 November 2026, which has passed. This is especially important because it is the standard dealing with vulnerability handling and therefore most relevant to SBOM requirements.

	

M/606; Commission Implementing Decision C(2025) 618 final; subsequent Implementing Decision C(2026) 7861 final; EN 40000-1-3. CEN-CENELEC announcement, 19 November 2026; status analysis, 7 December 2026.

	

Yes, both pages.

	

High for the two published standards; medium-high for the outstanding EN 40000-1-3 status.




4

	

The Chinese platform's institutional description should be more precise. The official announcement says the National Industrial Information Security Development Research Center (国家工业信息安全发展研究中心) led the construction of 链图, together with 11 consortium members. It does not establish that the platform is directly operated by MIIT itself. Distinguish the institution's relationship with the ministry from the platform's actual operator and governance arrangements. Its launch date, 24 July 2025, is corroborated.

	

链图·软件物料清单管理服务平台; official announcement: CICS-CERT, 25 July 2025; platform: https://www.csbom.cn.

	

Yes, announcement; no, platform's operational/legal terms.

	

High for launch and construction leadership; medium for operational governance.




5

	

The GB/T normative-reference claim needs primary-text verification. The official standards database confirms that TC260 (全国网络安全标准化技术委员会) is the responsible technical committee for the standard project. However, the public catalogue entry does not establish that GB/T 25069-2022 is its sole normative reference. That requires examination of the actual standard's normative-reference clause. I would not repeat the exclusivity claim as established fact without that check.

	

GB/T 47020-2026; project 20243686-T-469; claimed reference GB/T 25069-2022. Official GB/T record; TC260 project record.

	

Yes, both catalogue pages; no, complete standard text.

	

High for TC260 attribution; low for the sole-reference assertion.




6

	

The G7 AI document's date and status are correct, but its regulatory significance should be distinguished from the SBOM standards. It is supplemental guidance, not a binding G7 SBOM regulation. The official US announcement confirms publication on 12 May 2026 and describes the minimum elements as recommendations to supplement general SBOM elements.

	

Software Bill of Materials for AI – Minimum Elements, 12 May 2026. CISA official announcement; ANSSI publication.

	

Yes, both pages.

	

High.

Additional observations

The two Chinese standard identifiers and their publication/effective dates are corroborated by the official standards databases: GB/T 47020-2026 and SJ/T 12097-2026. 
openstd.samr.gov.cn
+1

The CEN-CENELEC announcement confirms publication of EN 40000-1-1 and EN 40000-1-2 on 19 November 2026. 
CEN-CENELEC

I have not independently verified the DP-SBOM 1.0 field mapping, the precise licence-field requirements in both Chinese standards, or the claimed PURL implementation. These should remain research questions rather than be treated as established findings.

My strongest recommendation: resolve the relationship between the 2024 NIISDRC community standard, T/CQAE 19004-2025 and the DP-SBOM 1.0 draft before using the three-text classification as the foundation of the EU–China comparison.

ChatGPT can make mistakes. Check important info.
Latest response




Think
