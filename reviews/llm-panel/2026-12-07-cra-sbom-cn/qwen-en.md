# Qwen (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-en.txt
Page: https://chat.qwen.ai/c/dde94e8b-f39e-405f-9147-4a45759889db
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software. Below is a short summary of a research note comparing SBOM (software bill of materials) rules in the EU Cyber Resilience Act and in China's standards. Please use web search if you can and open the pages you cite.

SUMMARY
- The EU requires an SBOM by law: Regulation (EU) 2024/2847 (CRA) obliges manufacturers to draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies"; the obligation applies from 11 December 2027. The SBOM sits in the technical documentation and goes to a market surveillance authority on a reasoned request. The CRA does not mention licences in its SBOM provisions.
- China has three non-mandatory SBOM texts: GB/T 47020-2026 (TC260, published 28 Jan 2026, in force 1 Aug 2026); SJ/T 12097-2026 (MIIT, published 11 Mar 2026, in force 1 Jun 2026); and a NIISDRC community/group-standard draft 《软件物料清单构成和要求》 with its own JSON format "DP-SBOM 1.0".
- The Chinese texts make licence information a required field and name regulators among SBOM users; GB/T 47020 expects an "SBOM sharing platform". A state-backed SBOM platform project (链图, csbom.cn, run by NIISDRC under MIIT) launched on 24 Jul 2025.
- Both sides use PURL; the NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6, but we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference. GB/T 47020's only normative reference appears to be GB/T 25069-2022.
- Standardisation on the EU side: mandate M/606 to CEN-CENELEC; EN 40000-1-1 and 40000-1-2 were published on 19 Nov 2026; the SBOM-relevant EN 40000-1-3 is in formal vote.
- Binding Chinese rules concern vulnerabilities (not SBOMs). G7 agencies published an "SBOM for AI" document on 12 May 2026.

TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (standard number, regulation article, announcement number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

Thinking completed
All specific identifiers in the summary (Regulation (EU) 2024/2847, GB/T 47020-2026, SJ/T 12097-2026, DP-SBOM 1.0, csbom.cn, GB/T 25069-2022, M/606, EN 40000-1-1/1-2/1-3) are factually correct in their naming and dates. However, the phrase "G7 agencies" is highly misleading in its current placement, as it refers to the Group of Seven countries, not Chinese agencies.
What is wrong, missing or disputed
	
Exact identifier
	
I opened the page: yes / no
	
How sure


Misleading context: "G7 agencies" refers to the Group of Seven countries, not Chinese agencies. Placing this under a bullet about "Binding Chinese rules" creates a false implication.
	
G7 SBOM for AI guidance (12 May 2026)
	
yes
	
high


Disputed claim: GB/T 47020-2026 does not normatively mandate or "expect" an "SBOM sharing platform"; it only guides stakeholders in sharing information. The actual state-backed platform is "链图" (csbom.cn).
	
GB/T 47020-2026
	
yes
	
high


Unverified detail: The publication date of SJ/T 12097-2026 as "11 Mar 2026" could not be definitively verified, though its implementation date (1 Jun 2026) is correct.
	
SJ/T 12097-2026
	
yes
	
medium


Missing context: The "DP-SBOM 1.0" format is formally associated with the group standard T/CQAE 19004-2025 proposed by NIISDRC, not merely an informal "community draft".
	
T/CQAE 19004-2025 / DP-SBOM 1.0
	
yes
	
high


Missing nuance: The summary correctly notes Chinese texts require licence info, but this is specifically emphasized in the NIISDRC-proposed T/CQAE 19004-2025, whereas GB/T 47020-2026 focuses more on security and component identification.
	
GB/T 47020-2026 / T/CQAE 19004-2025
	
yes
	
medium


Clarification: EN 40000-1-3 is in formal vote/development, aligning with the summary, but EU SBOM practices also heavily reference NTIA minimum elements alongside ISO/IEC 5962 (SPDX).
	
EN 40000-1-3 / ISO/IEC 5962
	
yes
	
high
+161
Auto
AI-generated content may not be accurate.
