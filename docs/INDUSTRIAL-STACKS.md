# Industrial open-source stacks: EU vs China

Scope decision of 2 Nov 2026: besides public-administration reuse, the observatory tracks how each side builds open-source stacks for its own industry. Records: `data/catalogue-verified.json`, category `industrial-stack` (10 EU, 10 CN). Evidence: A official primary, B reputable secondary, C press. Adoption figures are claims unless stated.

## Table by layer

| Layer | EU | China |
|---|---|---|
| OS | Eclipse Oniro (on OpenHarmony; Eclipse WG) [A] | openEuler (MulanPSL2; claim >16 m installs) [A]; OpenAnolis (Mulan PSL v2, Alibaba-led) [B]; OpenHarmony [B]; Kuanghong coal-mine OS [C] |
| Cloud | Sovereign Cloud Stack [A]; IPCEI-CIS, EUR 1.2 bn public cap [A] | (no dedicated record yet; openEuler/Anolis are the base layer) |
| Edge / IoT | IPCEI-CIS (edge-cloud continuum) [A] | OpenHarmony industrial use [B/C] |
| Automotive | Eclipse SDV / S-CORE [A] | (not yet covered) |
| Chips | DARE RISC-V, EuroHPC, EUR 120 m EU share [A]; RISE (global, LF) [B] | XiangShan (ICT-CAS/BOSC, Mulan PSL v2) [A] |
| AI models | OpenEuroLLM (Digital Europe) [A]; EuroLLM, Apache-2.0 [A] | DeepSeek-R1 (MIT) [A]; Qwen3 (Apache-2.0) [A]; PaddlePaddle (Apache-2.0) [A] |
| Code hosting / foundation | Eclipse Foundation (hosts several stacks above) | OpenAtom Foundation [A]; AtomGit [C] |
| Data spaces | Tractus-X / Catena-X [A]; Gaia-X [B] | (not yet covered) |

## Governance and funding pattern (fact)
- EU: foundations and associations (Eclipse, Linux Foundation, AISBL, e.V.) plus explicit public money (IPCEI-CIS, EuroHPC, Digital Europe Programme).
- China: OpenAtom Foundation as umbrella for OS projects; AI models and several OS distributions are company-led (Alibaba, Baidu, DeepSeek). Public funding is not documented in the sources read.
- Licences: EU stacks mostly Eclipse/Apache; Chinese OS and chip projects use Mulan PSL v2 (permissive, bilingual); Chinese models use MIT/Apache-2.0.

## Cross-participation (fact, sourced)
- Eclipse Oniro was established through collaboration of the Eclipse Foundation and OpenAtom and builds on OpenHarmony.
- Tractus-X lists a China community base; Catena-X's member logo wall includes CATL and Huawei (roles not described).
- EuroLLM supports Chinese as a language (no Chinese contributor documented).

## Complementarity / overlap
- Fact: both sides use RISC-V (DARE vs XiangShan) and both publish open-weight LLMs under permissive licences.
- Inference: overlap is strongest at the OS and RISC-V layers (shared base, different governance); complementarity at data spaces and automotive, where the EU leads with documented governance and China records are missing.
- Inference: Oniro is the existing institutional bridge; permissive licences on both sides (Apache, Mulan, MIT) make upstream code reuse legally low-friction.
- Proposal: add records for Chinese automotive/data-space/cloud stacks and for Gitee; use Oniro and Tractus-X China as case studies for the bridge-opportunity criterion; seek primary sources for the 16 m openEuler claim and for Kuanghong deployments (VPN queue).

## Gaps
Public funding for CN stacks undocumented; licences for several EU entries not stated on pages read; RISE and Gaia-X read only at homepage (B); MindSpore, openKylin (page 404), OpenCloudOS, Gitee, Linux Foundation Europe Open Wallet, Eclipse SDV member list not verified and not recorded.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-01
- **FACT (A).** Eclipse S-CORE, the Eclipse SDV automotive core stack, released milestone 0.10 on 3 Nov 2026 with SBOM generation in CI; the project states it is not a production release or safety certification, and on 20 Nov 2026 it gave December 2026 as the target for 1.0 (target, not outcome). Source: [eclipse.dev](https://eclipse.dev/score/articles.html) (archived `sources/archive/eclipse.dev-a7ca7b0ae2.agent.html`).
- **FACT (A).** On 6 Jan 2026 the Eclipse Foundation and VDA announced that their MoU for an automotive-grade open-source ecosystem (Eclipse SDV/S-CORE) grew from 11 signatories (June 2025) to 32 companies, including ECARX; the claimed up to 40% effort reduction and 30% faster time to market are targets, not measured outcomes. Source: [vda.de](https://vda.de/en/press/press-releases/2026/260107_Automotive-innovation-through-open-collaboration--Momentum-builds-around-open-source-software-as-a-key-driver-of-efficiency-and-success) (archived `sources/archive/vda.de-4de1a62db7.agent.html`).
- **FACT (B).** On 24 Mar 2026 heise reported that Germany's IT Planning Council made Sovereign Cloud Stack (SCS) standards binding across federal, state and local levels within the Deutschland-Stack; OSBA, which hosts SCS, welcomed the decision. Source: [heise.de](https://heise.de/-11222752) (archived `sources/archive/heise.de-f8b1d643bf.agent.html`).
- **FACT (A).** EasyXMen (开源小满), an open-source safety vehicle-control OS, was jointly launched by the OpenAtom Foundation, the China Association of Automobile Manufacturers, iSOFT (普华基础软件) and over ten OEM and chip firms incl. FAW, Dongfeng and Changan; it is mainly under LGPL v2.1 with exceptions, and its main repositories sit on AtomGit (Gitee is a mirror), page read 1 Dec 2026. Source: [gitee.com](https://gitee.com/easyxmen) (archived `sources/archive/gitee.com-567bb71882.agent.html`).
- **FACT (C).** Reported by caiwennews (3 Nov 2026): iSOFT released EasyXMen V26.10 at SAECCE 2026 (Suzhou, 27-30 Oct 2026), claiming 25 million units in mass production on 300+ vehicle models and 1,162 member organisations and 157,000+ downloads by mid-October 2026 (self-reported figures). Source: [caiwennews.com](https://www.caiwennews.com/article/1680899.shtml) (archived `sources/archive/www.caiwennews.com-fb236ee2c4.agent.html`).
- **FACT (A).** On 10 Jun 2026 the AUTOSAR Partnership (Germany-based) and iSOFT announced at the 17th AUTOSAR Open Conference in Shanghai that iSOFT contributed Adaptive Platform software components to the Common Adaptive Platform Implementation (CAPI). Source: [autosar.org](https://www.autosar.org/news-events/detail/autosar-and-isoft-announce-major-capi-contribution-to-accelerate-sdv-and-aidv-deployment) (archived `sources/archive/www.autosar.org-38f339a077.agent.html`).
- **FACT (A).** AUTOSAR published CAPI 1.0 on GitHub on 20 Aug 2026; the release notes state it was contributed by iSOFT Infrastructure Software Co., Ltd. and implements all 15 core functional clusters of the Adaptive Platform (R20-11 base). Source: [github.com](https://github.com/AUTOSAR/capi/releases/tag/v1.0.0) (archived `sources/archive/github.com-c148c3f45d.agent.json`).
- **FACT (A).** CAPI 1.0 is source-available rather than open source: AUTOSAR states the files are for information only and commercial exploitation requires a licence via AUTOSAR partnership (GitHub reports licence NOASSERTION), page read 1 Dec 2026. Source: [autosar.org](https://www.autosar.org/capi/capi-release) (archived `sources/archive/www.autosar.org-26c56b2b97.agent.html`).
- **FACT (A).** MIIT's action plan for industrial internet platforms 2026-2028 (工信部信发〔2025〕276号, 29 Dec 2025) calls for an industrial-internet-platform open-source community on the national open-source code hosting platform, encourages joint R&D based on the Mulan licence family, and asks for adaptation to OpenHarmony. Source: [gov.cn](https://www.gov.cn/zhengce/zhengceku/202601/P020260113710349619214.pdf) (archived `sources/archive/www.gov.cn-8f89cee015.agent.pdf`).
- **FACT (A).** OpenEuroLLM (Digital Europe Programme, GA 101195233) publishes Prelude, an experimental 9.1B base model under Apache 2.0 that uses the Qwen3 architecture and was trained on ~10T tokens on Leonardo (CINECA); the prelude-base repository was created on Hugging Face on 20 Jul 2026. Source: [openeurollm.eu](https://openeurollm.eu/prelude) (archived `sources/archive/openeurollm.eu-eff3e8f1a6.agent.html`).
- **FACT (A).** OpenEuroLLM's deliverables page dates the formal 'First models' deliverable to 31 Dec 2026 and final models to 31 Jan 2028, so Prelude is a pre-deliverable experimental release, not the contracted first model (page read 1 Dec 2026). Source: [openeurollm.eu](https://openeurollm.eu/deliverables) (archived `sources/archive/openeurollm.eu-b2547c5790.agent.html`).
- **Not found.** Searched (en/zh WebSearch) for an open-source Chinese trusted data space (可信数据空间) connector or stack in 2026 under the National Data Administration, OpenAtom or CAICT: none found; Guangzhou's connectors (Jun/Aug 2026) are not described as open source. Data spaces stay uncovered on the China side.
- **Not found.** Searched for a 2026 DARE RISC-V tape-out or milestone (EuroHPC, BSC, CORDIS via WebSearch): no dated tape-out found; only architecture specifications reported.
- **Not found.** ECARX's corporate origin (reported Geely-affiliated, Hangzhou) was not verified from a fetched primary source (ecarxgroup.com and SEC EDGAR fetch returned no usable content); treat 'Chinese signatory of the Eclipse-VDA MoU' as unverified until checked.
- **Not found.** A report (tech-insider.org) of 38 HPLT/OpenEuroLLM monolingual 2.15B models released in Aug 2026 was not verified on openeurollm.eu; not recorded.
