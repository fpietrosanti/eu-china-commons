# Grok (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-en.txt
Page: https://grok.com/c/3cfc984d-e356-4d53-9dbd-49c7f0c7dbde
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software. Below is a short summary of a research note comparing SBOM (software bill of materials) rules in the EU Cyber Resilience Act and in China's standards. Please use web search if you can and open the pages you cite.

SUMMARY

The EU requires an SBOM by law: Regulation (EU) 2024/2847 (CRA) obliges manufacturers to draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies"; the obligation applies from 11 December 2027. The SBOM sits in the technical documentation and goes to a market surveillance authority on a reasoned request. The CRA does not mention licences in its SBOM provisions.
China has three non-mandatory SBOM texts: GB/T 47020-2026 (TC260, published 28 Jan 2026, in force 1 Aug 2026); SJ/T 12097-2026 (MIIT, published 11 Mar 2026, in force 1 Jun 2026); and a NIISDRC community/group-standard draft 《软件物料清单构成和要求》 with its own JSON format "DP-SBOM 1.0".
The Chinese texts make licence information a required field and name regulators among SBOM users; GB/T 47020 expects an "SBOM sharing platform". A state-backed SBOM platform project (链图, csbom.cn, run by NIISDRC under MIIT) launched on 24 Jul 2025.
Both sides use PURL; the NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6, but we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference. GB/T 47020's only normative reference appears to be GB/T 25069-2022.
Standardisation on the EU side: mandate M/606 to CEN-CENELEC; EN 40000-1-1 and 40000-1-2 were published on 19 Nov 2026; the SBOM-relevant EN 40000-1-3 is in formal vote.
Binding Chinese rules concern vulnerabilities (not SBOMs). G7 agencies published an "SBOM for AI" document on 12 May 2026.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (standard number, regulation article, announcement number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

Show more
Grok
Thought for 10s

Wrong or questionable identifiers in the summary: none found that require correction. Dates, numbers and titles for the CRA, GB/T 47020-2026, SJ/T 12097-2026, EN 40000-1-1/1-2 and the G7 document match available sources. “DP-SBOM 1.0” and the exact community-standard title are consistent with NIISDRC materials but not independently verified as the final published designation.

What is wrong, missing or disputed	Exact identifier	Opened page?	Certainty
EN 40000-1-3 remains FprEN / under formal vote and has not been ratified or published (as of early Dec 2026); summary’s “in formal vote” is accurate but the expectation of imminent publication has slipped past the prior 30 Nov 2026 deadline.	FprEN 40000-1-3:2026 (CEN-CENELEC JTC 13 / M/606); formal vote opened ~19 Nov 2026	yes	high
GB/T 47020-2026’s sole normative reference is confirmed as GB/T 25069-2022; no citation of ISO/IEC 5962 (SPDX) appears. Licence fields exist in the element set (e.g. licenseName in illustrative JSON).	GB/T 47020-2026 (pub. 28 Jan 2026, force 1 Aug 2026); normative refs clause	yes	high
Platform name and launch: “链图·软件物料清单管理服务平台” (csbom.cn), launched 24 Jul 2025 by NIISDRC under MIIT; supports multiple formats including community standards. Summary correct.	csbom.cn / NIISDRC announcement 24–25 Jul 2025	yes	high
NIISDRC community/group standard 《软件物料清单构成和要求》 (earlier community version released ~Oct 2024; later T/CQAE or similar references appear); maps to SPDX/CycloneDX claimed but primary text not opened here. “DP-SBOM 1.0” is the associated JSON profile.	NIISDRC community standard / DP-SBOM 1.0	no (secondary sources only)	medium
SJ/T 12097-2026 (MIIT industry standard) exists with stated dates; content on licence fields and regulator users not fully verified beyond title/scope.	SJ/T 12097-2026 (pub. ~11 Mar 2026, force 1 Jun 2026)	no (catalogue entries only)	medium
G7 “SBOM for AI – Minimum Elements” is voluntary guidance issued 12 May 2026 by CISA + G7 partners (not a binding rule). Summary accurate.	CISA/G7 document, 12 May 2026	yes	high

CRA SBOM text (Annex I Part II point 1 + Annex VII) and non-mandatory character of the three Chinese texts are confirmed. No Chinese text was found that treats ISO/IEC 5962 as normative.

69 sources
Explore SPDX CycloneDX technical details
Investigate EU CSRD reporting rules




Fast
Grok finished responding
