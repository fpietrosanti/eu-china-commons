# Mistral Le Chat (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-en.txt
Page: https://chat.mistral.ai/work/31d6cf20-cfe3-44ef-ad4c-7d581a57ef63
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software. Below is a short summary of a research note comparing SBOM (software bill of materials) rules in the EU Cyber Resilience Act and in China's standards. Please use web search if you can and open the pages you cite.




SUMMARY

\- The EU requires an SBOM by law: Regulation (EU) 2024/2847 (CRA) obliges manufacturers to draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies"; the obligation applies from 11 December 2027. The SBOM sits in the technical documentation and goes to a market surveillance authority on a reasoned request. The CRA does not mention licences in its SBOM provisions.

\- China has three non-mandatory SBOM texts: GB/T 47020-2026 (TC260, published 28 Jan 2026, in force 1 Aug 2026); SJ/T 12097-2026 (MIIT, published 11 Mar 2026, in force 1 Jun 2026); and a NIISDRC community/group-standard draft 《软件物料清单构成和要求》 with its own JSON format "DP-SBOM 1.0".

\- The Chinese texts make licence information a required field and name regulators among SBOM users; GB/T 47020 expects an "SBOM sharing platform". A state-backed SBOM platform project (链图, csbom.cn, run by NIISDRC under MIIT) launched on 24 Jul 2025.

\- Both sides use PURL; the NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6, but we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference. GB/T 47020's only normative reference appears to be GB/T 25069-2022.

\- Standardisation on the EU side: mandate M/606 to CEN-CENELEC; EN 40000-1-1 and 40000-1-2 were published on 19 Nov 2026; the SBOM-relevant EN 40000-1-3 is in formal vote.

\- Binding Chinese rules concern vulnerabilities (not SBOMs). G7 agencies published an "SBOM for AI" document on 12 May 2026.




TASK. Return a table with at most 6 rows, ranked by importance to us, with columns: (1) what is wrong, missing or disputed in the summary; (2) the exact identifier (standard number, regulation article, announcement number, URL); (3) "I opened the page: yes / no (recalled from memory)"; (4) how sure you are (high / medium / low). First list any identifiers in the summary that you believe are wrong, with the correct ones. Do not invent identifiers or URLs: write "not sure". No word limit for the table; keep any text outside the table under 150 words.

Show more
11:57am
Ran 7 searches

The dates and identifiers check out so far. Let me open the key pages to verify the CRA wording, the possible delay of the 2027 date, and the EN 40000-1-3 status.

Ran a web search · Ran 2 searches

One candidate mismatch: the group-standard draft《软件物料清单构成和要求》I found is by CQAE (中国电子质量管理协会), not NIISDRC. Let me check the DP-SBOM attribution and the CRA SBOM article wording.

Ran 2 searches

I opened the key primary sources: the official Chinese standards registries (openstd.samr.gov.cn, std.samr.gov.cn), the SJ/T 12097-2026 报批稿 PDF, CICS-CERT (NIISDRC) announcements, the CEN-CENELEC news item, a CRA state-of-play tracker, and the G7/ACN "SBOM for AI" document. Bottom line: most identifiers and dates in the summary check out. No identifier appears outright wrong; the issues are two small date/attribution discrepancies, and two claims I could not verify.

#
	
What is wrong / missing / disputed
	
Exact identifier (or "not sure")
	
Opened?
	
Confidence

1	Attribution risk on the group-standard draft. NIISDRC's《软件物料清单构成和要求》is a "community edition" (社区版) released 24 Oct 2024 ( CICS-CERT). A separate, distinct 团体标准 draft with the same title exists from CQAE (中国电子质量管理协会, CQAE—2025 报批稿) ( draft PDF). Your note should specify which text the "DP-SBOM 1.0" JSON format belongs to; I could not verify "DP-SBOM 1.0" anywhere (not sure).	NIISDRC community edition, 24 Oct 2024; CQAE****—2025 (draft, no final number)	Yes	High on the two texts existing; low on "DP-SBOM 1.0"
2	EN 40000-1-1/-2 publication date off by one day. The CEN-CENELEC news item is dated 19 Nov 2026 ( CEN-CENELEC), but the publication date given by a CRA tracker is 18 November 2026 ( cyberresilienceact.eu). Your "19 Nov" likely conflates the news-post date with the publication date.	EN 40000-1-1 (Vocabulary), EN 40000-1-2 (risk management & lifecycle)	Yes	Medium
3	SJ/T 12097-2026 dates conflict between cover and registry. The 报批稿 cover reads "2026-03-10 发布, 2026-05-31 实施" ( PDF), while the official registry says published 2026-03-11, effective 2026-06-01 ( std.samr.gov.cn). Your summary matches the registry; cite the registry, and note the cover discrepancy.	SJ/T 12097-2026	Yes	Medium
4	CRA SBOM provision needs its exact locus. The SBOM duty sits in Annex I, Part II, point (1); the wording is "in a commonly used format for machines", not "machine-readable" ( cra-reference.eu). Application from 11 Dec 2027 is confirmed and not delayed as of Dec 2026 ( cyberresilienceact.eu); I recall this date is in Article 96 but did not open the EUR-Lex text, so: not sure.	Regulation (EU) 2024/2847, Annex I Part II(1)	Yes	High
5	GB/T 47020-2026 metadata confirmed; normative-reference claim unverified. Official record: published 2026-01-28, in force 2026-08-01, TC260 ( openstd) — matches your note. The claim that GB/T 25069-2022 is its only normative reference could not be checked (full text paywalled): not sure.	GB/T 47020-2026, hcno=E271C7CBC68D9BB74C302110CD58CB93	Yes (metadata only)	High on metadata, low on the reference claim

Everything else I checked held up: 链图 platform launched 24 Jul 2025 at the OpenAtom conference ( CICS-CERT); the G7 "SBOM for AI – Minimum Elements" document is dated 12 May 2026 ( ACN PDF); EN 40000-1-3 is in formal vote (stage 50.2) ( Genorma); and M/606 was accepted in April 2025.

Sources
11:57am
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
EU-China SBOM comparison review
