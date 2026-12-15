---
id: 06-sbom-two-rulebooks
outlet: "LSE EUROPP (European Politics and Policy blog)"
outlet_status: open
language: en
words: 1104
ai_rule_of_outlet: "\"We do not accept wholly AI-generated content. AI used in the creation process must be declared and AI-generated elements are the author's responsibility.\" (https://blogs.lse.ac.uk/europpblog/submissions/). Also: \"Avoid promotional or partisan content.\" and \"Conflict of interest: Authors must disclose any financial or professional relationships that could be perceived to influence the content of their submission.\""
ai_compliance: "Declare AI use in the text (the Declarations paragraph is drafted). Before sending, rewrite the piece in your own words, re-check every figure against the sources in the fact sheet, and make the declaration true: say exactly which tools helped with research or drafting. Do not submit machine-written prose as it stands."
state: draft-for-rewrite
alternative_outlets: "IPS Journal (800-1,200 words, 150-200-word pitch, exclusive; draft pitch below); Tech Policy Press (800-1,500 words; no wholly AI-written text); Internet Policy Review op-ed (forbids generative AI authoring)"
---

# Software bills of materials: the EU and China are writing two rulebooks that can still meet

*From 11 December 2027 the EU requires manufacturers to hold an SBOM. China issued its own standards in 2026. Shared identifiers could let both serve those who maintain the code.*

On 11 December 2027 a manufacturer selling a connected product in the European Union has to be able to produce a list of the software inside it. The Cyber Resilience Act (Regulation (EU) 2024/2847) applies in full from that date (Article 71). It defines a software bill of materials, or SBOM, as "a formal record containing details and supply chain relationships of components included in the software elements of a product with digital elements" (Article 3(39)). Annex I sets the minimum depth at top-level dependencies. Reporting duties for actively exploited vulnerabilities have applied since 11 September 2026.

China wrote its own rulebook in the same year. GB/T 47020-2026, a national standard from the cybersecurity standards committee TC260, was published on 28 January 2026 and took effect on 1 August. SJ/T 12097-2026, an industry standard from the Ministry of Industry and Information Technology, was published on 11 March and took effect on 1 June. A third text, a group-standard draft from a state-backed research institute (NIISDRC), defines a JSON format of its own, DP-SBOM 1.0, and carries no standard number yet. All three are recommended, not mandatory. We found no Chinese rule that makes an SBOM compulsory.

A caution on evidence. I could read the official dates of GB/T 47020 but not its clause text, and what I say about SJ/T 12097 rests in part on a drafter's blog. The comparison below is a first map, not a legal opinion.

## Two rulebooks, one open question

Neither side has fixed the format. The Cyber Resilience Act accepts any "commonly used and machine-readable" format and lets the Commission specify one by implementing act (Article 13(24)). As of 11 December 2026 we found no such act, and the Commission's guidance published on 17 November 2026 does not mention SBOMs. In practice, Germany's BSI technical guideline TR-03183-2 asks for CycloneDX 1.6 or later, or SPDX 3.0.1 or later. In a 2026 survey by ENISA, the EU cybersecurity agency, 44% of respondents used CycloneDX and 29% used SPDX. ENISA's own technical advisory calls fragmentation of formats a significant challenge.

China, for its part, has built national formats instead of adopting either one. The group-standard draft includes an annex that maps its fields to SPDX 2.2 and CycloneDX 1.6, so its authors did look across.

## Where the two can already meet

The meeting point is identifiers and fields, not the whole standard. The NIISDRC draft makes the package URL (PURL) a mandatory identifier, and a drafter's blog reports the same for SJ/T 12097. The BSI guideline names PURL as an example of an "other unique identifier", though the Regulation does not mention it. The NIISDRC mandatory fields (author, supplier, name, version, hash, PURL, licence, timestamp, dependencies) overlap with most of those BSI requires.

Two gaps are real. Chinese texts make licence data a required field, while the Regulation's SBOM provisions do not mention licences. And SJ/T 12097 reportedly supports the SM3 hash alongside SHA-256, so an SBOM carrying only SM3 values would not verify in most European tools. Dual hashing would remove that problem. This is our proposal, not something either side has adopted.

## A real difference

The two designs treat who sees an SBOM differently, and that matters to any company selling in both markets. The Regulation keeps the SBOM with the manufacturer. It need not be made public (Recital 77) and goes to a market surveillance authority on a reasoned request (Annex VII). GB/T 47020's project description names regulators among its users and mentions sharing platforms. A state-backed platform, csbom.cn, describes in its own words a "supervision" view in which sector users can look at one enterprise's SBOM management. Whether companies must upload to it, we could not establish.

Fair readings differ. A European firm may fear that a detailed component list is a map of its attack surface. A Chinese regulator may reasonably want to see supply-chain risk across a sector. Either format could also harden into a procurement preference. No Chinese agency signed the 2025 *Shared Vision of SBOM* led by US CISA, and no EU body appears among the drafters of the Chinese texts, so mutual recognition of standards is not on any agenda we found. A shared vocabulary is a smaller and more realistic aim.

## Who benefits from one agreed format

Think of a maintainer of a library used in a router or an industrial controller. Non-monetised open-source software is outside the Regulation (Recital 18), and open-source stewards have no SBOM duty and face no fines (Articles 24 and 64(10)(b)). The duty lands on the manufacturer who integrates the library, who must exercise due diligence on third-party components (Article 13(5)). In practice that manufacturer will ask the maintainer for the list.

If the manufacturer sells in Europe and China, the maintainer may be asked twice, in two shapes. A project that publishes one SBOM in SPDX or CycloneDX, with Chinese-standard fields added as extensions, would answer both requests once. Our note names openEuler and OpenHarmony as examples of projects governed by Chinese foundations whose packages enter European products; the OpenAtom Foundation, which hosts the Chinese SBOM community, is also among the drafters of SJ/T 12097. These are inferences from public records, not a statement of any foundation's plans.

## A first step

The cheapest next step needs no treaty. Standards bodies or foundations such as OpenAtom, the Eclipse Foundation, Linux Foundation Europe and OpenSSF could publish an open crosswalk between GB/T 47020 and SJ/T 12097 on one side and CycloneDX and SPDX on the other, starting with the nine mandatory NIISDRC fields set beside the BSI field list. If the Commission ever uses its Article 13(24) power, it could cite the international SPDX standard (ISO/IEC 5962), and Chinese standards could add a mapping annex to it. That would narrow divergence without asking either side to give up its own field set. We would publish our field table in the open for anyone to correct.

## Declarations

I am the president of Associazione Hermes and contribute to the EU-China Digital Commons Observatory, which compiled the comparative note this article draws on. I receive no payment from any government or company for writing it. AI tools were used for research support and for a first draft; I rewrote the text, checked each fact against the sources named in the note, and am responsible for the result.

## Figure

**File:** `06-sbom-two-rulebooks.svg` (PNG render: `06-sbom-two-rulebooks.png`)

**Alt text:** A horizontal timeline from October 2024 to December 2027. Above the line, five EU dates: the Cyber Resilience Act published on 20 November 2024; standards request M/606 on 3 February 2025; the notified-body chapter applying on 11 June 2026; incident reporting applying on 11 September 2026; the full Act, including the SBOM duty, applying on 11 December 2027. Below the line, five Chinese dates: the NIISDRC community-edition draft on 24 October 2024; GB/T 47020 published on 28 January 2026; SJ/T 12097 published on 11 March 2026; SJ/T 12097 in force on 1 June 2026; GB/T 47020 in force on 1 August 2026. A note states that the Chinese standards are recommended, not mandatory.

**Caption:** EU and Chinese SBOM dates. Source: EU-China Digital Commons Observatory, CRA and SBOM comparison note (27 November 2026), section 5.

## Bio line

Fabio Pietrosanti is president of Associazione Hermes and works with the EU-China Digital Commons Observatory. *(To be confirmed by Fabio.)*

## Fact sheet

| Claim | Value | Source URL | Level | File in repo |
|---|---|---|---|---|
| CRA applies from 11 Dec 2027; Art. 14 from 11 Sep 2026; Chapter IV from 11 Jun 2026 | Art. 71(2). Re-read in archived OJ text | https://eur-lex.europa.eu/eli/reg/2024/2847/oj | A | docs/CRA-SBOM-CN.md (§1.5); sources/archive/r.jina.ai-ef7ef25068.html |
| SBOM definition quoted | Art. 3(39). Re-read in archived OJ text | same | A | docs/CRA-SBOM-CN.md (§1.1) |
| Commission may specify SBOM format by implementing act | Art. 13(24). Re-read in archived OJ text | same | A | docs/CRA-SBOM-CN.md (§1.2) |
| Annex I floor: top-level dependencies; format "commonly used and machine-readable" | Taken from the note; Annex I wording NOT found in the archived copy, which is truncated, and the live EUR-Lex page could not be fetched by me | same | A (per note) | docs/CRA-SBOM-CN.md (§1.1) |
| No Art. 13(24) act as of 11 Dec 2026; guidance C/2026/6013 (17 Nov 2026) has no SBOM terms | Negative result from searches; not exhaustive | n/a | negative result | docs/CRA-SBOM-CN.md (§1.2, update 2026-12-11) |
| Non-monetised FOSS outside scope (Rec. 18); stewards no SBOM duty, no fines (Arts 24, 64(10)(b)); due diligence on components (Art. 13(5)) | From note (steward recital text partly re-read in archive) | OJ text as above | A | docs/CRA-SBOM-CN.md (§1.4) |
| SBOM not public by default (Rec. 77); authority on reasoned request (Annex VII point 8) | From note | OJ text as above | A | docs/CRA-SBOM-CN.md (§1.3) |
| BSI TR-03183-2 v2.1.0: CycloneDX 1.6+ or SPDX 3.0.1+; PURL named as example of "other unique identifier" | From note | https://www.bsi.bund.de | A | docs/CRA-SBOM-CN.md (§1.6, Summary) |
| ENISA survey: 44% CycloneDX, 29% SPDX (of respondents; sample size not given in note); ENISA Advisory calls format fragmentation a significant challenge; SPDX 2.2.1 is ISO/IEC 5962:2021 | ENISA SBOM Adoption State of Play 2026 (Jun 2026); Technical Advisory (22 Oct 2026) | https://www.enisa.europa.eu/sites/default/files/2026-11/ENISA%20Technical%20Advisory%20-%20Software%20Bill%20of%20Materials%20-%20v1.20.pdf | A | docs/CRA-SBOM-CN.md (§1.6, update 2026-12-11) |
| GB/T 47020-2026: recommended; published 28 Jan 2026; in force 1 Aug 2026 | Re-read in catalogue records (NDLS, openstd, std.samr) | https://www.ndls.org.cn/standard/detail/1a3e7088cd89887278835f18cbd94a63 | A-v (catalogue); clause text unread | docs/CRA-SBOM-CN.md (§2.1); sources/archive/www.ndls.org.cn-9544635344.html |
| GB/T 47020 project description names regulators among users and mentions sharing platforms | Project text, not final text | https://std.samr.gov.cn | A | docs/CRA-SBOM-CN.md (§2.1) |
| SJ/T 12097-2026: recommended; published 11 Mar 2026; in force 1 Jun 2026; PURL; SM3 beside SHA-256 | Dates A; content from a drafter's blog (6 Jul 2026) | std.samr.gov.cn record; blog per note | A (dates) / C (content) | docs/CRA-SBOM-CN.md (§2.2) |
| NIISDRC draft: DP-SBOM 1.0 JSON; number blank; mandatory fields (author, supplier, name, version, hash, PURL, licence, timestamp, dependencies); Annex B maps to SPDX 2.2 and CycloneDX 1.6; licence mandatory | CQAE approval draft, read 7 Dec 2026 | uip.cqae.org.cn (per note) | A | docs/CRA-SBOM-CN.md (§2.3, §3) |
| No binding Chinese SBOM rule found | A claimed 2026 CAC/MIIT rule was not found in any official text and is not used | n/a | D (claim dropped) | docs/CRA-SBOM-CN.md (§2.5) |
| csbom.cn describes a "supervision" view for sector users; whether companies must upload is not documented | Self-description, accessed 4 Dec 2026 | https://www.csbom.cn/ | A (self-description) | docs/CRA-SBOM-CN.md (§4, update 2026-12-04) |
| No Chinese agency signed the 2025 Shared Vision of SBOM; no EU body among drafters of Chinese texts | CISA document of 3 Sep 2025 | https://www.cisa.gov (per note) | A | docs/CRA-SBOM-CN.md (§1.7, §6) |
| OpenAtom is among SJ/T 12097 drafters and hosts the SBOM community; openEuler and OpenHarmony governed by Chinese foundations | Drafter list A; "governed by Chinese foundations" is the note's inference | std.samr.gov.cn | A / inference | docs/CRA-SBOM-CN.md (§2.2, §6) |
| Dual hashing (SM3 + SHA-256); crosswalk; citing ISO/IEC 5962 in an Art. 13(24) act | Our proposal | n/a | proposal | docs/CRA-SBOM-CN.md (§6) |

## Pitch e-mail

Not required: LSE EUROPP lists "accepts unsolicited: yes" and takes full submissions. Send the finished text through the submissions page. Draft pitch for the alternative outlet, IPS Journal (which asks for a 150-200-word pitch), is below.

**Draft pitch for IPS Journal (about 175 words)**

Subject: Pitch: Two SBOM rulebooks, one chance to agree on a format

Dear editors,

From 11 December 2027 the EU's Cyber Resilience Act requires manufacturers to hold a software bill of materials, or SBOM, for products sold in the Union. In 2026 China issued two recommended SBOM standards of its own, GB/T 47020 and SJ/T 12097, plus a third draft with a separate JSON format. Neither side has fixed an exchange format. I would like to write 800-1,200 words on why that matters beyond compliance teams.

The argument: the two systems differ on who sees an SBOM, but they can already meet at the level of identifiers and fields, and the people who gain most from one agreed format are open-source maintainers, whom the Regulation exempts yet whom manufacturers will ask for lists. I propose a concrete first step, an open crosswalk between the Chinese fields and CycloneDX and SPDX, built by foundations.

I am president of Associazione Hermes and contribute to the EU-China Digital Commons Observatory, which compiled the comparison; I will declare that and any AI assistance. The piece has not been published elsewhere. I can send the draft within a week.

Fabio Pietrosanti, Associazione Hermes

## Open points for Fabio

1. Declarations: the conflict-of-interest and AI paragraph is a draft. Confirm your exact role at Hermes and the Observatory, confirm that no funder or client could be seen to gain, and state truthfully which AI tools were used and how. EUROPP says AI use must be declared and wholly AI-generated content is refused.
2. Annex I wording (top-level dependencies; "commonly used and machine-readable") comes from the note. The archived OJ text I could open lacks the Annex, and I could not reach EUR-Lex live. Check it on EUR-Lex before sending; if it does not match, drop the sentence.
3. Word count is about 1,104 including headline, standfirst and Declarations (body about 1,030), inside the 800-1,200 range.
4. EUROPP asks for original, unpublished work and for no promotion. The piece links to no product or publication of ours. Keep it that way, and do not add a call to read the note.
5. The SJ/T 12097 statements on PURL and SM3 rest on one drafter's blog (level C); the article says "reportedly" and "a drafter's blog reports". The clause texts of GB/T 47020 and SJ/T 12097 are unread; consider obtaining them through the openstd site before sending.
6. The ENISA percentages are of survey respondents; the sample size is not in the note. Check the ENISA report for it and add it, or drop the figures.
7. Dropped from the draft: the claim, from one industry website, of a 2026 Chinese rule that makes SBOMs mandatory for critical infrastructure procurement (no official text found); the 2022 medical-device guideline; AI-BOM material (outside the argument).
8. Timing: the FprEN 40000-1-3 vote result and any Commission SBOM act could change the picture before publication. Re-check them the week you send.
