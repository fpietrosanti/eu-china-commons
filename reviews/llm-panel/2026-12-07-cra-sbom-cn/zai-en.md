# GLM via Z.ai (web, free) — EN — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-en.txt
Page: https://chat.z.ai/c/994de56e-7e5d-4aa7-8d60-f8daa9a6247d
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
Show full message
Thought Process

I'll fact-check this research note carefully. Let me search for the key claims in parallel.

1 Searches

Good initial results. Let me search for more specific claims.

1 Searches

Strong confirmations on GB/T 47020 and SJ/T 12097. Now let me verify the EU standardisation items, the 链图 launch date, the NIISDRC DP-SBOM, and the G7 SBOM-for-AI document.

1 Searches

Let me verify the remaining items: 链图 launch date, DP-SBOM 1.0, and the G7 SBOM-for-AI document.

1 Searches

I have most of the picture. Let me search for the G7 SBOM-for-AI document specifically.

1 Searches

I have what I need. Here is the fact-check.

Identifiers in the summary that I believe are wrong:

"DP-SBOM 1.0" (NIISDRC JSON format) — I cannot verify this name. The NIISDRC standard 《软件物料清单构成和要求》 uses the "BOM-SW" data format and corresponds to the 团体标准 T/CQAE 19004-2025. It is also no longer a "draft" — NIISDRC released it as a "标准社区版" (community version) on 24 Oct 2024.

All other identifiers in the summary check out: Regulation (EU) 2024/2847 (CRA), 11 Dec 2027 application date; GB/T 47020-2026 (28 Jan 2026 → 1 Aug 2026); SJ/T 12097-2026 (11 Mar 2026 → 1 Jun 2026); M/606; EN 40000-1-1 and 1-2 published 19 Nov 2026; EN 40000-1-3 at FprEN stage; 链图 at csbom.cn launched 24 Jul 2025; G7 "SBOM for AI – Minimum Elements" published 12 May 2026.

#
	
WHAT IS WRONG, MISSING OR DISPUTED
	
EXACT IDENTIFIER (STANDARD / ARTICLE / ANNOUNCEMENT / URL)
	
I OPENED THE PAGE
	
CONFIDENCE

1	The summary calls the NIISDRC text a "community/group-standard draft" with its own JSON format "DP-SBOM 1.0". (a) The format name "DP-SBOM 1.0" could not be verified anywhere — the NIISDRC standard 《软件物料清单构成和要求》 uses the "BOM-SW" data format (the 链图 platform lists BOM-SW alongside SPDX/CycloneDX/SWID; the 2025 software-supply-chain white paper cites "BOM-SW-v2.0" as the format used by 中电金信 in Dec 2025). (b) It is no longer a draft: NIISDRC released the "标准社区版" on 24 Oct 2024. (c) The standard's number is the 团体标准 T/CQAE 19004-2025 — the summary omits this.	NIISDRC announcement (24 Oct 2024), "国家工业信息安全发展研究中心发布软件物料清单(SBOM)标准社区版《软件物料清单构成和要求》", https://cics-cert.org.cn/web_root/webpage/articlecontent_110021_1849378248492847106.html ; 团体标准 T/CQAE 19004-2025; format name "BOM-SW". "DP-SBOM 1.0" — not sure (could not locate any page using this identifier).	Yes (NIISDRC release page and secondary sources naming T/CQAE 19004-2025 / BOM-SW). No page naming "DP-SBOM 1.0" found.	High (on the existence/release status and on BOM-SW); Medium (on whether "DP-SBOM 1.0" is an alternative internal name vs. an error).
2	The summary states the NIISDRC draft "maps its fields to SPDX 2.2 and CycloneDX 1.6". I could not find a public source confirming the specific version pairing (2.2 and 1.6). The 链图 platform supports SPDX, CycloneDX, SWID and BOM-SW formats without naming fixed versions, and the NIISDRC release announcement does not specify version mapping. If you have a primary source, cite it; otherwise treat the specific versions as unverified.	《软件物料清单构成和要求》 (NIISDRC, 24 Oct 2024); 链图 platform description, https://www.cics-cert.org.cn/web_root/webpage/articlecontent_102004_1948564423723454466.html	Yes (NIISDRC and 链图 pages). No page found stating SPDX 2.2 / CycloneDX 1.6 mapping.	Medium.
3	The summary says "GB/T 47020 expects an 'SBOM sharing platform'". I could not find such an expectation in GB/T 47020 itself. The standard's scope (per NDLS catalogue) is "适用于指导软件供应链相关方之间进行软件物料清单信息的生成、共享和使用" — i.e., "sharing" as a use case among supply-chain parties, not a call for a state platform. The 链图 platform exists but is a NIISDRC project (csbom.cn, launched 24 Jul 2025), not a GB/T 47020 provision.	GB/T 47020-2026 "网络安全技术 软件物料清单数据格式" (TC260, SAMR); catalogue entry: https://www.ndls.org.cn/standard/detail/1a3e7088cd89887278835f18cbd94a63 ; 链图 launch: https://www.cics-cert.org.cn/web_root/webpage/articlecontent_102004_1948564423723454466.html	Yes (NDLS catalogue). The full GB/T 47020 text is paywalled, so I cannot fully exclude platform language elsewhere in the document.	Medium.
4	The summary correctly identifies Regulation (EU) 2024/2847 and the 11 Dec 2027 date but does not cite the article/annex where the SBOM obligation sits. The SBOM obligation is in Annex I, Part II, point (1) ("identify and document vulnerabilities and components, including by drawing up a software bill of materials in a commonly used, machine-readable format covering at the very least the top-level dependencies"). The placement in technical documentation and supply to market surveillance authorities on reasoned request is in Annex VII, point 8 (with Annex II point 9 on optional user access). The CRA does not specify an article-level SBOM duty — it lives in the annexes.	Regulation (EU) 2024/2847, Annex I Part II point (1) and Annex VII point 8; OJ L, 20.11.2024; https://eur-lex.europa.eu/eli/reg/2024/2847/oj	Yes (multiple secondary sources quoting Annex I and Annex VII by number, including cybeats.com and bernardoforcillo.com). I did not re-open EUR-Lex directly.	High.
5	The summary's observation that "GB/T 47020's only normative reference appears to be GB/T 25069-2022" is consistent with one official catalogue (NDLS lists only "GB/T 25069-2022 信息安全技术 术语" under "引用了下列标准"). However, the GB/T 47020 征求意见稿 (draft for comments) listed three normative references: GB/T 11457-2006, GB/T 25069-2022 and GB/T 36475-2018. The final published text may have been trimmed, but the claim should be confirmed against the purchased full text before relying on it in a comparative paper.	GB/T 47020-2026, §2 (规范性引用文件); NDLS catalogue: https://www.ndls.org.cn/standard/detail/1a3e7088cd89887278835f18cbd94a63 ; 征求意见稿 excerpts on renrendoc.com.	Yes (NDLS catalogue and 征求意见稿 excerpts). No — I did not purchase the final published GB/T 47020-2026 to verify §2 directly.	Medium.
6	The summary says "we found no Chinese text that cites ISO/IEC 5962 (SPDX) as a normative reference". Technically correct (ISO/IEC 5962 is not in the normative-references section of GB/T 47020-2026 or of the other Chinese SBOM texts). But the GB/T 47020 征求意见稿 does invoke ISO/IEC 5962-2021 in the body text — §7.2.2 on license names: "许可证名称（及其简称）遵循 ISO/IEC 5962-2021 中关于许可证名称和缩略名的规定". So while not a normative reference in the strict ISO/CEN sense, ISO/IEC 5962 is invoked as a binding content rule for the license-name field — a nuance worth flagging in an EU–China comparison.	GB/T 47020-2026 §7.2.2 (license-name field, 软件信息); ISO/IEC 5962:2021 (SPDX).	Yes (征求意见稿 excerpts on renrendoc.com). No — I did not purchase the final published GB/T 47020-2026 to confirm the §7.2.2 wording was retained verbatim.	Medium.
Plugins
Connect IM
GLM-5.2
Max
