# Gemini (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-en.txt
Page: https://gemini.google.com/app/5480cf60c3857a46
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-s…

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software. Below is a short summary of a research note comparing SBOM (software bill of materials) rules in the EU Cyber Resilience Act and in China's standards. Please use web search if you can and open the pages you cite.




SUMMARY

- The EU requires an SBOM by law: Regulation (EU) 2024/2847 (CRA) obliges manufacturers to draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies"; the obligation applies from 11 December 2027. The SBOM sits in the technical documentation and goes to a market surveillance authority on a reasoned request. The CRA does not mention licences in its SBOM provisions.

- China has three non-mandatory SBOM texts: GB/T 47020-2026 (TC260, published 28 Jan 2026, in force 1 Aug 2026); SJ/T 12097-2026 (MIIT, published 11 Mar 2026, in force 1 Jun 2026); and a NIISDRC community/group-standard draft 《软件物料清单构成和要求》 with its own JSON format "DP-SBOM 1.0".

- The Chinese texts make licence information a required field and name regulators among SBOM users; GB/T 47020 expects an "SBOM sharing platform". A state-backed SBOM platform project (链图, csbom.cn, run by NIISDRC under MIIT) launched on 24 Jul 2025.

- Both sides use PURL; the NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6, but we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference. GB/T 47020's only normative reference appears to be GB/T 25069-2022.

- Standardisation on the EU side: mandate M/606 to CEN-CENELEC; EN 40000-1-1 and 40000-1-2 were published on 19 Nov 2026; the SBOM-relevant EN 40000-1-3 is in formal vote.

- Binding Chinese rules concern vulnerabilities (not SBOMs). G7 agencies published an "SBOM for AI" document on 12 May 2026.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (standard number, regulation article, announcement number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

Gemini ha detto

Identifiers flagged for correction:

EN 40000-1-1 / EN 40000-1-2 publication date ("19 Nov 2026"): Published 18 Nov 2026 (FprEN 40000-1-3 formal vote opened 19 Nov 2026).
   
CVD Portal

EN 40000-1-3 scope ("the SBOM-relevant EN 40000-1-3"): FprEN 40000-1-3 covers vulnerability handling (CRA Annex I, Part II), not primarily SBOMs.
   
CVD Portal

Other summary identifiers (Regulation (EU) 2024/2847, GB/T 47020-2026, SJ/T 12097-2026, GB/T 25069-2022, M/606, csbom.cn) were not shown to be wrong in search results, though several underlying claims remain unverified from primary texts.

(1) What is wrong, missing or disputed in the summary	(2) Exact identifier	(3) I opened the page: yes / no (recalled from memory)	(4) How sure you are
FprEN 40000-1-3 addresses vulnerability handling (Annex I, Part II) rather than SBOMs specifically; EN 40000-1-1 and EN 40000-1-2 were published on 18 Nov 2026 (not 19 Nov 2026), and no EN 40000 part yet carries an EU Official Journal citation for presumption of conformity.	FprEN 40000-1-3; EN 40000-1-1; EN 40000-1-2; [https://cvdportal.com/standards/en-40000](https://cvdportal.com/standards/en-40000)	no (recalled from memory / search snippets)	high
Summary omits the CRA's 10-year (or support-period) SBOM retention/technical-documentation context and its distinction between the 11 Sep 2026 vulnerability-reporting start and the 11 Dec 2027 main compliance date.	Regulation (EU) 2024/2847 (Annex I, Part II; Art. 13; Annex VII); [https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202402847](https://eur-lex.europa.eu/legal-content/EN/TXT/PDF/?uri=OJ:L_202402847)	no (recalled from memory / search snippets)	high
Search snippets confirm GB/T 47020-2026 (issued 28 Jan 2026, implemented 1 Aug 2026) and SJ/T 12097-2026 (implemented 1 Jun 2026) exist, but licence-field mandates, GB/T 25069-2022 as sole normative reference, and SJ/T 12097-2026's 11 Mar 2026 issue date are unverified from primary texts.	GB/T 47020-2026; SJ/T 12097-2026; GB/T 25069-2022; URL: not sure	no (recalled from memory / search snippets)	medium
The NIISDRC draft (《软件物料清单构成和要求》), DP-SBOM 1.0, csbom.cn / 链图 24 Jul 2025 launch, and absence of ISO/IEC 5962 citations are unverified from primary Chinese sources in search results.	DP-SBOM 1.0; csbom.cn; URL: not sure	no (recalled from memory / search snippets)	low
G7's Software Bill of Materials (SBOM) for AI: Minimum Elements was released 12 May 2026 following a June 2025 G7 shared vision, and CISA/partners issued updated 2026 Minimum Elements for a Software Bill of Materials on 29 Jul 2026.	[https://www.acn.gov.it/portale/documents/d/guest/g7-sbom-for-ai-miminum-elements_12-may-2026](https://www.acn.gov.it/portale/documents/d/guest/g7-sbom-for-ai-miminum-elements_12-may-2026); [https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/KI/SBOM-for-AI_minimum-elements.html](https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/KI/SBOM-for-AI_minimum-elements.html)	no (recalled from memory / search snippets)	high
Claim that binding Chinese rules concern vulnerabilities rather than SBOMs is unverified against primary Chinese statutes/regulations in search results.	not sure	no (recalled from memory / search snippets)	low




Auto

Si apre in una nuova finestra

Fai l'upgrade
Ricerca nel web in corso…
