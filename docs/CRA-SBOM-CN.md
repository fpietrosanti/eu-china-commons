# SBOM rules compared: the EU Cyber Resilience Act and China's SBOM standards

The EU makes the software bill of materials (SBOM) a legal duty from December 2027; China has published two recommended SBOM standards in 2026 and runs a state-backed SBOM platform. This note compares the Cyber Resilience Act with GB/T 47020-2026, SJ/T 12097-2026 and the NIISDRC group-standard draft (CQAE), clause by clause, and identifies where a common format and mutual recognition are possible.

*EU–China Digital Commons Observatory, ad-hoc comparative note. Research cut-off: 27 November 2026.*
*Evidence labels follow docs/METHODOLOGY.md §4: **A** = primary official text read in the original language; **A-v** = primary text via relay; **B** = reliable secondary; **C** = single secondary or self-reported; **D** = unverified (never stated as fact). Each statement is marked FACT or INFERENCE. Sources are listed in [`data/external/research-2026-11/sbom-sources.tsv`](../data/external/research-2026-11/sbom-sources.tsv) with verbatim quotes checked by script; archived copies are in [`sources/archive/`](../sources/archive/) (method `research-agent`).*

---

## Summary

- FACT (A): The EU requires an SBOM by law. Under Regulation (EU) 2024/2847 (the Cyber Resilience Act, CRA), every manufacturer of a product with digital elements must draw up an SBOM "in a commonly used and machine-readable format covering at the very least the top-level dependencies". The obligation applies from 11 December 2027.
- FACT (A): By November 2026 China has three SBOM texts at three levels. None of them is mandatory:
  - **GB/T 47020-2026** *Cybersecurity technology — Data format of software bill of materials*, a recommended national standard from TC260. It was published on 28 January 2026 and took effect on 1 August 2026.
  - **SJ/T 12097-2026** *Information technology — Software bill of materials data format specification*, a recommended MIIT electronics-industry standard. It was published on 11 March 2026 and took effect on 1 June 2026.
  - A **group-standard approval draft** (报批稿) proposed by NIISDRC and lodged with the China Electronic Quality Management Association (CQAE), 《软件物料清单构成和要求》 (*Composition and Requirements for SBOM*). Its standard number is blank. It defines its own JSON format, "DP-SBOM 1.0".
- FACT (A): The EU texts treat the SBOM as a security artefact. The CRA does not mention licences in its SBOM provisions. The Chinese texts make licence information a required field, so they combine security with open-source licence compliance.
- FACT (A): The CRA SBOM is not public by default. It sits in the technical documentation and goes to a market surveillance authority on a reasoned request. GB/T 47020 instead names suppliers, acquirers and **regulators** as users. Its project text also names SBOM sharing platforms among the intended users of the standard. In parallel, a state-backed "open-source community SBOM platform" project exists. NIISDRC built the 链图 platform with 11 consortium members under it. The link to MIIT comes from the project README (self-description); NIISDRC's own announcements do not mention MIIT.
- INFERENCE: The two systems can interoperate at the level of identifiers and data fields. PURL is required in the NIISDRC draft and reported for SJ/T 12097 (C). On the EU side it is used in practice, for example BSI TR-03183-2 names it as an example of an "other unique identifier", but the CRA does not name it. The NIISDRC draft maps its fields to SPDX 2.2 and CycloneDX 1.6 in an informative annex. However, no Chinese text we read cites ISO/IEC 5962:2021 (SPDX) as a normative reference. The catalogue record of the final GB/T 47020 text (A-v) points the same way: its cited-standards field lists only GB/T 25069-2022. The clause text itself is still unread. China has chosen national formats rather than adopting SPDX or CycloneDX.

---

## 1. The EU side: what the CRA requires

### 1.1 Definition and core obligation

FACT (A): Article 3(39) defines an SBOM as "a formal record containing details and supply chain relationships of components included in the software elements of a product with digital elements".

FACT (A): Annex I, Part II, point (1) requires manufacturers to "identify and document vulnerabilities and components contained in products with digital elements, including by drawing up a software bill of materials in a commonly used and machine-readable format covering at the very least the top-level dependencies of the products".

FACT (A): The SBOM duty sits in Part II of Annex I, "Vulnerability handling requirements". In other words, the CRA treats the SBOM as a tool for vulnerability handling. Recital 77 says an SBOM "helps manufacturers and users to track known newly emerged vulnerabilities and cybersecurity risks".

### 1.2 Format and elements: a power not yet used

FACT (A): Article 13(24) states: "The Commission may, by means of implementing acts taking into account European or international standards and best practices, specify the format and elements of the software bill of materials referred to in Part II, point (1), of Annex I."

FACT (A): As of 27 November 2026, the Commission has adopted no such implementing act:
- The Commission's CRA implementation roadmap lists acts and deliverables up to 11 December 2027. None of them concerns the SBOM.
- The Commission guidance on applying the CRA, C/2026/6013 (OJ C, 17 November 2026), does not contain the terms "SBOM" or "software bill of materials" (full-text search of the OJ text).

FACT (A): The CRA itself names no format. "Commonly used and machine-readable" is the only test.

### 1.3 Who sees the SBOM

- FACT (A): Recital 77 says manufacturers "should not be obliged to make the SBOM public".
- FACT (A): Annex VII point 2(b) makes the SBOM part of the technical documentation. Annex VII point 8 provides that it is supplied "further to a reasoned request from a market surveillance authority provided that it is necessary in order for that authority to be able to check compliance".
- FACT (A): Annex II point 9 covers information for users. If the manufacturer decides to make the SBOM available to the user, it must say where the SBOM can be accessed.
- FACT (A): Article 13(25) lets ADCO, the CRA administrative cooperation group of market surveillance authorities, run a Union-wide dependency assessment, "in particular on components qualifying as free and open-source software". Recital 22 states that "in order to protect the confidentiality of SBOMs", authorities should pass dependency information to ADCO "in an anonymised and aggregated manner".
- FACT (A): Article 13(13) requires manufacturers to keep the technical documentation, and with it the SBOM, "at the disposal of the market surveillance authorities for at least 10 years after the product with digital elements has been placed on the market or for the support period, whichever is longer". (Source: OJ text read through the r.jina.ai relay, archived `sources/archive/r.jina.ai-ef7ef25068.html`.)

### 1.4 Third-party components and open source

- FACT (A): Article 13(5) requires due diligence on third-party components, "including when integrating components of free and open-source software that have not been made available on the market in the course of a commercial activity".
- FACT (A): Article 13(6) covers vulnerabilities found in components. Manufacturers must report them to "the person or entity manufacturing or maintaining the component". Where they have developed a fix, they must share it with that person or entity.
- FACT (A): Recital 18 excludes non-monetised FOSS from the CRA's scope. It says "the provision of products with digital elements qualifying as free and open-source software that are not monetised by their manufacturers should not be considered to be a commercial activity".
- FACT (A): Article 24 sets a lighter regime for "open-source software stewards" (defined in Art. 3(14)). Stewards must keep a documented cybersecurity policy, cooperate with market surveillance authorities, and meet Article 14 reporting obligations to the extent that they are involved in development. Article 24 does not contain an SBOM obligation. Article 64(10)(b) exempts stewards from administrative fines.

### 1.5 Enforcement and timeline

- FACT (A): Article 64(2) sets fines for breaching Annex I or Articles 13 and 14 of up to EUR 15 000 000 or 2.5 % of worldwide annual turnover, whichever is higher.
- FACT (A): Article 71(2) sets the dates. The CRA applies from 11 December 2027. Article 14 reporting applies from 11 September 2026. Chapter IV (notification of conformity assessment bodies) applies from 11 June 2026.
- FACT (A): Article 14 requires an early warning within 24 hours of becoming aware of an actively exploited vulnerability. A vulnerability notification must follow within 72 hours. Both go to the CSIRT designated as coordinator and to ENISA, via the single reporting platform.

### 1.6 Standardisation (M/606) and technical guidance

- FACT (A): The Commission's standardisation request is Implementing Decision C(2025)618 of 3 February 2025 (M/606). It was amended by C(2026)7861 of 10 November 2026. The amended Annex I sets 30 November 2026 as the deadline for item 15, "European standard(s) on vulnerability handling for products with digital elements".
- FACT (B): FprEN 40000-1-3 *Vulnerability Handling* is drafted in CEN/CLC/JTC 13/WG 9. Its abstract repeats the Annex I wording on SBOMs and top-level dependencies. The iTeh catalogue, which mirrors CEN data, lists stage 50.20 (formal vote) from 19 November 2026 and a projected publication date of 10 February 2027.
- FACT (C): A vendor page quoting CEN project records ([cvdportal.com](https://cvdportal.com/standards/en-40000), read 7 December 2026, archived `sources/archive/cvdportal.com-db34cef346.html`) gives the same stage: "Final draft, under approval, Formal Vote opens 19 Nov 2026". It adds that CEN expects an Official Journal citation for EN 40000-1-3 and none for EN 40000-1-1 and -2.
- FACT (A): On 19 November 2026 CEN-CENELEC announced the publication of EN 40000-1-1 (vocabulary) and EN 40000-1-2 (principles, product risk management and lifecycle activities). They are the first European standards under M/606. The note says that standards on vulnerability handling are still being developed. It does not claim OJ citation or a presumption of conformity. EN 40000-1-3, the vulnerability-handling part (see above), is still in formal vote. Source: [cencenelec.eu](https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-40000-1-1-and-en-40000-1-2/)
- FACT (C): The same vendor page, quoting CEN project records, gives 18 November 2026 as the publication date of EN 40000-1-1 and EN 40000-1-2. The CEN-CENELEC news item gives no date. The chapter's "announced on 19 November" stands; the 18 November date is single-source.
- FACT (B): No CRA harmonised standard has yet been cited in the Official Journal. Without OJ citation there is no presumption of conformity. This rests on secondary trackers; we did not check the OJ directly.
- FACT (A): Germany's BSI TR-03183-2 v2.1.0 (20 August 2025) goes beyond the CRA minimum:
  - It requires JSON or XML in "CycloneDX, version 1.6 or higher" or "SPDX, version 3.0.1 or higher".
  - It requires "recursive dependency resolution" down to the first component outside the scope of delivery.
  - It makes "distribution licences" a required component field.
  - It states that "an SBOM MUST NOT contain vulnerability information".
- FACT (A): ENISA published the *SBOM Adoption State of Play 2026* (June 2026) and a *Technical Advisory for Software Bill of Materials* (October 2026). In the survey, 44 % of respondents used CycloneDX and 29 % used SPDX. The Advisory notes that SPDX 2.2.1 is ISO/IEC 5962:2021 and that CycloneDX is ECMA-424.

### 1.7 International soft law: who signed

- FACT (A): *A Shared Vision of SBOM for Cybersecurity* was published on 3 September 2025, authored by CISA with NSA and other partners.
  - Agencies from **seven EU Member States** are listed: Czechia (NÚKIB), France (ANSSI), Germany (BSI), Italy (ACN), the Netherlands (NCSC-NL), Poland (NASK) and Slovakia (NBÚ).
  - The other partners are from Australia, Canada, India, Japan (METI, NCO), New Zealand, Singapore and South Korea (NIS/NCSC, KISA).
  - No Chinese agency and no EU body is a signatory. A footnote records that the Commission's DG CONNECT "contributed to the drafting" and that the document "does not bind the European Commission".
- FACT (A): The *2026 Minimum Elements for a Software Bill of Materials* (29 July 2026) has a similar co-author list (CISA, NSA, FBI and others). It contains no Chinese agency, and the same DG CONNECT footnote appears.
  - It sets a deeper expectation than the CRA: "An SBOM should include information for all components ... including transitive dependencies. There is no minimum depth."
  - It reports that the G7 partners and the EU released *Software Bill of Materials for AI – Minimum Elements* in May 2026.
- FACT (A): CISA announced the G7 *Software Bill of Materials for AI – Minimum Elements* on 12 May 2026, with Germany, Canada, France, Italy, Japan, the UK and the EU. No Chinese agency is a partner. Source: [content.govdelivery.com](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/416bd74)
- FACT (A, primary text read 7 December 2026): The document is jointly published by BSI, ACN, ANSSI, CSE, CISA, NCSC-UK and Japan's NCO, "in collaboration with the EU Commission". Source: [acn.gov.it](https://www.acn.gov.it/portale/documents/d/guest/g7-sbom-for-ai-miminum-elements_12-may-2026) (archived `sources/archive/www.acn.gov.it-d1e16ac457.pdf`). BSI's press release of 12 May 2026 is archived as `sources/archive/www.bsi.bund.de-a52567734b.html`. Earlier this note used an Italian relay copy (dirittobancario.it, A-v).
  - It builds on the G7 Cybersecurity Working Group's shared vision of SBOM for AI of June 2025.
  - Its elements "are not mandatory; do not create requirements, standards, or legislation" and come "in addition to the general SBOM minimum elements".
  - It groups the elements in seven clusters: Metadata, System Level Properties, Models, Datasets Properties, Infrastructure, Security Properties and Key Performance Indicators (KPIs).
  - The Models cluster includes model hash value, model hash algorithm and model licence.

---

## 2. The Chinese side: standards, platforms and rules

### 2.1 National standard GB/T 47020-2026 (TC260)

- FACT (A): GB/T 47020-2026 is titled 网络安全技术 软件物料清单数据格式 / *Cybersecurity technology — Data format of software bill of materials*.
  - It is a **recommended** (推荐性) national standard under TC260.
  - Its plan number was 20243686-T-469, issued on 31 December 2024.
  - It was published on 28 January 2026 and took effect on 1 August 2026.
  - The 37 drafting units include the Ministry of Water Resources Information Centre, CAS IIE, CAICT, CESI, CNCERT, Huawei, Alibaba Cloud, Ant Group, JD, ZTE, Kylin Software, Qi An Xin and Changan Automobile.
- FACT (A): The project description on std.samr.gov.cn reflects the project stage, not the final text. It lists these data blocks: software, inventory, component, file, code snippet, dependency, service, interface, **patch**, development-environment and runtime-environment information. It states that the standard "适用于指导软件供应链供方、需方和监管方之间进行软件组件信息的生成、共享和使用，软件物料清单共享平台的建设和运营可参考使用". In English: it guides generation, sharing and use between supply-chain suppliers, acquirers **and regulators**, and SBOM sharing platforms may use it as a reference.
- FACT (A-v): TC260 consulted on the draft from 16 May to 15 July 2024. The TC260 notice is relayed by secrss.com. The original attachment links on tc260.org.cn are no longer live.
- FACT (A-v, catalogue record of the final standard, National Digital Standards Library, read 7 December 2026): Source: [ndls.org.cn](https://www.ndls.org.cn/standard/detail/1a3e7088cd89887278835f18cbd94a63) (archived `sources/archive/www.ndls.org.cn-9544635344.html`).
  - The cited-standards field (`a502list`) lists only GB/T 25069-2022. So no ISO/IEC 5962 is cited as a normative reference. The clause text itself is still unread.
  - It gives the issuing committee as 全国网络安全标准化技术委员会 (TC260), 37 drafting units, publication on 28 January 2026 and effect on 1 August 2026.
  - The openstd record (archived `sources/archive/openstd.samr.gov.cn-a903bb6187.html`) agrees on the dates; it has no cited-standards field.
- FACT (C, reseller's machine-translated preview of the final text, ChineseStandard.net only): Source: [chinesestandard.net](https://www.chinesestandard.net/PDF/English.amp.aspx/GBT47020-2026)
  - The only normative reference is GB/T 25069-2022 (information security terminology). This agrees with the catalogue field above.
  - The SBOM definition is taken from GB/T 43698-2024, clause 3.8, "with modifications". It covers basic software information, composition, external dependencies, security information and signature information.
  - "Required Elements and Fields" sit in Annex A, which is **informative**.
- Not verified: We could not read the official clause text, because the openstd preview was not accessible. We still do not know whether GB/T 47020 maps to SPDX or CycloneDX or sets a required dependency depth. The openstd full text would upgrade the points above to A.

### 2.2 Industry standard SJ/T 12097-2026 (MIIT, TC28)

- FACT (A): SJ/T 12097-2026 is titled 信息技术 软件物料清单数据格式规范 / *IT — SBOM data format specification*.
  - It is a recommended electronics-industry (SJ) standard under MIIT.
  - It was published on 11 March 2026 and took effect on 1 June 2026, with filing no. 107733-2026 (filing announcement 2026 No. 8).
- FACT (A): The project number is 2024-1400T-SJ, in MIIT's *2024 fifth batch of industry-standard projects* (dated November 2024). The technical committee is TC28, the National IT Standardisation TC.
  - The lead drafter is CESI. NIISDRC is second. Other drafters include Peking University, the **OpenAtom Open Source Foundation**, Ant, Baidu, Inspur, Alibaba Cloud, Huawei Cloud, ZTE, CSTC, ISCAS and the OpenSDV automotive open-source alliance.
  - *Correction to our lead:* December 2024 was when the **project** was approved, not when the standard was approved.
- FACT (C, drafter's corporate blog, 中电金信, 6 July 2026): the blog describes the content:
  - The standard requires JSON, XML or YAML in UTF-8.
  - It sets requirements at two tiers: modules graded 应/宜/可 (shall/should/may) and fields graded mandatory or optional.
  - It uses **PURL** as the component identifier.
  - Hash fields support **SM3** alongside SHA-256.
  - It adds "AI Function" and "AI Generated Snippet" fields.
  - The blog presents the standard as an alternative to SPDX/CycloneDX "符合我国产业发展实际与法律法规要求".
  - It reports two companion industry-standard projects nearing approval: 2025-1697T-SJ (implementation guide) and 2025-1696T-SJ (tool capability requirements).
- FACT (A): The same MIIT 2024 plan also contains 2024-1395T-SJ 工业软件 部件和物料清单 (industrial software, components and BOM).
  - FACT (A-v, MIIT annex list relayed by csres.com): MIIT announcement 2026 No. 18 (15 July 2026) lists SJ/T 12258-2026 工业软件 零部件和物料清单数据模型及接口定义要求, in force from 1 August 2026. Source: [wap.csres.com](http://wap.csres.com/notice/64460.html)
  - INFERENCE: SJ/T 12258-2026 is probably the outcome of 2024-1395T-SJ, but the titles differ slightly. Not verified.

### 2.3 NIISDRC: SBOM Standards Community, "SBOM Chain Initiative", national platform project

- FACT (A): On 24 October 2024, NIISDRC (国家工业信息安全发展研究中心) released 《软件物料清单构成和要求》 as an "SBOM 标准社区版", a community edition. The exact title uses 和, not 及.
  - NIISDRC says that in September 2024 it built the "SBOM标准社区" (SBOM Standards Community) with **39** research institutes and companies, including Huawei and ISCAS.
  - It also launched the "SBOM筑链计划" (SBOM Chain Initiative).
  - Both are based on the national special project "开源社区软件物料清单（SBOM）平台" (open-source community SBOM platform).
- FACT (A): The community site sbom.openatom.tech is operated under the OpenAtom Foundation. It says the community relies on the MIIT special project of that name.
  - The project repository's README says the MIIT "high-quality special project" was assigned in **2023** to NIISDRC and eleven partners, including CESI, Huawei, Nanjing University, Peking University, China Construction Bank and China Mobile IT.
- FACT (A): The repository is atomgit.com/sbomopensource/SBOMFormatAndRequirements, last commit 23 April 2025. Its Word file labelled 发布版 has a **group-standard cover**: "团体标准 CQAE*****—2024", "中国电子质量管理协会 发布" (China Electronic Quality Management Association; English name not verified), "（送审稿）".
  - The standard number is left blank.
  - We found no published T/CQAE number. We could not search ttbz.org.cn, because it is behind a CAPTCHA and we did not try to pass it.
  - Whether the text was adopted and published as a T/CQAE standard is therefore **not verified**.
- FACT (A, read 7 December 2026): A later text from uip.cqae.org.cn, 39 pages, is a 2025 approval draft (archived `sources/archive/uip.cqae.org.cn-3a46eb4d52.pdf`).
  - Cover: "团体标准 CQAE*****—2025", 《软件物料清单构成和要求》, "（报批稿）", "中国电子质量管理协会 发布", dates "202X-XX-XX". The number is still blank.
  - Foreword: "本文件由国家工业信息安全发展研究中心提出。本文件由中国电子质量管理协会归口。" (proposed by NIISDRC; under the care of CQAE).
  - The only normative reference is GB/T 7408.1-2023. Item 6.4 gives the example `"bomFormat": "DP-SBOM-1.0"`. Annex A (规范性) is the DP-SBOM format. Annex B (资料性) compares "DP-SBOM 1.0" with "SPDX 2.2和CycloneDX 1.6". The licence is item 7.7 of the basic fields.
  - So "DP-SBOM 1.0" and the SPDX 2.2 / CycloneDX 1.6 comparison are A. The status is: a CQAE group-standard approval draft proposed by NIISDRC. We did not diff it against the 2024 repository text; the points above agree with the field list below, which comes from the repository.
- FACT (A): The content of the NIISDRC text, as published in the repository:
  - "SBOM的所有数据应基于JSON格式构建" (all SBOM data shall be JSON).
  - It defines its own format identifier, "DP-SBOM-1.0".
  - Mandatory component fields: author, supplier, name, version, **hash**, **PURL** identifier, **licence**, timestamp and dependencies.
  - Optional fields include vulnerability records, patches, security configuration advice, security test results, copyright and file/snippet data.
  - Tool depth has four levels: basic, medium (direct and indirect dependencies), detailed and dynamic.
  - For foundational software (OS, databases, middleware), the SBOM shall "at least list all **directly dependent** components".
  - Delivery shall be encrypted and access-controlled. Documents shall be digitally signed.
  - Tools shall "兼容主流的SBOM格式，如SPDX、CycloneDX". Informative Annex B compares DP-SBOM with SPDX 2.2 and CycloneDX 1.6 field by field.
  - The only normative reference is GB/T 7408.1-2023 (date/time format). **ISO/IEC 5962 is not cited.**
- FACT (A): On 24 July 2025 NIISDRC launched the "链图·软件物料清单管理服务平台" (Lianjian/链图 SBOM management service platform) at the 2025 OpenAtom open-source ecosystem conference. NIISDRC's own release (CICS-CERT, 25 July 2025) says the centre "依托“开源社区软件物料清单（SBOM）平台”高质量专项，牵头11家联合体成员单位建设" the platform. Source: [cics-cert.org.cn](https://www.cics-cert.org.cn/web_root/webpage/articlecontent_102004_1948564423723454466.html) (archived `sources/archive/www.cics-cert.org.cn-b5f306a129.html`).
  - Neither this release nor the 24 October 2024 release (`www.cics-cert.org.cn-81290211f5.agent.html`) contains 工信部 or 工业和信息化部. The MIIT link rests on the project README and the community site above (self-description).
  - FACT (A, self-description by a participating CAS institute): the platform claims compatibility with BOM-SW, SPDX, CycloneDX and SWID. Source: [njis.ac.cn](http://www.njis.ac.cn/kyjz/show/287.html)
- FACT (A, self-description): The platform runs at csbom.cn (accessed 4 December 2026). Source: [csbom.cn](https://www.csbom.cn/)
  - It calls itself a "国家级软件物料清单（SBOM）管理服务平台" (national-level SBOM management service platform).
  - It converts between SPDX, CycloneDX, SWID and "自研的SBOM标准（BOM-SW）", its self-developed SBOM format.
  - It offers SBOM conformity assessment.
  - It describes a "安全监管场景" (security supervision scenario): sector users such as finance can view a sector's SBOM management and "选择某个企业查看单一企业的管理情况，便于落实行业监管要求" (select one enterprise to view its management, to implement sector regulatory requirements).
  - Usage counters on the page load dynamically, so we could not verify usage numbers.
- FACT (A): The community site also hosts "spdx-CN", described as a Chinese translation of SPDX 3.0.1 by the 源译识 translation project together with the **openEuler** project.

### 2.4 Related standards (context)

- FACT (A): **GB/T 43848-2024** 网络安全技术 软件产品开源代码安全评价方法 is a recommended TC260 standard, published 25 April 2024 and in force from 1 November 2024. The KAIYUANSHE lead attributes it to CAICT; the drafting units were not retrieved (samr rate-limited).
- FACT (A): **GB/T 44272-2024** 信息技术 开源 开源许可证框架 is a recommended TC28 standard, published 23 August 2024 and in force from 1 March 2025. Its drafters are led by Peking University, followed by CESI, ISCAS and the OpenAtom Foundation. The lead's "CESI" attribution is therefore partial.
- FACT (A): **GB/T 43698-2024** 网络安全技术 软件供应链安全要求 is a recommended TC260 standard, published 25 April 2024 and in force from 1 November 2024. We did not read the text itself.
  - FACT (C): GB/T 47020 takes its SBOM definition from GB/T 43698-2024, clause 3.8 (see §2.1).
  - FACT (A): CNITSEC (China Information Technology Security Evaluation Center), which led the drafting of GB/T 43698-2024, runs a graded software-supply-chain evaluation based on it. Its white paper (v1.0, April 2025; file posted January 2026) says that under GB/T 43698-2024 the "软件供应链安全图谱" (software supply chain security graph) has three levels: basic (6 elements, no component list), general (21 elements, including direct component references, licences, vulnerabilities and patches) and enhanced (25 elements, adding indirect references). Source: [itsec.gov.cn](https://www.itsec.gov.cn/fwzz/fsqsxz/202601/P020260128373587735682.pdf)
  - INFERENCE: China therefore has a graded depth model. Its general level resembles the CRA "top-level dependencies" floor, and its enhanced level resembles the BSI/CISA expectation of transitive dependencies.
- FACT (A): **GB 45438-2025** is **not** an SBOM standard. It is the **mandatory** national standard 网络安全技术 人工智能生成合成内容标识方法 (labelling of AI-generated synthetic content), under the CAC and executed by TC260. It was published 28 February 2025 and took effect on 1 September 2025.
- FACT (A): std.samr.gov.cn lists as "related standards" YD/T 7154—2026 交换机和路由器软件物料信息描述要求 (software-material description for switches and routers, telecom industry) and two guidance-document plans: 20263049-Z-469 人工智能物料清单数据格式规范 (AI BOM data format) and 20263051-Z-469 人工智能物料清单实施指南 (AI BOM implementation guide). We did not check their content.
  - FACT (A-v, MIIT annex list relayed by csres.com; the MIIT annex is a scanned PDF): MIIT approved YD/T 7154-2026 in announcement 2026 No. 18 (dated 15 July 2026). It took effect on 1 November 2026. Source: [wap.csres.com](http://wap.csres.com/notice/64460.html)
- FACT (C): T/CCSA 569-2024 软件物料清单总体能力要求 is a CCSA group standard on overall SBOM capability. It was reported published on 12 November 2024 and in force from 1 January 2025, according to a standards-download forum only.
- FACT (C): DSDX (Digital Supply-chain Data Exchange) is described as a "China's first" SBOM format. It was led by the OpenSCA community in August 2023, according to a single blog post.

### 2.5 Binding rules: vulnerabilities, not SBOMs

- FACT (A): The 《网络产品安全漏洞管理规定》 (MIIT, CAC and MPS, 工信部联网安〔2021〕66号, in force from 1 September 2021) binds network-product providers. Article 7 requires them to:
  - "立即通知" (immediately notify) upstream component providers of vulnerabilities in their components;
  - report the vulnerability to the MIIT cyber-threat and vulnerability information sharing platform "在2日内" (within 2 days).
- FACT (A): Article 9(7) forbids providing undisclosed vulnerability information "向网络产品提供者之外的境外组织或者个人" (to overseas organisations or individuals other than the product provider).
- Not found (D): We found no MIIT or CAC regulation that makes an SBOM mandatory. One industry website claims that a 2026 CAC/MIIT 《关键信息基础设施软件供应链安全管理实施细则》 requires SBOMs for critical-information-infrastructure procurement. We found no official text, so the claim is **not** stated as fact here.

---

## 3. Comparison table

| Dimension | EU – CRA (Reg. 2024/2847) | China – GB/T 47020-2026 / SJ/T 12097-2026 / NIISDRC draft |
|---|---|---|
| **Legal nature** | Binding regulation, directly applicable (Art. 71) — A | Recommended national (GB/T) and industry (SJ/T) standards; NIISDRC text is a CQAE group-standard approval draft (报批稿, number blank) — A. No binding SBOM rule found — D for claimed 2026 CII rule |
| **Scope** | All "products with digital elements" placed on the EU market; non-monetised FOSS out of scope (Rec. 18) — A | Software supply chain generally (suppliers, acquirers, regulators) — A (GB/T project text); software life-cycle incl. procurement and O&M — A (NIISDRC) |
| **Required depth** | "At the very least the top-level dependencies" (Annex I II(1)) — A | GB/T 47020: not verified. GB/T 43698 graph (CNITSEC): basic level no component list, general level direct references, enhanced level indirect references — A. NIISDRC: foundational software at least all direct dependencies; four tool depth levels — A. SJ/T 12097: not verified |
| **Format** | Any "commonly used and machine-readable" format; Commission may specify (Art. 13(24)), not done — A. In practice CycloneDX/SPDX (BSI TR: CDX ≥1.6, SPDX ≥3.0.1) — A | National formats. NIISDRC: JSON-only "DP-SBOM 1.0" — A. SJ/T 12097: JSON/XML/YAML — C. GB/T 47020: own data model — A (project text) |
| **Reference to ISO/IEC 5962 (SPDX)** | Not in the Regulation; cited by ENISA advisory and CISA Min. Elements — A | Not cited in NIISDRC normative references — A; not cited in GB/T 47020 normative references (only GB/T 25069-2022) — A-v (catalogue field; clause text unread); SJ/T 12097: not verified |
| **Mapping to SPDX/CycloneDX** | n/a (these are the de facto formats) | NIISDRC Annex B: field comparison with SPDX 2.2 / CycloneDX 1.6 — A. SJ/T uses PURL for "interoperability with global ecosystems" — C |
| **Core data fields** | Not specified in law; BSI: creator, timestamp, component creator, name, version, filename, dependencies, distribution licences, hash — A | NIISDRC mandatory: author, supplier, name, version, hash, PURL, licence, timestamp, dependencies — A. SJ/T adds SM3 hashes and AI-generated-code fields — C. GB/T adds patch, dev/runtime environment, service, interface blocks — A (project text) |
| **Licence compliance** | Not part of CRA SBOM wording — A (absence) | Licence is a mandatory field (NIISDRC); SBOM framed for "安全与合规" — A |
| **Vulnerability data in SBOM** | CRA silent; BSI forbids vulnerability info inside SBOM — A | NIISDRC includes vulnerability, patch, security-test fields (optional) — A; GB/T includes patch information — A |
| **Who sees the SBOM** | Not public by default (Rec. 77); MSA on reasoned request (Annex VII(8)); optional to users (Annex II(9)); ADCO gets anonymised aggregates (Rec. 22) — A | Supplier → acquirer, and regulator ("监管方"); SBOM sharing platforms named among intended users — A (GB/T project text); encrypted delivery, access control, signatures — A (NIISDRC) |
| **Open-source carve-out** | Non-commercial FOSS excluded; stewards light regime, no fines (Arts 24, 64(10)(b)) — A | None found; standards address OSS risk directly (GB/T 43848 OSS code security evaluation) — A |
| **Vulnerability reporting link** | Art. 14: 24 h early warning / 72 h notification to CSIRT + ENISA (from 11 Sep 2026); Art. 13(6) report to component maintainer — A | 2021 Rules: report to MIIT platform within 2 days; notify upstream immediately; no disclosure of unpublished vulns abroad — A |
| **Enforcement** | Fines up to €15 m / 2.5 % turnover; market surveillance; CE marking — A | No sanctions attached to the standards (voluntary) — A; uptake via procurement/certification — INFERENCE |
| **State platform** | No EU SBOM repository; ADCO dependency assessment only — A | MIIT special project "开源社区软件物料清单（SBOM）平台" (since 2023), NIISDRC-led SBOM Standards Community (39 members, Sep 2024) — A. 链图 platform (csbom.cn) launched 24 Jul 2025 — A (NIISDRC release); sector-supervision view of single enterprises — A (self-description) |
| **Standard-setting actors** | CEN/CENELEC/ETSI (M/606), ENISA, national agencies (BSI) — A | TC260 (CAC-linked), TC28/CESI (MIIT), NIISDRC and CQAE (group standard), OpenAtom Foundation, large vendors (Huawei, Alibaba, Ant, ZTE) — A |

---

## 4. Analysis

**Legal nature.** FACT (A): The CRA SBOM duty is binding law, with fines and market withdrawal behind it. FACT (A): All three Chinese texts are voluntary on their face. INFERENCE: In China, recommended standards often take effect through government procurement, sector regulators (finance, energy, water: note the many water-sector and grid drafting units of GB/T 47020) and certification schemes. Their real reach therefore depends on rules that we could not find.

**Depth and content.** FACT (A): The CRA sets a low floor: top-level dependencies only. BSI and the 2026 CISA Minimum Elements both expect full recursive or transitive coverage. INFERENCE: The NIISDRC draft sits between the two, requiring direct dependencies for foundational software. The Chinese texts are broader in **content**: licences, copyright, patches, vulnerability records, development and runtime environment, and AI-generated code. The EU texts concentrate on **identification** and keep vulnerability data separate (BSI).

**Security plus licence compliance.** FACT (A): The Chinese SBOM texts treat licence data as mandatory and present the SBOM as a tool for both security and compliance. FACT (A): The CRA SBOM is a vulnerability-handling instrument. INFERENCE: For licence compliance, a Chinese-format SBOM carries more than the CRA requires. A CRA-minimum SBOM would not satisfy the Chinese mandatory field list.

**Who sees the data.** FACT (A): The EU chose confidentiality. The SBOM goes to authorities only on a reasoned request, and Union-level dependency analysis uses anonymised aggregates. FACT (A): GB/T 47020's project description names regulators as SBOM users and refers to sharing platforms. The NIISDRC community rests on a state "SBOM platform" project. FACT (A, self-description): The state platform csbom.cn exists and advertises a supervision view in which sector users can look at a single enterprise's SBOM management. INFERENCE: The Chinese design points towards central collection, or at least central tooling, of component data. Central tooling with a supervision function is now a documented design feature. Whether companies must upload SBOMs to it is not documented. The EU design keeps SBOMs with the manufacturer.

**National formats.** FACT (A): DP-SBOM is a new JSON schema. FACT (C): SJ/T 12097 is presented as a domestic alternative to SPDX/CycloneDX, with SM3 hashes. INFERENCE: China is building a parallel format family that can be translated into SPDX/CycloneDX, rather than adopting the ISO standard (ISO/IEC 5962). China has nonetheless joined some SPDX activity, for example the SPDX 3.0.1 Chinese translation with openEuler.

---

## 5. Timeline

| Date | Event | Level |
|---|---|---|
| 13 Jul 2021 / 1 Sep 2021 | MIIT/CAC/MPS Network Product Security Vulnerability Management Rules issued / in force (2-day reporting) | A |
| 2023 | MIIT special project "开源社区软件物料清单（SBOM）平台" assigned to NIISDRC and 11 partners (self-reported in README) | A (self-description) |
| Aug 2023 | DSDX format released by OpenSCA community | C |
| 25 Apr 2024 | GB/T 43698-2024 (software supply chain security) and GB/T 43848-2024 (OSS code security evaluation) published | A |
| 16 May–15 Jul 2024 | TC260 consultation on draft SBOM data-format national standard | A-v |
| 23 Aug 2024 | GB/T 44272-2024 Open source licence framework published | A |
| Sep 2024 | NIISDRC SBOM Standards Community (39 institutions) and "SBOM Chain Initiative" | A |
| 24 Oct 2024 | NIISDRC releases 《软件物料清单构成和要求》 community edition | A |
| 23 Oct / 20 Nov 2024 | CRA signed / published in OJ (L 2024/2847) | A |
| Nov 2024 (published Dec 2024) | MIIT 2024 batch-5 plan includes 2024-1400T-SJ SBOM data format | A |
| 12 Nov 2024 | T/CCSA 569-2024 reportedly published | C |
| 31 Dec 2024 | National standard plan 20243686-T-469 issued | A |
| 3 Feb 2025 | M/606 standardisation request C(2025)618 | A |
| 24 Jul 2025 | NIISDRC launches the 链图 SBOM management service platform (csbom.cn) | A (NIISDRC release) |
| 23 Apr 2025 | Last commit in NIISDRC standard repository (draft with CQAE group-standard cover) | A |
| 20 Aug 2025 | BSI TR-03183-2 v2.1.0 | A |
| 3 Sep 2025 | *Shared Vision of SBOM* (CISA + partners; 7 EU Member State agencies; no China) | A |
| 28 Jan 2026 | GB/T 47020-2026 published | A |
| 11 Mar 2026 | SJ/T 12097-2026 published | A |
| 12 May 2026 | G7 + EU *SBOM for AI – Minimum Elements* published (CISA release) | A |
| 1 Jun 2026 | SJ/T 12097-2026 in force | A |
| Jun 2026 | ENISA *SBOM Adoption State of Play 2026* | A |
| 11 Jun 2026 | CRA Chapter IV (notified bodies) applies | A |
| 29 Jul 2026 | CISA-led *2026 Minimum Elements for SBOM* | A |
| 15 Jul 2026 | MIIT announcement 2026 No. 18 approves YD/T 7154-2026 (in force 1 Nov 2026) and SJ/T 12258-2026 (in force 1 Aug 2026) | A-v |
| 1 Aug 2026 | GB/T 47020-2026 in force | A |
| 11 Sep 2026 | CRA Art. 14 reporting obligations apply | A |
| Oct 2026 | ENISA *Technical Advisory for SBOM* | A |
| 10 Nov 2026 | M/606 amended (C(2026)7861); vulnerability-handling standard deadline 30 Nov 2026 | A |
| 17 Nov 2026 | Commission CRA guidance C/2026/6013 (no SBOM content) | A |
| 19 Nov 2026 | CEN-CENELEC announce publication of EN 40000-1-1 and EN 40000-1-2 (first M/606 standards; not cited in OJ). A vendor page quoting CEN records gives 18 Nov as the publication date | A (announcement); C (18 Nov) |
| 19 Nov 2026 | FprEN 40000-1-3 (vulnerability handling) formal vote starts (also C: CEN records via vendor page); projected publication 10 Feb 2027 | B |
| 11 Dec 2027 | CRA fully applicable, including the SBOM obligation | A |

---

## 6. What this means for EU–China cooperation

**Chinese manufacturers selling in the EU.** FACT (A): From 11 December 2027, any manufacturer placing a product with digital elements on the EU market, Chinese ones included, must hold a CRA-compliant SBOM. FACT (A): The CRA accepts any "commonly used" machine-readable format. INFERENCE:
- A DP-SBOM or SJ/T 12097 document is unlikely to count as "commonly used" in the EU market. Chinese vendors will in practice need to emit CycloneDX or SPDX as well, or a lossless conversion.
- PURL identifiers and hashes, which the NIISDRC text requires (SJ/T 12097 uses PURL, C), make such conversion feasible.
- SM3-only hashes would not be readable by most EU tooling. Dual hashing (SM3 + SHA-256) avoids the problem.

**A common reference: ISO/IEC 5962.** FACT (A): SPDX 2.2.1 is an international standard (ISO/IEC 5962:2021), and China is an ISO member. INFERENCE: Two practical steps follow:
- Both sides could cite ISO/IEC 5962 (and its SPDX 3 revision) as the exchange format.
- The Commission could reference it in any Art. 13(24) implementing act, while Chinese standards could add a normative annex mapping to it.

This would reduce divergence without either side giving up its own field set. The existing Chinese SPDX 3.0.1 translation, involving openEuler, is a starting point.

**Joint SBOMs for shared open-source projects.**
- FACT (A): Non-monetised FOSS is outside the CRA. Stewards have no SBOM obligation and no fines.
- INFERENCE: Projects such as openEuler and OpenHarmony are governed by Chinese foundations, with OpenAtom hosting the SBOM community itself. When their packages enter EU products, the **integrating manufacturer** must cover them in its SBOM and exercise due diligence (Art. 13(5)).
- INFERENCE: Upstream projects that publish SBOMs in SPDX/CycloneDX, with Chinese-standard fields as extensions, would lower compliance costs for EU integrators. This is a low-politics area for cooperation between foundations (OpenAtom, Eclipse, Linux Foundation Europe, OpenSSF).

**Vulnerability handling.** FACT (A): Both systems require upstream notification: CRA Art. 13(6) and China's 2021 Rules Art. 7(1). Both have short reporting clocks to authorities: 24 h/72 h in the EU, 2 days in China. INFERENCE: A Chinese manufacturer with an actively exploited vulnerability in a product sold in both markets faces two parallel state notifications. China's rule against giving undisclosed vulnerability details to overseas organisations (Art. 9(7)) applies to finders and collectors, not to the product provider. How it affects CRA reporting by Chinese manufacturers or their EU subsidiaries is an open legal question.

**Mutual recognition.** INFERENCE: Mutual recognition of SBOM *standards* is not on the agenda:
- The EU has not yet fixed its own format.
- China has three overlapping texts.
- Neither side took part in the other's soft-law processes: no Chinese agency signed the 2025 *Shared Vision* or the 2026 *Minimum Elements*, and no EU body appears among the drafters of the Chinese texts.

A realistic first step is a technical crosswalk (GB/T 47020 / SJ/T 12097 ↔ CycloneDX / SPDX), produced by standards bodies or open-source foundations.

**AI-BOM.** FACT (A): China has registered two AI-BOM guidance documents (20263049-Z-469, 20263051-Z-469), still being drafted. The G7 *SBOM for AI – Minimum Elements* (May 2026, A) is non-mandatory and organised in seven clusters. INFERENCE: A crosswalk of the Chinese AI-BOM drafts to the G7 clusters would be a possible low-politics cooperation item, since neither text is binding.

## 7. Risks

- **State access to component data.** INFERENCE, based on A facts: The Chinese texts name regulators as SBOM users and are tied to a state SBOM platform project. An EU manufacturer selling in China might be asked to supply detailed SBOMs (including licences, patches and environment) to platforms that state bodies can access. That data maps the manufacturer's attack surface. FACT (A, self-description): the state platform csbom.cn already advertises a sector-supervision view of single enterprises' SBOM management. The CRA chose the opposite design: no publication and anonymised aggregation.
- **Divergence and double compliance.** INFERENCE: China now has two data-format standards that were developed in parallel: GB/T 47020 (TC260) and SJ/T 12097 (TC28/MIIT). There is also a group-standard draft with a third schema. A company may have to produce several formats for one product. The EU risks a similar split if national guidelines (BSI TR-03183-2) diverge from a future implementing act.
- **Cryptographic divergence.** FACT (C): SJ/T 12097 supports SM3. INFERENCE: SM3-only SBOM integrity data would break verification in EU tooling.
- **Format nationalism.** INFERENCE: Presenting national formats as answers to "国情" (national conditions) and "自主可控" (self-reliance and control) suggests the formats may become a tool of procurement preference rather than an interoperability layer.
- **Evidence gap.** FACT: We could not read the final texts of GB/T 47020 or SJ/T 12097. The comparison of Chinese fields therefore rests partly on project descriptions (A) and a drafter's blog (C).

---

## 8. Not verified / open questions

1. GB/T 47020-2026 official text: field list, required depth, any mapping to SPDX/CycloneDX, and serialisation formats. The normative references (GB/T 25069-2022 only, no ISO/IEC 5962) are read in a catalogue field (A-v); the informative Annex A rests on a reseller preview (C). The clause text is needed to upgrade to A.
2. SJ/T 12097-2026 full text: everything beyond the std.samr metadata rests on one drafter's blog (C). "BOM-SW" is the name csbom.cn gives to NIISDRC's self-developed SBOM format (A, self-description). How it relates to SJ/T 12097 is not verified.
3. NIISDRC 《软件物料清单构成和要求》: was it published as a T/CQAE group standard, and with what number? The repository file shows "CQAE*****—2024 (送审稿)"; the 2025 approval draft from uip.cqae.org.cn shows "CQAE*****—2025 (报批稿)" (A, read 7 Dec 2026). Both have a blank number. ttbz.org.cn sits behind a CAPTCHA. Also open: whether the 2024 and 2025 texts are identical.
4. Whether the national SBOM platform (csbom.cn, NIISDRC-operated, launched July 2025) collects SBOMs from companies on a mandatory basis, and on what legal basis. Its sector-supervision view is documented (A, self-description); usage numbers are not.
5. Whether any binding MIIT, CAC or sectoral rule (CII, finance, energy) requires SBOM delivery. The reported 2026 CAC/MIIT CII software-supply-chain rules are **D (unverified)**.
6. The exact SBOM wording of GB/T 43698-2024. Its three-level graph is known from CNITSEC (A, see §2.4); the standard text itself was not read.
7. GB/T 43848-2024 drafting units (the lead says CAICT); not retrieved.
8. Status of the companion industry-standard projects 2025-1696T-SJ and 2025-1697T-SJ, and of 2024-1395T-SJ (industrial software BOM; probably SJ/T 12258-2026, not verified).
9. Whether the Commission plans an Art. 13(24) SBOM implementing act before December 2027. None is listed on the roadmap.
10. Final adoption and OJ citation of EN 40000-1-3. The projected publication date of 10 February 2027 is B.
11. Content of the Chinese AI-BOM guidance documents (20263049-Z-469, 20263051-Z-469); no draft text found. The G7 *SBOM for AI* content is now summarised in §1.7.
12. T/CCSA 569-2024 and DSDX: single-source (C).

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-16
- **FACT (B).** As of 16 December 2026 the CEN catalogue mirror still lists FprEN 40000-1-3 (Vulnerability Handling, the only EN 40000 part expected to be cited in the OJ) at stage 5020, formal vote opened 19 November 2026; no ratification has been recorded. Source: [standards.iteh.ai](https://standards.iteh.ai/catalog/standards/cen/487254bf-baa1-48e9-be33-658b37f6fb90/fpren-40000-1-3-2026) (archived `sources/archive/standards.iteh.ai-8189126140.agent.html`).
- **FACT (A).** On 23 November 2026 BSI, the UK national standards body, announced the UK publication of BS EN 40000-1-1 and -1-2 and stated that BS EN 40000-1-3 Vulnerability handling is due in early 2027, with BS EN 40000-1-4 Generic security requirements later in 2027. Source: [bsigroup.com](https://www.bsigroup.com/en-GB/insights-and-media/media-centre/press-releases/2026/november/first-standards-to-support-the-eu-cyber-resilience-act-published/) (archived `sources/archive/www.bsigroup.com-764150bd4b.agent.html`).
- **FACT (C).** An independent CRA guide reported on 7 December 2026 that EN 40000-1-3 missed the 30 November 2026 delivery deadline set by Implementing Decision C(2026)7861, that neither CEN-CENELEC nor the Commission had announced its delivery, and that it remains a final draft with no confirmed publication date (reported by cyberresilienceact.eu only). Source: [cyberresilienceact.eu](https://www.cyberresilienceact.eu/news/en-40000-1-3-vulnerability-standard-misses-30-november-2026-deadline.html) (archived `sources/archive/www.cyberresilienceact.eu-54883dd6f8.agent.html`).
- **FACT (C).** Inspur Information reported on 17 September 2025 that CESI ran an "SBOM data format standard conformity pilot verification" based on the approval draft (行标报批稿) of the industry standard later issued as SJ/T 12097-2026, and that this draft defines a domestic format called BOM-SW-v2.0; Inspur says its KeyarchOS V5.10 SBOM passed the first batch (self-reported). Source: [ieisystem.com](https://www.ieisystem.com/keyarchos/news/19824.html) (archived `sources/archive/www.ieisystem.com-d16ae500a4.agent.html`).
- **FACT (C).** A second participant, 中电金信 (Zhongdian Jinxin), reported on 12 December 2025 that the SBOM of its 源启 container cloud platform V3.0 passed the first batch of the CESI conformity pilot and conforms to the BOM-SW-v2.0 format defined by the SJ/T SBOM data-format approval draft (self-reported). Source: [eepw.com.cn](https://www.eepw.com.cn/zhuanlan/202512/378372.html) (archived `sources/archive/www.eepw.com.cn-a020dd94d7.agent.html`).
- **FACT (A).** The Chinese AI-BOM data-format guidance document 20263049-Z-469 was registered on 28 May 2026 with a 10-month project cycle under TC28/SC42 (AI subcommittee), and is still at the drafting stage; its drafters are CESI, 悬镜安全, East China Normal University, ZTE, Huawei, MetaX, SenseTime, Inspur Communication Information System, Baidu and Xiaomi. Source: [std.samr.gov.cn](https://std.samr.gov.cn/gb/search/gbDetailed?id=52DF0B1CABF3D2DEE06397BE0A0AD734) (archived `sources/archive/std.samr.gov.cn-afa2214b0f.agent.html`).
- **FACT (A).** The companion AI-BOM implementation guide 20263051-Z-469 was registered on the same day (28 May 2026), also with a 10-month cycle under TC28/SC42 and still at the drafting stage, with the same drafting group minus 悬镜安全, led by CESI. Source: [std.samr.gov.cn](https://std.samr.gov.cn/gb/search/gbDetailed?id=52DF0B1CABF5D2DEE06397BE0A0AD734) (archived `sources/archive/std.samr.gov.cn-33105699b7.agent.html`).
- **FACT (A).** On 1 July 2025 CESI issued a procurement notice (project no. 25CNIC-024852-77, budget 300,000 yuan) for "project topic acceptance testing" (项目课题验收测试) of its "open-source community SBOM platform project", showing that CESI, not only NIISDRC, holds a work package of the open-source community SBOM platform special project and that it was entering acceptance in mid-2025. Source: [bid.cnic.com.cn](https://bid.cnic.com.cn/fcggg/15756.jhtml) (archived `sources/archive/bid.cnic.com.cn-6015aab7c9.agent.html`).
- **FACT (B).** In an article in 中国信息安全 (2026 No. 6, reprinted 14 July 2026), three CESI authors state that GB/T 47020-2026 references SPDX and CycloneDX and adapts them to domestic needs; this is a statement by standards-institute staff, not the clause text, and does not say whether the reference is normative. Source: [secrss.com](https://www.secrss.com/articles/92148) (archived `sources/archive/www.secrss.com-fb5a8b0c98.agent.html`).
- **FACT (B).** The same CESI authors (July 2026) recommend issuing SBOM/AI-BOM management specifications and building an AI software supply-chain security supervision platform that integrates enterprise SBOM/AI-BOM, vulnerability and traceability data, with priority for Party-government bodies and critical information infrastructure; this is an expert recommendation, not adopted policy. Source: [secrss.com](https://www.secrss.com/articles/92148) (archived `sources/archive/www.secrss.com-fb5a8b0c98.agent.html`).
- **Not found.** Ministry of Natural Resources Information Centre 《自然资源领域软件物料清单(SBOM)规范》 (consultation draft reportedly 25 Aug 2025, planned for 2026): only mentioned in a Baidu Baike entry (search summary); the Baike page returned a 百度安全验证 challenge from both datacentre and residential tunnel, and WebSearch zh (incl. mnr.gov.cn domain) found no official text. Not used as fact (D).
- **Not found.** GB/T 47020-2026 clause text: openstd.samr.gov.cn online preview (showGb?type=online) via residential tunnel on 16 Dec 2026 redirects to the catalogue page (newGbInfo); clause text still unread.
- **Not found.** T/CQAE number for NIISDRC 软件物料清单构成和要求 and any other 2026 SBOM group standard: WebSearch zh found none; a ttbz.org.cn PdfFileStreamGet link returned a CAPTCHA/HTML page and was not pursued.
- **Not found.** Approval of companion SJ/T projects 2025-1696T-SJ / 2025-1697T-SJ and any official CESI list of the SBOM conformity pilot: WebSearch zh (16 Dec 2026) found only company releases (Inspur, 中电金信, 悬镜 via search summary); no CESI or MIIT primary notice found. A CSDN guide citing the pilot returned a JS challenge.
- **Not found.** EU side as of 16 Dec 2026: WebSearch en found no ratification of EN 40000-1-3, no OJ citation of any CRA harmonised standard, no Art. 13(24) SBOM implementing act or draft, no new BSI TR-03183-2 version after v2.1.0, and no new ENISA SBOM publication after the October 2026 Technical Advisory (cencenelec.eu, ec.europa.eu, enisa, secondary trackers).
- **Not found.** Binding CII software-supply-chain rule requiring SBOMs (reported 2026 CAC/MIIT 实施细则): WebSearch zh 16 Dec 2026 found no official text; remains D. Note: the CESI July 2026 article names the open-source code evaluation standard as GB/T 42744-2024, whereas the chapter (A, samr) has GB/T 43848-2024; the chapter figure stands, the article is likely in error (not checked further).

### 2026-12-11
- **FACT (A).** The final ENISA Technical Advisory for SBOM (publication date 22 October 2026; the file now served as v1.20 is byte-identical to the archived v1.10) states that it reflects feedback from experts in an SBOM Workstrand under the Commission CRA Expert Group, in a review cycle from 31 July to 11 September 2026. The CRA governance thus has a formal SBOM channel, even though no Art. 13(24) implementing act exists. Source: [enisa.europa.eu](https://www.enisa.europa.eu/sites/default/files/2026-11/ENISA%20Technical%20Advisory%20-%20Software%20Bill%20of%20Materials%20-%20v1.20.pdf) (archived `sources/archive/www.enisa.europa.eu-1a9722a4a3.agent.pdf`).
- **FACT (A).** The ENISA SBOM Technical Advisory (22 October 2026) states that the fragmentation of SBOM formats is a significant challenge for implementation and tooling, and points to conversion tooling such as OpenSSF Protobom. Source: [enisa.europa.eu](https://www.enisa.europa.eu/sites/default/files/2026-11/ENISA%20Technical%20Advisory%20-%20Software%20Bill%20of%20Materials%20-%20v1.20.pdf) (archived `sources/archive/www.enisa.europa.eu-1a9722a4a3.agent.pdf`).
- **FACT (A).** China already has an SBOM item in a sector regulator text: the NMPA device-review centre (CMDE) guideline on medical-device cybersecurity registration review (2022 revision, notice 2022 No. 7 of 9 March 2022) lists, among the device cybersecurity capabilities, capability 16 SBOM: the ability of the product to provide users with a list of all off-the-shelf software. Source: [cmde.org.cn](https://www.cmde.org.cn/directory/web/cmde/images/0r3Bxsb30LXN+MLnsLLIq9eisuHJ87Lp1ri1vNSt1PKjqDIwMjLE6tDetqmw5qOpo6gyMDIyxOq12je6xaOpLmRvY3g=.docx) (archived `sources/archive/www.cmde.org.cn-bbe6c8825c.agent.docx`).
- **FACT (A).** The same CMDE 2022 guideline requires the instructions for use, submitted in the registration dossier, to cover an off-the-shelf software list "（SBOM，若适用）" (SBOM, where applicable). Unlike the CRA (Annex II point 9, optional), the target is the user; the guideline is a technical-review guideline that applicants may depart from with justification, not a regulation. Source: [cmde.org.cn](https://www.cmde.org.cn/directory/web/cmde/images/0r3Bxsb30LXN+MLnsLLIq9eisuHJ87Lp1ri1vNSt1PKjqDIwMjLE6tDetqmw5qOpo6gyMDIyxOq12je6xaOpLmRvY3g=.docx) (archived `sources/archive/www.cmde.org.cn-bbe6c8825c.agent.docx`).
- **FACT (A).** On 20 November 2026 the TC260 secretariat opened public consultation, until 20 December 2026, on three cybersecurity-standard practice guides (consumer smart locks, smart speakers, children's smartwatches) written to implement the 《网络安全标识管理办法》 (cybersecurity label management measures). Source: [tc260.org.cn](https://www.tc260.org.cn/tc260/tzgg/202611/b713a5af222043d2afdeee8300078a11.shtml) (archived `sources/archive/www.tc260.org.cn-77c2973d3b.agent.html`).
- **FACT (A).** The three TC260 cybersecurity-label drafts (November 2026) contain no SBOM or 物料清单 requirement. Their enhanced-level code-security clause 6.5.5 requires a review mechanism for the source of open-source code and tracking of open-source vulnerabilities; the smart-speaker draft adds that open-source components should (宜) be obtained from a "national trusted open-source code repository". Source: [tc260.org.cn](https://www.tc260.org.cn/tc260/tzgg/202611/b713a5af222043d2afdeee8300078a11/files/%E3%80%8A%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E6%A0%87%E5%87%86%E5%AE%9E%E8%B7%B5%E6%8C%87%E5%8D%97%E2%80%94%E2%80%94%E7%BD%91%E7%BB%9C%E5%AE%89%E5%85%A8%E6%A0%87%E8%AF%86%20%E6%99%BA%E8%83%BD%E9%9F%B3%E7%AE%B1%E5%AE%89%E5%85%A8%E8%A6%81%E6%B1%82%EF%BC%88%E5%BE%81%E6%B1%82%E6%84%8F%E8%A7%81%E7%A8%BF%EF%BC%89%E3%80%8B.pdf.pdf) (archived `sources/archive/www.tc260.org.cn-64d61d32bd.agent.pdf`).
- **FACT (C).** A practitioner group's comments on the public-consultation draft prEN 40000-1-3 (PDF dated 9 February 2026) asked CEN to require SBOMs of "all known components" rather than "all components", and to accept SPDX, CycloneDX or structured CSV/Excel. This indicates that the consultation draft asked for more than the CRA's top-level-dependency floor; the draft text itself was not read. Source: [crabasics.com](https://www.crabasics.com/res/CRABasics_-_Executive_Summary_prEN_40000-1-3.pdf) (archived `sources/archive/www.crabasics.com-2fa2daef0c.agent.pdf`).
- **Not found.** FprEN 40000-1-3 status rechecked on 11 Dec 2026 on the iTeh CEN mirror: still stage 50.20 (formal vote, start 19 Nov 2026), projected publication 10 Feb 2027; no vote result found. WebSearch (en) found no CEN/CENELEC announcement of approval and no OJ citation of any CRA harmonised standard.
- **Not found.** Searched WebSearch (en) for a Commission Art. 13(24) SBOM implementing act, draft or consultation as of 11 Dec 2026: none found; only secondary blogs stating none adopted (latest dated 25 Nov 2026).
- **Not found.** Tried the openstd.samr.gov.cn online preview of GB/T 47020-2026 (showGb?type=online) directly: it redirects back to the catalogue page (the reader needs browser JS/CAPTCHA). The residential tunnel was down (via-casa stato: SPENTO), so the clause text is still unread.
- **Not found.** Searched WebSearch (zh/en) for approval of the SJ/T companion projects 2025-1696T-SJ and 2025-1697T-SJ and for MIIT 2026 announcements approving SBOM implementation guides: no result.
- **Not found.** Searched WebSearch (zh) for a published T/CQAE number of NIISDRC 《软件物料清单构成和要求》 and for CQAE group-standard announcements in 2026: none found; ttbz.org.cn not queried (CAPTCHA).
- **Not found.** Searched for a new BSI TR-03183-2 version after v2.1.0 (WebSearch en): none found as of 11 Dec 2026.
- **Not found.** A vendor blog (chinamedglobal.com, updated 18 Mar 2026) claims a "2024 revision" of the NMPA cybersecurity guideline with mandatory SBOM fields (name, version, supplier, licence, known CVEs). No official 2024 revision was found; the only primary text read is the 2022 revision. The claim is not used as fact (D).
- **Not found.** Searched WebSearch (zh) for whether the mandatory vehicle standard GB 44495-2024 contains an SBOM clause: only a vendor opinion (no specific SBOM format required) and reseller previews; the official text was not read.
- **Not found.** Searched for SBOM releases by MIIT/NIISDRC or TC260 in Nov–Dec 2026 and for a TC260 SBOM application guide or new SBOM project (WebSearch zh; TC260 notices page read 11 Dec 2026): none found. The TC260 Dec 2026 notices concern personal-information identification and international proposals only.

### 2026-12-04
- **FACT (A).** On 12 May 2026 CISA announced that it and G7 partners (Germany, Canada, France, Italy, Japan, the UK and the EU) released joint guidance 'Software Bill of Materials for AI – Minimum Elements'; no Chinese agency is a partner. Source: [content.govdelivery.com](https://content.govdelivery.com/accounts/USDHSCISA/bulletins/416bd74) (archived `sources/archive/content.govdelivery.com-a813b8e1fc.agent.html`).
- **FACT (A-v).** The G7 SBOM for AI – Minimum Elements (May 2026) was jointly published by BSI, ACN, ANSSI, CSE, CISA, NCSC-UK and Japan's NCO in collaboration with the European Commission; it is non-mandatory and organises AI SBOM elements in seven clusters (Metadata, System Level Properties, Models, Datasets, Infrastructure, Security Properties, KPIs), with the Models cluster including model hash value, hash algorithm and model licence. Source: [dirittobancario.it](https://www.dirittobancario.it/wp-content/uploads/2026/05/Linee-guida-G7-12-maggio-2026-trasparenza-componenti-sistemi-di-IA.pdf) (archived `sources/archive/www.dirittobancario.it-c8871e8a48.agent.pdf`).
- **FACT (A-v).** The G7 AI SBOM guidance states that its elements are in addition to the general SBOM minimum elements, i.e. it extends rather than replaces the ordinary SBOM (May 2026). Source: [dirittobancario.it](https://www.dirittobancario.it/wp-content/uploads/2026/05/Linee-guida-G7-12-maggio-2026-trasparenza-componenti-sistemi-di-IA.pdf) (archived `sources/archive/www.dirittobancario.it-c8871e8a48.agent.pdf`).
- **FACT (A).** On 19 November 2026 CEN-CENELEC announced the publication of EN 40000-1-1 (vocabulary) and EN 40000-1-2 (principles, product risk management and lifecycle activities), the first European standards under M/606; it states that standards on vulnerability handling are still being developed and that the texts are obtained through national standards catalogues. Source: [cencenelec.eu](https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-40000-1-1-and-en-40000-1-2/) (archived `sources/archive/www.cencenelec.eu-dec040edcc.agent.html`).
- **FACT (C).** A reseller's machine-translated preview of the final GB/T 47020-2026 text (accessed 4 Dec 2026) lists a single normative reference, GB/T 25069-2022 (information security terminology), takes its SBOM definition from GB/T 43698-2024 clause 3.8 (including signature information), and places 'Required Elements and Fields' in an informative Annex A; reported by ChineseStandard.net only. Source: [chinesestandard.net](https://www.chinesestandard.net/PDF/English.amp.aspx/GBT47020-2026) (archived `sources/archive/www.chinesestandard.net-0fdb913360.agent.html`).
- **FACT (A).** CNITSEC's white paper (v1.0, April 2025; file posted January 2026) describes a graded software-supply-chain evaluation service based on GB/T 43698-2024 whose 'software supply chain security graph' has three levels: basic (6 elements, no component list), general (21, including direct component references, licences, vulnerabilities and patches) and enhanced (25, adding indirect references). Source: [itsec.gov.cn](https://www.itsec.gov.cn/fwzz/fsqsxz/202601/P020260128373587735682.pdf) (archived `sources/archive/www.itsec.gov.cn-f9e31c05e1.agent.pdf`).
- **FACT (A).** On 24 July 2025 the NIISDRC-led 'Lianjian/链图 SBOM management service platform' was launched at the OpenAtom open-source ecosystem conference, built with 11 consortium members under the 'open-source community SBOM platform' special project; it claims compatibility with BOM-SW, SPDX, CycloneDX and SWID (self-reported by participating CAS institute). Source: [njis.ac.cn](http://www.njis.ac.cn/kyjz/show/287.html) (archived `sources/archive/www.njis.ac.cn-385bb803e3.agent.html`).
- **FACT (A).** The NIISDRC-operated platform csbom.cn (accessed 4 Dec 2026) calls itself a 'national-level SBOM management service platform', converts between SPDX, CycloneDX, SWID and its 'self-developed' BOM-SW format, offers SBOM conformity assessment, and describes a 'security supervision' scenario in which sector users such as finance can view SBOM management of a single enterprise to implement sector regulatory requirements. Source: [csbom.cn](https://www.csbom.cn/) (archived `sources/archive/www.csbom.cn-18d0cf7db7.agent.html`).
- **FACT (A-v).** MIIT announcement 2026 No. 18 (dated 15 July 2026, published 24 July 2026) approved 890 industry standards; per its Annex 1 list (relayed by csres.com) these include YD/T 7154-2026 on software-material description for switches and routers (in force 1 November 2026) and SJ/T 12258-2026 on industrial-software parts and BOM data models (in force 1 August 2026). Source: [wap.csres.com](http://wap.csres.com/notice/64460.html) (archived `sources/archive/wap.csres.com-eee93cacf2.agent.html`).
- **Not found.** Searched (WebSearch en, Commission pages via secondary results) for an Art. 13(24) SBOM implementing act, a draft act or consultation, or a CRA Expert Group SBOM subgroup, as of 4 Dec 2026: nothing found beyond secondary blogs saying none adopted.
- **Not found.** Searched for the T/CQAE group-standard number of NIISDRC's 软件物料清单构成和要求 (WebSearch zh); ttbz.org.cn file links return a CAPTCHA/HTML page, not attempted further. Still unverified.
- **Not found.** Searched for approval or publication of companion standards 2025-1696T-SJ (SBOM tool capability) and 2025-1697T-SJ (SBOM implementation guide) in MIIT 2026 announcements (Nos. 18, 22, 29, 30 via search results): no entry found; MIIT No. 18 annex is a scanned PDF and was not OCR-checked.
- **Not found.** Searched for a new BSI TR-03183-2 version in 2026: none found; v2.1.0 remains the latest seen.
- **Not found.** Searched for TC260/TC28 consultation drafts of the AI BOM data format (20263049-Z-469) and implementation guide (20263051-Z-469): only the std.samr registration ('正在起草') appears in search results; no draft text found.

### 2026-12-07 (review of llm-panel round 2)
- Reviewed changes in the text above: the third Chinese text is now read as a 2025 CQAE approval draft (§2.3); the 链图 launch is read in NIISDRC's own release and the "under MIIT" wording is removed (§2.3, Summary); the GB/T 47020 cited-standards field is read in a catalogue record (A-v, §2.1); the G7 SBOM for AI text is read in the ACN original (A, §1.7); the "Not found" note that cics-cert.org.cn returned 504 (2026-12-04) is deleted, because the host loads from the data centre; PURL and "sharing platform" wording corrected; Art. 13(13) 10-year retention and the C-level 18 Nov date for EN 40000-1-1/-2 added.
