# External report: "China's Open-Source Technology: Landscape and History" (Nov 2026)

*Research note, 24 Nov 2026. Branch R17 in [RESEARCH-REGISTER.md](RESEARCH-REGISTER.md). Evidence levels and labels follow [METHODOLOGY.md](METHODOLOGY.md) §4.*

## 0. What it is and how we treat it

- **The document.** *China's Open-Source Technology: Landscape and History. A report on China's digital technology value chain*, dated November 2026, 149 pages, English. The file was shared with the project as "China Technology Autonomy and Open-Source Substitution.pdf" (SHA-256 `36f38fd9…6ad`). The PDF itself names no author or institution. It is published here with the author's permission (Ian, 24 Nov 2026).
- **Scope.**
  - 7 historical periods (1994–2026) and 7 technology layers plus 2 cross-cutting themes, divided into 117 areas.
  - **504 projects**: 250 Chinese open source, 106 Chinese commercial, 112 international upstreams and 36 standards.
  - 26 named cases, 8 "dependency chains", 21 project profiles, and a funding and substitution chapter.
  - GitHub and Gitee repository data collected on **2026-11-22**.
- **Where it is.** The PDF and the extracted data are in [`data/external/cn-oss-landscape-2026-11/`](../data/external/cn-oss-landscape-2026-11/): `projects.tsv`/`.json` hold the 504 projects and `sources.tsv` the 741 links. On the site they are at [/data/](https://eu-china-commons.eu/data/).
- **Evidence level.** The report is a single secondary source, and its author is not named in the PDF, so it is level **C** ("reported by…"). It links almost every claim to a primary source, so verification is cheap. We archived 55 of its primary sources in `sources/archive/`, and we upgrade a claim to A or B only after reading the archived original.
- **Overlap with our repo.**
  - **Links:** 107 of its 741 unique links are already cited in the repo. Of the 634 new ones, 292 are not code repositories.
  - **Projects:** 93 of its 250 Chinese open-source projects are already mentioned, and **157 are new to us**; the list is in §6.

## 1. Assessment

**Strengths**
- It is the most systematic map of the *technical* layer we have seen. It puts Chinese projects, Chinese commercial products, international upstreams and standards on one map, so dependencies become visible.
- Claims are short and sourced, and cases are named systems with documents behind them, such as tenders, stock-exchange filings and CNCF/OpenInfra case studies.
- It has a transparent activity metric, the vitality index (commits 35%, contributors 25%, stars 20%, forks 10%, recency 10%; log-normalised). It also states the metric's blind spot: AtomGit- and Gitee-hosted flagships such as openEuler and OpenHarmony are excluded.
- Its tone is non-adversarial and analytic, and it consistently separates deployment evidence from activity metrics. This matches our methodology.

**Limits and points to check**
1. **Authorship not stated in the PDF.** It can be cited as grey literature once the author's full name and affiliation are added.
2. **Policy coverage is thin below the national level.**
   - It cites one Beijing measure (2026-05) and otherwise refers generically to "Beijing, Shanghai, Shenzhen and other cities".
   - Our multilevel registry (R03) is far deeper here.
   - It has **no amounts for open-source-specific public funding**. Its funding figures are for chips (the Big Fund), capital markets and corporate capex.
3. **Procurement evidence is thin.** It names two tenders (Shunyi, Fujian) and the CNITSEC list. It does not address reuse of code *between* administrations, which is our R04 focus. Its cases confirm the pattern "buy domestic products built on open-source upstreams", not "share code".
4. **Europe appears only as four short reference points:** the EC OSS strategy, Schleswig-Holstein, the Sovereign Tech Fund and the CRA.
   - It calls Eclipse Oniro "the main channel for China–Europe collaboration on open-source operating systems". That is fair for OSs, but our cooperation map (226 entries) shows a much wider set of channels.
5. **Several 2026 items need direct verification before reuse:**
   - DeepSeek-V4 / V4-Flash and its Ascend recipe;
   - SLAI T-Rex (arXiv 2607.20145);
   - Karmada graduation (CNCF, 7 Sep 2026);
   - CNITSEC Announcement No. 3 of 2026;
   - Southern Power Grid Digital 2026 interim report (>140,000 Dianhong units);
   - the Schleswig-Holstein "nearly 80%" figure, which we already hold from borncity.com and should now check on the state's own press release.
6. **Its framing is "self-reliance / substitution" (自主可控, 国产替代).** Our framing is "commons and cooperation". The facts transfer; the framing should be translated, not copied.

## 2. Findings useful to our research, by branch

> **Verification status (17.1, 26 Nov 2026).** The 70 claims of this section and §1.5 were checked against the archived primaries: **18 confirmed, 28 partly, 1 not supported, 23 not archived (still C)**, after two rounds. Several "partly" verdicts change the meaning of a claim. §7 lists the corrections, which take precedence over the wording below; per-claim table in [`verification-17.1.tsv`](../data/external/cn-oss-landscape-2026-11/verification-17.1.tsv).

### R03 / A1 — National policy and industrial-policy timeline [F, level C until verified]
- **State Council Document No. 18 (2000)** was the first joint support framework for software and integrated circuits: a VAT refund above an effective 3% rate, plus income-tax and import breaks for chips. Most industrial policy of the next 20 years followed this template. *New to the repo.*
- **Hegaoji (核高基, 2006 plan, started 2008)** was national S&T major project no. 1, covering core electronic devices, high-end chips and basic software. It funded Loongson, Phytium, NeoKylin/Kylin, Dameng and Kingbase for a decade. The report's thesis: products funded this way gained large user bases only when external shocks created migration demand (Entity List 2019, CentOS end of life 2020). *We had 核高基 only in the registry; the narrative and the "funding without users" lesson are new.*
- **Procurement milestones:**
  - Windows 8 barred from pre-installation on central-government PCs (Central Government Procurement Center notice, 16 May 2014; Windows 7 PCs and Microsoft server/office products stayed on the list) (B, [eol.cn](https://www.eol.cn/it_rz/hang_ye_zi_xun/201405/t20140521_1117077.shtml));
  - "secure and reliable" (安全可靠) pilots for Party and government bodies from 2016;
  - then Xinchuang (信创).
- **State Council General Office Document No. 34 (2025)** set common rules for identifying *domestic products* and applying *price preferences* in government procurement. The Ministry of Finance (MoF) then published procurement standards by category, including operating systems. **Not yet in the repo, and important.** How "domestic product" is defined decides whether foundation-governed open source with foreign upstreams qualifies.
- **Plans:**
  - the 14th Five-Year Plan (2021) first mentioned open source;
  - MIIT's 14th FYP for software made it a key task;
  - "AI Plus" guidance (国发〔2025〕11号, 21 Aug 2025): section (十一) asks universities to count open-source contributions towards student credits and staff evaluation (A, [gov.cn](https://www.gov.cn/gongbao/2025/issue_12266/202509/content_7039598.html)). *This matches EU academic OSPO/CURIOSS work and is a possible joint topic [I].*
  - the **15th FYP outline (Mar 2026)** calls for a national integrated compute network and continues the open-source line.
- **East Data, West Computing (东数西算, Feb 2022):** 8 hubs and 10 clusters, with a 2023 compute-network guidance (发改数据〔2023〕1779号, 25 Dec 2023, NDRC with four other issuers; A, [gov.cn](https://www.gov.cn/zhengce/zhengceku/202401/content_6924596.htm)).

### R04 — Public-administration adoption [F, level C until verified]
- **CNITSEC security and reliability evaluation (安全可靠测评).** The published lists of passing CPUs, OSs, databases and office suites, the latest being *Announcement No. 3 of 2026*, act as the **gate for procurement**: only listed products can bid in the related projects. *A structural fact missing from our PA analysis.*
- **Named PA and public-service deployments:**
  - Shunyi District education tender: one lot for Windows licences plus **2,500 Linux client seats**, compatible with UOS and Kylin. It is a dual-platform transition.
  - Fujian Department of Commerce: about 330 one-year WPS site-licence seats.
  - Beijing Ankang Hospital: new HIS running on UOS.
  - Beijing Tongren Hospital: HIS database and storage moved to domestic hardware.
  - Dongguan TCM Hospital: OpenHarmony bedside terminals on 24 beds.
  - Dongguan Metro, Chashan station: OpenHarmony fare gates.
  - Shenzhen Metro: ticketing desktops replaced.
- **Utilities and state-owned enterprises:**
  - China Southern Power Grid's **Dianhong (电鸿)**, based on OpenHarmony and openEuler, with more than 140,000 units reported in a 2026 SZSE filing; China Resources Power has Rundianhong.
  - China Mobile Cloud runs **60 PB of block storage** on Kunpeng, BC-Linux (from openEuler) and Ceph (OpenInfra case).
  - China Unicom runs a Kubernetes platform (CNCF case).
  - China Merchants Bank runs mixed domestic and imported accelerators under Kubernetes (CNCF end-user architecture).
- **Reading [I]:** these confirm our R04 negative finding. China adopts open-source-based products through procurement and certification; it does not have code sharing between administrations. The EU pattern (reuse by law, catalogues) and the Chinese one (certified domestic stack) are complementary rather than competing. This is a useful comparative pair: Schleswig-Holstein moved straight to LibreOffice/Open-Xchange, while Chinese administrations buy WPS licences.

### R12–R15 / A1 — Funding [F + I]
- **Six funding mechanisms** (the report's typology, worth adopting with credit):
  1. research programmes and public facilities;
  2. industry-fund equity;
  3. capital markets (STAR Market, 2019);
  4. government procurement;
  5. corporate R&D and capex;
  6. foundations and communities.
- **Its main claim: "different technologies suit different money".**
  - Fabs → funds and markets.
  - Databases and middleware → corporate R&D.
  - OS and office → procurement.
  - AI → capex plus national compute planning.
- **Amounts (chips, not open source):**
  - Big Fund phase 1: about RMB 138.7 bn (2014).
  - Phase 2: RMB 204.15 bn registered capital (committed, not disbursed), term Oct 2019 to Oct 2029, MoF 11.02% (A, [cninfo filing](https://static.cninfo.com.cn/finalpage/2026-01-28/1224953119.PDF)).
  - Phase 3: RMB 344 bn registered (committed) capital (May 2024), 19 founders including MoF; CCB and ICBC subscribe RMB 21.5 bn (6.25%) each; paid in within 10 years; aimed at "the whole IC value chain" (A, [CCB](https://static.cninfo.com.cn/finalpage/2024-05-28/1220172369.PDF), [ICBC](https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0527/2024052700902_c.pdf)). The AI-chip/HBM/packaging focus is a media reading (C).
  - SMIC STAR IPO: about RMB 53.2 bn (2020).
  - Alibaba: at least RMB 380 bn over 3 years in cloud and AI (Feb 2025); capex of RMB 32.1, 86.0 and 126.1 bn in FY2024, FY2025 and FY2026 (20-F).
- **Maintenance gap [I].** The report presents Germany's Sovereign Tech Fund as "a useful reference for Chinese foundations and governments" because it pays for maintaining shared components rather than building national substitutes. This supports our F2 "commons bridge fund" and a joint-maintenance proposal: shared upstreams that both sides depend on, such as OpenSSH, glibc, GCC/LLVM, Ceph and OpenSSL/Tongsuo.

### R11 / A3 — Foundations and hosting
- **Foundation counts.** As of 22 Nov 2026 (the report's data date), the China-originated projects in the report include **27 Apache top-level projects, 8 podlings and 28 CNCF projects (6 graduated)**. The data layer alone has 23 Apache top-level projects. *A number to cross-check against our registry.* The count is moving: Apache Fesod became a TLP on 24 Nov 2026 (A, [ASF](https://news.apache.org/foundation/entry/the-apache-software-foundation-announces-new-top-level-project-6)) and Auron is another candidate; their Chinese lineage (EasyExcel/Alibaba, Blaze/Kuaishou) is not confirmed in primaries (C). Recount against the ASF committee list before reuse.
- **Graduations and archivals:**
  - Karmada graduated from CNCF (Sep 2026), Dragonfly in 2025.
  - HugeGraph became an Apache top-level project: incubator graduation 21 Jan 2026, ASF announcement 12 Feb 2026 (A, [incubator.apache.org](https://incubator.apache.org/projects/hugegraph.html), [ASF](https://news.apache.org/foundation/entry/the-apache-software-foundation-announces-new-top-level-project-3)).
  - Curve (26 Oct 2024) and SuperEdge (25 Mar 2025) were **archived** by CNCF (A, [Curve](https://www.cncf.io/projects/curve/), [SuperEdge](https://www.cncf.io/projects/superedge/)). Joining a foundation does not guarantee survival.
- **Donations to OpenAtom and CCF:**
  - Linyaps (如意玲珑) and Tongsuo (2022) went to OpenAtom.
  - TencentOS Tiny became TobudOS under OpenAtom.
  - Nightingale went to the CCF Open Source Development Committee: DiDi donated it on 11 May 2022, the committee's first accepted project (A, project self-statement in the [README](https://github.com/ccfos/nightingale/blob/deb85b9c68b73edbfcb09625c4e7f84f00f361dc/README.md); a CCF-side announcement is still wanted). *That is a second Chinese host besides OpenAtom.*
- **Dual-track hosting:**
  - openEuler moved Gitee → AtomGit (Dec 2025, Gitee copies archived), and OpenHarmony followed (Apr 2026).
  - Cangjie and CANN are hosted on CSDN's GitCode.
  - The report links this partly to the Linux kernel's removal of maintainers in Oct 2024. The commit (6e90b675, 18 Oct 2024) gives only "various compliance requirements" (A, [commit](https://github.com/torvalds/linux/commit/6e90b675cf942e50c70e8394dfb5862975c3b3b2.patch)); the link to Russian companies comes from later explanations and press (C). Lesson: compliance requirements (sanctions) reached a community's maintainer list.

### R06 / A4 — Industrial stacks and standards
- **"Bottlenecks move down the dependency chain".**
  - After LoongArch reached GCC 12, Linux 5.19 and LLVM 16, the hard part moved to packages and firmware.
  - After DeepSeek released open weights, the hard part moved to operators and serving on Ascend.
  - The deepest dependencies are fabs, lithography, EDA and high-end AI chips.
- **Upstream-first strategy [F].**
  - Loongson upstreamed rather than forking.
  - Domestic accelerators join PyTorch, vLLM and Triton as **plug-ins and back-ends**: torch_npu, torch_musa, vLLM-Ascend, FlagGems and FlagTree.
  - Alibaba donated Blink to Flink (2019); Flink 1.9 shipped the Blink planner as a preview, not the default (A, [Flink](https://flink.apache.org/2019/08/22/apache-flink-1.9.0-release-announcement/)). The merge took several releases.

  *Reading [I]:* this is direct evidence for our thesis that the shared layer is cheaper to maintain together. Even the most "self-reliant" Chinese actors chose shared upstreams over parallel stacks.
- **Standards as neutral ground:**
  - SM2, SM3 and SM4 are ISO/IEC standards.
  - **RFC 8998 (2021)** adds SM to TLS 1.3, so IETF acted as an interoperability venue.
  - OpenChain ISO/IEC 5230 is being adopted by Chinese companies.
  - The OAI Public License shows how FRAND patents can coexist with open RAN code.
  - In chiplets, UCIe sits alongside the Chinese T/CESA 1248-2023 group standard.
- **Industrial:**
  - The Asset Administration Shell (Germany; Eclipse BaSyx) is cited as the digital-twin standard, with Chinese work mostly at the data layer (IoTDB).
  - Eclipse S-CORE (2024) and AGL count **SAIC** as a member.
  - OpenHarmony runs in power grids, metro systems and smart factories.
- **Open PDKs.** Only SkyWater 130, GF180 and **IHP SG13G2 (Germany)** are open, and "no Chinese process kit is publicly downloadable". *A concrete EU-side asset for education cooperation, for example with One Student One Chip (一生一芯).*

### R05 / D1 — Existing cross-participation (implicit collaboration) [F, level C]
Each item below needs a primary check before it enters `data/cooperation/eu-cn.json`:
- Inspur maintained the OpenBMC meta-inspur layer until Jan 2024, when it was removed because Inspur was "no longer active" (A, [commit](https://github.com/openbmc/openbmc/commit/a01b4dd3935ae229262ce44b1dbb4212c58e07ca)); since Jul 2024 an IEIT Systems layer (meta-ieisystem) is active (A, [tree](https://github.com/openbmc/openbmc/tree/master/meta-ieisystem)). The Inspur–IEIT corporate link is not yet sourced; do not record this as current Inspur participation. OCP contribution not checked.
- Alibaba and Tencent run SONiC at scale.
- Kata Containers: Ant Group and ISCAS hold 2 of the 7 Architecture Committee seats, next to Microsoft, NVIDIA (2), IBM and Edgeless Systems; Alibaba holds none (A, [README](https://github.com/kata-containers/community/blob/main/README.md), 30 Nov 2026, raw copy in the research run).
- Istio: Alibaba holds 1 of 13 Steering Committee seats (an elected community seat); Huawei none; no Chinese firm holds one of the nine contribution seats (Mar 2025–Feb 2026) (A, [steering README](https://github.com/istio/community/blob/master/steering/README.md), 30 Nov 2026). "Huawei and Alibaba major Istio contributors" is not supported at governance level.
- Chinese developers are core maintainers of Gitea.
- WAMR: partly supported. The first version (7 May 2019) was committed from an intel.com address with a UTC+8 timestamp (A, [repo](https://github.com/bytecodealliance/wasm-micro-runtime)); "Intel China" is an inference from the timezone and names. The 12-member TSC has four Intel members (incl. the chair), two Ant Group, one Xiaomi, two Siemens, and one each from Sony, Amazon and Midokura (A, [README](https://github.com/bytecodealliance/wasm-micro-runtime/blob/main/README.md), 30 Nov 2026).
- Harbor: partly supported. CNCF calls it its "first project born in China" (A, [CNCF](https://www.cncf.io/announcements/2020/06/23/cloud-native-computing-foundation-announces-harbor-graduation/)), and the initial commits (Feb 2016) came from vmware.com addresses with UTC+8 timestamps (A, [repo](https://github.com/goharbor/harbor)). That it was VMware's China R&D centre is an inference.
- Xiaomi is the largest contributor to Apache NuttX: 43% of non-merge commits (3,775 of 8,770) from xiaomi.com addresses, Dec 2025–Nov 2026, a lower bound; Espressif, Sony and TII also contribute (A, measured from [apache/nuttx](https://github.com/apache/nuttx), 5 Dec 2026). A clear case of a Chinese company carrying an ASF project with global users.
- SAIC is in AGL.
- Eclipse Oniro is built on OpenHarmony.

### B3 / B4 — Security and governance
- **The Log4Shell case (Dec 2021).** An Alibaba Cloud engineer reported the flaw to Apache. MIIT then suspended part of its cooperation with Alibaba Cloud because the flaw had not been reported to domestic authorities first. The report calls this a public "gap between domestic disclosure procedures and international practice". *Key case for comparing CRA vulnerability reporting with China's 2021 vulnerability rules, B3/B4.*
- **Signing infrastructure.** Sigstore, SLSA and in-toto are being adopted, but "there is no Chinese-led project of this kind yet, and signing infrastructure largely relies on transparency logs hosted abroad". *A shared-security public good where joint work is plausible, E4.*
- **SBOMs and vulnerability data.**
  - openEuler publishes SBOMs.
  - OpenDigger/OpenRank comes from ECNU X-lab.
  - Vulnerability data comes from OSV and CVE. The report does not mention CNVD or CNNVD (a gap).
- **Ethereum client diversity** is offered as a governance model for infrastructure with several implementations. It is relevant to our "fork-ability as sovereignty" framing, B2.

## 3. Analytical frames worth adopting (credit the report)

1. **Three degrees of self-reliance.**
   - *Interface compatibility:* OceanBase's Oracle mode.
   - *Owning the implementation:* LoongArch, XiangShan.
   - *Owning operations:* China Mobile Cloud carries patches, recovery and support.

   This maps onto our manifesto's definition of sovereignty: "being able to understand, maintain, adapt and fork".
2. **Open source over a project's life:** start, migration, operation, **exit**. "The greatest long-term value of open source is the freedom to change suppliers", which is why government and finance customers value foundation governance. This is direct support for manifesto point 3, written from a Chinese-industry perspective.
3. **"Nearly every successful substitute had a first user willing to take on early risk"** (Alipay, China Mobile). It is a design principle for EU–China pilots: every cooperation pilot needs a named first user.
4. **Market route and policy route** ran separately in the 2000s, converged after 2014 and merged after the 2019 shocks. This is useful for the industrial-policy chapter (A1), alongside our multilevel analysis.
5. **External shocks speed things up but do not change direction.** Only areas with a decade of prior groundwork accelerated. This argues against expecting fast results from new EU sovereignty funds without groundwork.

## 4. What changes in our documents (proposed)
- `docs/FUNDING-CHAPTER.md` and `FUNDING-MODALITIES.md`: add the six-mechanism typology and "technology ↔ money" matching. Keep chip money clearly apart from open-source money.
- `docs/MULTILEVEL-ANALYSIS.md` and `data/initiatives.json`: add Doc. 18 (2000), Hegaoji, Doc. 34 (2025), the MoF OS procurement standard, the CNITSEC lists, AI Plus (2025) and the 15th FYP outline, once each has been read on its archived primary source.
- `docs/CN-OSS-LANDSCAPE.md`: add the 157 new projects with governance stage, and add the vitality index as a second metric beside OpenRank. The two metrics share the same blind spot (AtomGit).
- `docs/CN-FOUNDATIONS.md`: add the CCF ODC as a host, the archived CNCF projects and the AtomGit migration dates.
- `data/cooperation/eu-cn.json`: add the §2 R05 items after verification. Candidates as "shared upstreams" (§5 17.5): WAMR's TSC, where Siemens (EU) sits with Ant Group and Xiaomi (CN), and Kata's Architecture Committee, which seats ISCAS and Ant Group with Edgeless Systems (EU origin not yet verified). These are existing neutral-foundation venues, an alternative to new bilateral bodies [I]. Apache NuttX (Xiaomi) is a further case.
- Literature (R02): add the report as grey literature once its authorship is known.

## 5. Further research roadmap (branch R17 and spin-offs)

| # | Task | Why | Method | Track | Priority |
|---|---|---|---|---|---|
| 17.1 | **Verify the 40 key claims** of §2 against the 55 archived primaries; upgrade C → A/B | Use the facts publicly | Read archives (pdftotext/OCR); VPN queue for failures | all | High |
| 17.2 | **Doc. 34 (2025) and the MoF procurement standards** | Find out whether foundation-governed open source and foreign upstreams count as "domestic", and what this means for EU vendors and for joint projects | Read Doc. 34 and the MoF OS/DB standards; compare with EU procurement rules and the Interoperable Europe Act | A1, B4 | High |
| 17.3 | **CNITSEC list time series 2019–2026** | Measure how far openEuler- and OpenHarmony-based products feed procurement, which is the real channel from upstream to PA | Scrape itsec.gov.cn announcements; classify products by upstream. Baseline: nine announcements, Dec 2023–Sep 2026 (A, [itsec.gov.cn](https://www.itsec.gov.cn/aqkkcp/cpgg/)). The 2023 No. 1 listings expire on 26 Dec 2026 under the three-year validity clause (A, [announcement](https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html)): watch for a renewal or re-evaluation announcement around then | A1, A5 | High |
| 17.4 | **Two-way dependency table** | Evidence for mutual interdependence: Chinese projects depend on 112 international upstreams, and Europe depends on Chinese projects such as Vue/Vite, ECharts, Ant Design, TiKV, Dragonfly, Milvus, Dify and Qwen | The report's upstream list, deps.dev and SBOMs of EU public-sector software (OSOR, code.gouv.fr, opencode.de) | B1, A5 | High |
| 17.5 | **Joint-maintenance candidates** | Basis for the bridge-fund and joint-maintenance proposal | Intersect STF-funded components with upstreams Chinese distributions patch (openEuler/Anolis) | F2, D2 | Medium |
| 17.6 | **Disclosure regimes** | The Log4Shell/MIIT case set against CRA vulnerability reporting and China's 2021 vulnerability rules: what a joint maintainer may do | Legal texts plus the case | B3, B4 | Medium |
| 17.7 | **Dual-track hosting** | Barriers to cross-contribution after the AtomGit moves | Mirror lag, foreign accounts on AtomGit, contribution flows (needs an AtomGit token) | C2, E1 | Medium |
| 17.8 | **Open-source office pair** | Comparative PA case: Schleswig-Holstein (LibreOffice/ODF) vs the Xinchuang WPS/OFD route; ODF–OFD interoperability | Primary reports on both sides | A4, D3 | Medium |
| 17.9 | **Open chip education bridge** | IHP's open PDK (EU) set against One Student One Chip and XiangShan: a neutral-ground education pilot | Contact IHP / Chips JU and OSCC; check export-control limits for mature nodes | E3, B4 | Low–Med |
| 17.10 | **Industrial standards** | AAS/BaSyx vs Chinese industrial data (IoTDB); Oniro vs Dianhong/OpenHarmony industry use | Standards documents, Eclipse working groups | A4, E3 | Low–Med |
| 17.11 | **Open-source funding amounts in China** | The report has none; we have provincial data (R12) | Extend R12 with Hegaoji outputs for OS/DB and OpenAtom donations | A1 | Medium |
| 17.12 | **Author follow-up** | Permission to publish given 24 Nov. Still open: full attribution, dataset updates, aligning methods (vitality vs OpenRank), mutual review | Fabio → Ian | G | High |

## 6. Chinese open-source projects in the report not yet in our repo (157)

Hummingbird E203, Wujian 100, XuanTie C910, XuanTie C906, One Student One Chip, NEMU, XiangShan DiffTest, torch_npu, torch_musa, openUBMC, TobudOS, Huawei LiteOS, openvela, UniProton, Spark Store, Treeland, ArkUI-X, MoonBit, Wa-lang, Cangjie, TileLang, openEuler GCC, OpenArkCompiler, WasmEdge, Alibaba Dragonwell, BiSheng JDK, Rspack, Lynx, Hippy, Qwen Code, OpenSumi, CodeGeeX, CodeFuse, Xmake, hb build tool, open-source mirror sites, Mooncakes, OneDev, Apache DevLake, KubeSphere DevOps, openEuler SBOM, StratoVirt, Kuasar, Inclavare Containers, iSulad, Karmada, Sealos, KubeVela, Rainbond, OpenKruise, Koordinator, JuiceFS, CubeFS, HwameiStor, Serverless Devs, OpenFunction, Apache SkyWalking, Nightingale, Apache HertzBeat, DeepFlow, Apache Ozhera, ChaosBlade, Elkeid, secPaver, Kube-OVN, Spiderpool, OpenYurt, Baetyl, SuperEdge, PolarDB-X, PolarDB, Databend, MatrixOne, Apache Kyuubi, RisingWave, Apache Celeborn, Apache StreamPark, Alibaba Blink, Apache EventMesh, Apache InLong, Apache BifroMQ, IK Analysis, Apache SeaTunnel, Flink CDC, Apache Linkis, DataX, Apache Paimon, Apache Amoro, Apache GraphAr, Apache Gravitino, TiDB Data Migration, Apache ShenYu, Apache brpc, Apache Seata, go-zero, Higress, Spring Cloud Alibaba, CloudWeGo, PolarisMesh, GreptimeDB, Apache Kvrocks, Apache HugeGraph, openGemini, Apache GeaFlow, NebulaGraph, TuGraph, DataEase, MinerU, Data-Juicer, WuDaoCorpora, FlagGems, Jittor, LLaMA-Factory, ms-swift, Colossal-AI, OpenRLHF, MindSpeed, SLAI T-Rex, Hunyuan, vLLM-Ascend, Mooncake, Xinference, FastDeploy, LMDeploy, KTransformers, FunASR, PaddleOCR, InsightFace, PaddleDetection, FlagTree, DeepEP, FlashMLA, DeerFlow, Cherry Studio, AstrBot, FastGPT, AgentScope, MetaGPT, SiYuan, OpenHarmony for Vehicles, dora-rs, Unitree SDK, M-Robots OS, EMQX, NanoMQ, JetLinks, openEuler Embedded, GmSSL, Casdoor, Apache Casbin, MaxKey, Apache Teaclave, Occlum, Penglai, secGear, FISCO BCOS, ChainMaker.

*Matching is by name against `docs/` and `data/`, so a project we cite under another name may appear here by mistake.*

## 7. Verification of §2 against archived primaries (17.1, 26 Nov 2026)

Checked against `sources/archive/`, including the 24 Nov residential fetches. Every evidence quote in the table was matched automatically against the archived text.

| Verdict | Claims | New level |
|---|---|---|
| Confirmed | 18 | 17 A, 1 A-v |
| Partly | 28 | 25 A, 2 B, 1 C |
| Not supported | 1 | – (Harbor/VMware China: the source does not say it). Revised 5 Dec 2026 to **Partly (A)**: CNCF calls Harbor its first project born in China, and the first commits are from vmware.com addresses in UTC+8; the China R&D centre is inferred, not stated |
| Primary not archived | 23 | C |

Round 2 (same day) added 14 non-Chinese primaries. Newly confirmed:
- **Schleswig-Holstein**: "fast 80 Prozent" of workstations on LibreOffice and Open-Xchange for about 44,000 mailboxes (press release 4 Dec 2025).
- **LoongArch upstream** in GCC 12, Linux 5.19 and LLVM 16.
- **Alibaba capex** FY2024–26 from the 20-F.

Partly confirmed:
- **CentOS**: Linux 8 end of life was end-2021; 2020 is only the announcement.
- **SMIC**: the STAR listing is confirmed, but the CNY 53.2 bn proceeds are not.

**Closed from §1.5 (now A):**
- DeepSeek-V4 / V4-Flash and SLAI T-Rex on Ascend (arXiv 2607.20145, 2607.08215).
- Karmada graduation (CNCF, 7 Sep 2026).
- CNITSEC Announcement No. 3/2026 (20 Sep 2026).
- Southern Power Grid Digital interim report 2026: "14 万余套" terminals on OpenHarmony/openEuler.

The Schleswig-Holstein release is still open.

**Corrections. These replace the wording in §2:**
1. **Doc. No. 34/2025.** "Domestic product" means place of production plus component-cost share, for goods, with a 20% price deduction. Intangible assets are excluded, and the text explicitly forbids discrimination by investor nationality, so **code origin plays no role**. This matters for the EU: the rule is about manufacturing location, not about open-source provenance.
2. The **MoF operating-system procurement standard** (财库〔2023〕34号, Dec 2023) came *before* Doc. 34/2025, not after it.
3. **The CNITSEC evaluation is voluntary** ("由企业和用户自主选择使用"). It becomes binding only through category standards, for example operating systems bought by Party and government bodies at township level and above. Announcement 3/2026 lists CPUs, AI chips, printer chips, operating systems and databases, and **no office suites**. The evaluation results are co-issued with the 国家保密科技测评中心 (secrecy-technology evaluation centre) (A, 2023 No. 1).
4. **The 14th Five-Year Plan was not the first national mention of open source.** 国发〔2015〕40号 (Internet Plus, 2015) already calls for open-source communities and foundations. Use: "first five-year plan outline to name open source".
5. **Shunyi tender.** This is a WPS office-suite licence renewal for Windows and Linux desktop environments (2,500 Linux-environment clients). It is not an operating-system migration.
6. **Beijing Tongren Hospital.** The database and storage migration is confirmed (Oct 2023), but the source does not say "domestic hardware".
7. **China Merchants Bank.** The accelerators come from three domestic vendors; there is no domestic/imported mix.
8. **China Mobile Cloud 60 PB.** Kunpeng and BC-Linux/openEuler are confirmed, but the storage is "BC distributed block storage", not Ceph.
9. **RFC 8998** is an Informational RFC on the Independent Submission stream, not an IETF-consensus standard.
10. **SAIC** is a member of AGL (2019), not of Eclipse S-CORE.
11. **Dragonfly** graduated in 2026 (the cited CNCF page is dated 14 Jan 2026), not in 2025.
12. **The Beijing open-source measure** is 京经信发〔2025〕56号, dated 24 Dec 2025. May 2026 is only its republication date.
13. **Smaller items:**
    - Fujian: the notice gives RMB 56,800 and no seat count.
    - Big Fund phase 1: the MoF notice gives no amount.
    - AtomGit and GitCode were merged on 21 Nov 2025 according to OpenAtom.
    - Hegaoji rests on a secondary source (B).

**Still to fetch.** The list is in the notes kept with the table.
- *Chinese sites:* MOST 2006 Hegaoji list, the 2014 Windows 8 notice (B secondary found), Fujian tender file, Shenzhen Metro. (MIIT 14th FYP software plan, "AI+" opinions, Big Fund 2–3 and the 2023 compute-network guidance read 30 Nov–5 Dec 2026, A.)
- *Fetchable directly:* Schleswig-Holstein, Federal Register 2019-10616, CentOS blog, GCC/Linux/LLVM release notes, CNCF Dragonfly, ASF HugeGraph, SMIC filing, Alibaba 20-F, ISO entries.
- *R05 cross-participation* (8 projects) can partly be answered from the R18 OpenDigger dump.

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-16
- **FACT (A).** As of 16 Dec 2026 Gitea is led by a six-member Core Team (formerly the TOC, created in 2023), three seats appointed by the Gitea company and three elected by the community; for 14 Jun-31 Dec 2026 the company seats are Yu Tian, Lunny Xiao and Matti Ranta and the community seats bircni, delvh and TheFox0x7. Source: [github.com](https://github.com/go-gitea/gitea/blob/main/docs/community-governance.md) (archived `sources/archive/github.com-5fe6a10303.agent.md`).
- **FACT (A-v).** Alibaba Cloud holds a seat on the SONiC Foundation Governing Board (Dennis Cai, head of network infrastructure), whose profile states close to 100,000 SONiC-based white-box switches, gateways and routers deployed at Alibaba Cloud (self-reported; page fetched 16 Dec 2026). No Tencent board member is listed. Source: [sonicfoundation.dev](https://sonicfoundation.dev/about/governance) (archived `sources/archive/sonicfoundation.dev-7676a8db9c.agent.txt`).
- **FACT (A).** On 5 Oct 2026 the SONiC Foundation announced Lenovo, NADDOD and Zhanwang (NEXAI) as new General Members; NADDOD and NEXAI plan upstream contributions (the release does not state the companies' countries). Source: [linuxfoundation.org](https://www.linuxfoundation.org/press/sonic-foundation-welcomes-new-members-to-its-growing-ai-networking-ecosystem-expands-presence-at-ocp-global-summit-2026) (archived `sources/archive/www.linuxfoundation.org-bbcb508f74.agent.txt`).
- **FACT (A).** On 16 Feb 2022 OpenChain announced that CAICT had certified ISO/IEC 5230 conformant programs at three Chinese companies, each scoped to one product: GBase 8a (GBASE), KingbaseES V8 (CETC Kingbase) and TiDB enterprise v4.0 (PingCAP). Source: [openchainproject.org](https://openchainproject.org/featured/2022/02/16/third-party-certification-china) (archived `sources/archive/openchainproject.org-4974c0be80.agent.txt`).
- **FACT (A).** On 24 May 2022 ZTE obtained OpenChain ISO/IEC 5230 conformance through CAICT third-party certification; CAICT called ZTE the fourth and largest company it had certified. Source: [openchainproject.org](https://openchainproject.org/news/2022/05/24/zte-conformance) (archived `sources/archive/openchainproject.org-171b662c89.agent.txt`).
- **FACT (A).** On 4 Apr 2023 OpenChain reported that Alibaba Cloud Computing Ltd. announced an ISO/IEC 5230 conformant program at the OSCAR Open Source Supply Chain Salon co-hosted by CAICT and OpenChain. Source: [openchainproject.org](https://openchainproject.org/news/2023/04/04/alibaba-conformance) (archived `sources/archive/openchainproject.org-2e442d262e.agent.txt`).
- **FACT (A).** On 4 Apr 2023 China Mobile (Suzhou) Software Technology Co., Ltd. announced an ISO/IEC 5230 conformant program at the same CAICT/OpenChain OSCAR salon. Source: [openchainproject.org](https://openchainproject.org/news/2023/04/04/china-mobile-conformance) (archived `sources/archive/openchainproject.org-0d42657bc3.agent.txt`).
- **FACT (A).** On 8 Jun 2026 OSCHINA joined the OpenChain Partner Program (a partnership, not a conformance claim). Source: [openchainproject.org](https://openchainproject.org/news/2026/06/08/oschina-joins-the-openchain-partner-program-to-advance-software-supply-chain-security) (archived `sources/archive/openchainproject.org-15f0e8c15a.agent.txt`).
- **FACT (A).** GitHub metadata fetched 16 Dec 2026 confirms the accelerator plug-in pattern for all five repos the report names: Ascend/pytorch (torch_npu, 'adapter plugin', created Aug 2021), MooreThreads/torch_musa (Jun 2023), vllm-project/vllm-ascend ('hardware plugin', Jan 2025, 3,328 stars), flagos-ai/FlagGems (Triton operator library, Mar 2024) and flagos-ai/FlagTree (fork of triton-lang/triton, May 2025); all had commits in Dec 2026 and FlagOpen/FlagGems now redirects to flagos-ai. Source: [api.github.com](https://api.github.com/repos/Ascend/pytorch) (archived `sources/archive/api.github.com-dc9eb9c548.agent.json`).
- **FACT (B).** At the OpenHarmony Technical Conference (Nanjing, 28 Nov 2026) the city released the 南京市开源鸿蒙智能体发展行动计划（2026—2028年） with nine tasks and targets for end-2028 of 10+ benchmark scenarios, 100+ ecosystem firms and over RMB 100 bn in revenue (targets, not outcomes), plus OpenHarmony scenarios in ten sectors (metro, police, power, water, etc.), and set up a 南京开源生态促进中心. Source: [cj.sina.com.cn](https://cj.sina.com.cn/articles/view/1887344341/707e96d502001ym4j) (archived `sources/archive/cj.sina.com.cn-7aa90fcb17.agent.txt`).
- **FACT (B).** At the same conference (28 Nov 2026) OpenAtom Foundation chair Xie Shaofeng said the foundation would keep OpenHarmony as its key priority and strengthen community governance. Source: [cj.sina.com.cn](https://cj.sina.com.cn/articles/view/1887344341/707e96d502001ym4j) (archived `sources/archive/cj.sina.com.cn-7aa90fcb17.agent.txt`).
- **FACT (B).** Huawei stated that by 2 Dec 2026 more than 103 million devices ran HarmonyOS 5, 6 and 7, the HarmonyOS ecosystem counted over 1.48 billion IoT devices and 12 million registered developers (company figures relayed by Asia News Network, 3 Dec 2026). Source: [asianews.network](https://asianews.network/huawei-honors-over-70000-internal-and-partner-employees-as-harmonyos-crosses-100-million-device-milestone/) (archived `sources/archive/asianews.network-4486bbd907.agent.txt`).
- **FACT (B).** Per Shenzhen News (29 Aug 2026), Shenzhen Metro's OpenHarmony smart-station deployment, built with PCI Technology's subsidiary 佳开鸿 and its transport distribution 交通佳鸿, covers a unified device model, tap-to-maintain operations and NearLink gate-free passage, with smart gates and door-control units; ticketing desktops are not mentioned. Source: [sznews.com](https://www.sznews.com/news/content/2026-08/29/content_32159240.htm) (archived `sources/archive/www.sznews.com-7e4f8c46e0.agent.txt`).
- **Not found.** Primary text of the Nanjing OpenHarmony agent action plan: search (zh) found only media (Sina/看点资讯, 扬子晚报 yzwb.net, eastmoney, 10jqka); no nanjing.gov.cn or Nanjing MIIT-bureau page found.
- **Not found.** Shenzhen Metro primary: sz.gov.cn post_12651651 (Shenzhen SASAC notice on Hongling South and Jixi station pilots) timed out on direct fetch and failed through the residential tunnel on 16 Dec 2026; not verified.
- **Not found.** Gitea Ltd location and company-seat holders' nationality: GitHub user profiles of lunny, Zettat123 and techknowlogick give no location; Wikipedia (not fetched) is the only lead for 'Gitea Limited'. Not verified.
- **Not found.** New China-related open-source events 1-16 Dec 2026: web searches (en/zh) on MIIT open-source documents, OpenAtom/openEuler announcements and CNCF level changes (KubeEdge, Volcano, Kmesh, HAMi) found none beyond the Nanjing conference follow-ups and Huawei's 2 Dec HarmonyOS figures.
- **Not found.** OpenChain 2026: the news index lists 2026 conformance announcements (Hitachi Energy, 42dot, MediaTek and others) but none from a mainland-Chinese company; only OSCHINA's partner-program entry (Jun 2026).
- **Not found.** Not attempted this run: ISO/IEC SM2/SM3/SM4 entries (iso.org 403 in earlier runs), T/CESA 1248-2023, Fujian tender seat count, MOST 2006 Hegaoji list.

### 2026-12-11
- **FACT (A).** On 11 Dec 2026 CNITSEC and the 国家保密科技测评中心 published 安全可靠测评复核结果公告（2026年第1号）, re-evaluation results for products in the 2023 No. 1 list, valid for three years from 26 Dec 2026; this is the renewal the chapter's §5 item 17.3 said to watch for. Source: [itsec.gov.cn](https://www.itsec.gov.cn/aqkkcp/cpgg/202612/t20261211_283734.html) (archived `sources/archive/www.itsec.gov.cn-cc016c0f98.agent.html`).
- **FACT (A).** The 11 Dec 2026 re-evaluation list carries over 13 of the 18 CPUs, 5 of the 6 operating systems and 9 of the 11 centralised databases of the 2023 No. 1 list; Alibaba Cloud's PolarDB V2.0 is renewed, while Tencent Cloud's TDSQL V8.0, 优炫 V2.1, Kylin Desktop V10, Shenwei 1621/SW421, Kirin 9006C/990 and Zhaoxin ZX-D KX-U5580 do not appear (absence is not stated as a failed review). Source: [itsec.gov.cn](https://www.itsec.gov.cn/aqkkcp/cpgg/202612/t20261211_283734.html) (archived `sources/archive/www.itsec.gov.cn-cc016c0f98.agent.html`).
- **FACT (A).** 浪潮电子信息产业股份有限公司 (stock 浪潮信息, 000977) gives its English name as IEIT SYSTEMS Co., Ltd. and its website and e-mail domain as ieisystem.com in its 2024 annual report (March 2025), which links the OpenBMC meta-ieisystem layer to the listed Inspur server company. Source: [static.cninfo.com.cn](https://static.cninfo.com.cn/finalpage/2025-03-29/1222950880.PDF) (archived `sources/archive/static.cninfo.com.cn-7bef2b9f73.agent.pdf`).
- **FACT (A).** SMIC's STAR Market IPO (listed 16 Jul 2020) raised gross proceeds of RMB 46.29 bn before the over-allotment option and RMB 53.23 bn (net RMB 52.54 bn) including the fully exercised over-allotment, per the sponsors' 2024 summary report; the report's CNY 53.2 bn figure is therefore correct as an over-allotment-inclusive total. Source: [static.cninfo.com.cn](https://static.cninfo.com.cn/finalpage/2024-04-03/1219505689.PDF) (archived `sources/archive/static.cninfo.com.cn-220718c787.agent.pdf`).
- **FACT (A).** Per the 15 Jul 2020 listing announcement, SMIC's STAR IPO gross proceeds before exercise of the over-allotment option were RMB 46,287.13 million (4,628,712.52 万元). Source: [www1.hkexnews.hk](https://www1.hkexnews.hk/listedco/listconews/sehk/2020/0715/2020071500135_c.pdf) (archived `sources/archive/www1.hkexnews.hk-278af93b0a.agent.pdf`).
- **FACT (A).** Apache Auron (Rust native vectorised engine for Spark) entered the Incubator on 5 Aug 2025 and graduated on 16 Sep 2026, when the ASF board approved the resolution establishing the Apache Auron Project; it was already a TLP before the report's 22 Nov 2026 data date. Source: [incubator.apache.org](https://incubator.apache.org/projects/auron.html) (archived `sources/archive/incubator.apache.org-1cb6e718bf.agent.html`).
- **FACT (A).** The ASF board history records the 16 Sep 2026 resolution 'Establish the Apache Auron Project' (special order, approved). Source: [whimsy.apache.org](https://whimsy.apache.org/board/minutes/Auron.html) (archived `sources/archive/whimsy.apache.org-cbc4a2ce27.agent.html`).
- **FACT (A).** As of 11 Dec 2026 github.com/kwai/blaze redirects (HTTP 301) to github.com/apache/auron, and the 'kwai' GitHub organisation describes itself as 'Kuaishou Open Source' (Beijing); the repository was created on 28 Jun 2021, which confirms Auron's Kuaishou/Blaze lineage from primary metadata. Source: [github.com](https://github.com/kwai/blaze) (archived `sources/archive/github.com-f1747e574f.agent.txt`).
- **FACT (A).** Alibaba's EasyExcel README carries a maintenance notice that EasyExcel will gradually enter maintenance mode (bug fixes only, no new features), and the alibaba/easyexcel repository is archived on GitHub (last push 29 Oct 2024). Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/alibaba/easyexcel/master/README.md) (archived `sources/archive/raw.githubusercontent.com-692bcf7656.agent.md`).
- **FACT (A).** The Incubator PMC vote to graduate Apache Fesod closed on 18 Nov 2026 (16:21 UTC, i.e. 00:21 on 19 Nov Beijing time) with 11 binding +1 votes and no -1. Source: [lists.apache.org](https://lists.apache.org/api/email.lua?id=gm22vtz1qcwnv1vkwncphg0qdh2x2rd1) (archived `sources/archive/lists.apache.org-060bee9fdb.agent.json`).
- **FACT (A).** The ASF board history records a special order on 18 Nov 2026 establishing Apache Fesod with Shuxin Pan as VP (minutes pending approval), consistent with the Incubator page's graduation date of 18 Nov 2026. Source: [whimsy.apache.org](https://whimsy.apache.org/board/minutes/Fesod.html) (archived `sources/archive/whimsy.apache.org-b6fc02eb96.agent.html`).
- **FACT (B).** At the 2026 OpenHarmony Technical Conference (Nanjing, 28 Nov 2026), OpenHarmony working-committee executive chair Zhang Xiaofeng cited 150 million lines of code and 14,000 contributors, according to IT Home (self-reported). Source: [ithome.com](https://www.ithome.com/1/034/188.htm) (archived `sources/archive/www.ithome.com-0ca40d25d7.agent.html`).
- **Not found.** ISO/IEC entries for SM2/SM3/SM4: iso.org standard pages 76382 and 67116 returned HTTP 403 again on 11 Dec 2026 (direct fetch); not verified.
- **Not found.** New MIIT/State Council open-source documents in Dec 2026: web search (zh) found none; the latest relevant hits were the MIIT industrial-internet-platform action plan (dated 29 Dec 2025) and a Guangdong 2026 AI/robotics open-source project call, neither fetched or checked this run.
- **Not found.** CNCF level changes for China-origin projects since 30 Nov 2026: the cncf/toc issues updated after 25 Nov 2026 show only administrative closure (1 Dec 2026) of HAMi's Sandbox to Incubating move, which was voted in Jul 2026 and is already 'Foundation incubating' in the report. No new graduations were found.
- **Not found.** Official OpenAtom/OpenHarmony release with Nanjing conference statistics (28 Nov 2026): only media reprints were found (IT Home, OSCHINA, CSDN, Sohu); no openatom.org or openharmony.cn primary was located.
- **Not found.** Not attempted this run: the Fujian tender file seat count, Shenzhen Metro, MOST 2006 Hegaoji list, T/CESA 1248-2023, OpenChain ISO/IEC 5230 adoption, Gitea maintainers.

### 2026-12-05
- **FACT (A).** CNITSEC's 安全可靠测评 results announcement No. 1 of 2023 (26 Dec 2023), issued jointly with the 国家保密科技测评中心, states that listed results are valid for three years from publication, so the first list (18 CPUs, 6 operating systems, 11 centralised databases) lapses on 26 Dec 2026 unless renewed. Source: [itsec.gov.cn](https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html) (archived `sources/archive/www.itsec.gov.cn-8bb46c9e5b.agent.html`).
- **FACT (A).** The same 2023 No. 1 list includes cloud-vendor databases built on open-source lineages, Alibaba Cloud's PolarDB V2.0 and Tencent Cloud's TDSQL V8.0, alongside Dameng and KingbaseES; it lists no office suites (26 Dec 2023). Source: [itsec.gov.cn](https://www.itsec.gov.cn/aqkkcp/cpgg/202312/t20231226_162074.html) (archived `sources/archive/www.itsec.gov.cn-8bb46c9e5b.agent.html`).
- **FACT (A).** As of 5 Dec 2026 the CNITSEC announcements page lists nine 安全可靠测评 results announcements: 2023 No. 1, 2024 Nos. 1-2, 2025 Nos. 1-3 and 2026 Nos. 1-3 (latest 20 Sep 2026); there is still no No. 4 of 2026. Source: [itsec.gov.cn](https://www.itsec.gov.cn/aqkkcp/cpgg/) (archived `sources/archive/www.itsec.gov.cn-5e1e904e4f.agent.html`).
- **FACT (A).** OpenBMC commit a01b4dd (3 Jan 2024), signed off by an inspur.com engineer, removed the meta-inspur layer 'because of Inspur is no longer active in the OpenBMC community'. Source: [github.com](https://github.com/openbmc/openbmc/commit/a01b4dd3935ae229262ce44b1dbb4212c58e07ca) (archived `sources/archive/github.com-97e5bbaa3a.agent.patch`).
- **FACT (A).** As of 5 Dec 2026 the OpenBMC tree contains a meta-ieisystem layer owned by an ieisystem.com maintainer, with 47 commits from 10 Jul 2024 to 19 Nov 2026; there is no meta-inspur layer (meta-bytedance is also present). Source: [github.com](https://github.com/openbmc/openbmc/tree/master/meta-ieisystem) (archived `sources/archive/github.com-2e7ce5154d.agent.txt`).
- **FACT (A).** In apache/nuttx, 3,775 of 8,770 non-merge commits (43%) between 1 Dec 2025 and 30 Nov 2026 were authored from xiaomi.com addresses, by far the largest email domain; this is a lower bound, since staff may also use personal addresses (computed 5 Dec 2026). Source: [github.com](https://github.com/apache/nuttx) (archived `sources/archive/github.com-879423e030.agent.txt`).
- **FACT (A).** WAMR's first version was committed on 7 May 2019 by Wang Xin from an intel.com address with a UTC+8 timestamp; intel.com was still the top author domain in Dec 2025-Nov 2026 (124 non-merge commits). The repo does not state the team's location, so 'Intel China' remains an inference from the timezone. Source: [github.com](https://github.com/bytecodealliance/wasm-micro-runtime) (archived `sources/archive/github.com-c53d25bdd9.agent.txt`).
- **FACT (A).** CNCF's Harbor graduation announcement (23 Jun 2020) calls Harbor 'our first project born in China', and Harbor's initial commit (1 Feb 2016) was made from a vmware.com address with a UTC+8 timestamp. Source: [cncf.io](https://www.cncf.io/announcements/2020/06/23/cloud-native-computing-foundation-announces-harbor-graduation/) (archived `sources/archive/www.cncf.io-e96adaa704.agent.html`).
- **FACT (A).** Harbor's initial commit (1 Feb 2016) and the following commits were authored from vmware.com addresses with UTC+8 timestamps. Source: [github.com](https://github.com/goharbor/harbor) (archived `sources/archive/github.com-49cb778078.agent.txt`).
- **FACT (A).** CNCF moved Curve (accepted 17 Jun 2022) to the Archived maturity level on 26 Oct 2024. Source: [cncf.io](https://www.cncf.io/projects/curve/) (archived `sources/archive/www.cncf.io-ffb1311f03.agent.html`).
- **FACT (A).** CNCF's SuperEdge page gives the archival date as 25 Mar 2025 (accepted 14 Sep 2021). Source: [cncf.io](https://www.cncf.io/projects/superedge/) (archived `sources/archive/www.cncf.io-a1123c6a47.agent.html`).
- **FACT (A).** Apache HugeGraph graduated from the Apache Incubator on 21 Jan 2026 (Incubator status page); the ASF press release announcing it as a Top-Level Project is dated 12 Feb 2026. Source: [incubator.apache.org](https://incubator.apache.org/projects/hugegraph.html) (archived `sources/archive/incubator.apache.org-d5adadb718.agent.html`).
- **FACT (A).** The ASF announced HugeGraph's graduation to Top-Level Project on 12 Feb 2026. Source: [news.apache.org](https://news.apache.org/foundation/entry/the-apache-software-foundation-announces-new-top-level-project-3) (archived `sources/archive/news.apache.org-d0009050d2.agent.html`).
- **FACT (A).** Per Big Fund II's own disclosure in a filing signed 27 Jan 2026, 国家集成电路产业投资基金二期股份有限公司 has registered capital of RMB 204.15 bn, an operating term from 22 Oct 2019 to 21 Oct 2029, and the Ministry of Finance as an 11.02% shareholder; this is committed registered capital, not disbursement. Source: [static.cninfo.com.cn](https://static.cninfo.com.cn/finalpage/2026-01-28/1224953119.PDF) (archived `sources/archive/static.cninfo.com.cn-7f31273fa6.agent.pdf`).
- **FACT (A).** The Nightingale README (version of 30 May 2025) states that DiDi donated Nightingale to the CCF Open Source Development Committee on 11 May 2022, the first project the committee accepted after it was founded (project self-statement). Source: [github.com](https://github.com/ccfos/nightingale/blob/deb85b9c68b73edbfcb09625c4e7f84f00f361dc/README.md) (archived `sources/archive/github.com-64b2483417.agent.md`).
- **Not found.** T/CESA 1248-2023 (chiplet interface standard): search shows ttbz.org.cn PDFs, including a 2025 CESA revision project CESA-2025-026. The ttbz.org.cn WAF blocked both direct and residential fetches ('请求已被阻断'), so this is not verified and is still C.
- **Not found.** Inspur to IEIT Systems (浪潮电子信息 / ieisystem.com) corporate identity: no primary fetched this run linking the meta-ieisystem layer to the former Inspur group.
- **Not found.** New events since 30 Nov 2026: searched for CNCF TOC votes or graduations of China-origin projects in Dec 2026 and for a CNITSEC Announcement No. 4/2026, and found none. openEuler Summit (13-14 Nov 2026) figures are already in CN-OSS-LANDSCAPE.md.
- **Not found.** Not attempted this run: Gitea core maintainers, ISO/IEC entries for SM2/SM3/SM4, the Fujian tender seat count, Shenzhen Metro ticketing desktops, 2016 安全可靠 pilots, and OpenChain ISO/IEC 5230 adoption.

### 2026-11-30
- **FACT (A).** The MIIT 14th Five-Year Plan for the software and IT services industry (gov.cn file dated 2021-12-01) sets a 2025 target of 2-3 open-source communities with international influence and more than 10 quality open-source projects, and has a dedicated section on developing domestic open-source foundations and cooperating with international open-source organisations. Source: [gov.cn](https://www.gov.cn/zhengce/zhengceku/2021-12/01/5655205/files/a44b507d67c74591ad4f5e55b98c4518.pdf) (archived `sources/archive/www.gov.cn-58822df322.pdf`).
- **FACT (A).** The State Council 'AI+' opinions (国发〔2025〕11号, signed 21 Aug 2025) have a section (十一) on the open-source ecosystem, which calls for an AI open-source contribution evaluation and incentive mechanism and encourages universities to count open-source contributions towards student credits and teacher evaluation. Source: [gov.cn](https://www.gov.cn/gongbao/2025/issue_12266/202509/content_7039598.html) (archived `sources/archive/www.gov.cn-a2777a38e4.agent.html`).
- **FACT (A).** The same 'AI+' opinions, under global cooperation, call for making AI technology open-source and accessible and frame AI as an international public good, with explicit reference to helping Global South countries (21 Aug 2025). Source: [gov.cn](https://www.gov.cn/gongbao/2025/issue_12266/202509/content_7039598.html) (archived `sources/archive/www.gov.cn-a2777a38e4.agent.html`).
- **FACT (A).** China Construction Bank's announcement of 27 May 2024 states that Big Fund phase III was set up by 19 institutions including the Ministry of Finance with registered capital of RMB 344 bn and is aimed at the whole integrated-circuit value chain; it does not name AI chips, HBM or packaging. Source: [static.cninfo.com.cn](https://static.cninfo.com.cn/finalpage/2024-05-28/1220172369.PDF) (archived `sources/archive/static.cninfo.com.cn-28a22b910f.agent.pdf`).
- **FACT (A).** Per the CCB and ICBC announcements (27 May 2024), each bank subscribes RMB 21.5 bn (6.25%) of Big Fund III and capital is to be paid in within 10 years of registration, so the RMB 344 bn is committed capital, not disbursed money. Source: [www1.hkexnews.hk](https://www1.hkexnews.hk/listedco/listconews/sehk/2024/0527/2024052700902_c.pdf) (archived `sources/archive/www1.hkexnews.hk-3d99483cf8.agent.pdf`).
- **FACT (A).** The 2023 compute-network guidance cited by the report is 发改数据〔2023〕1779号, issued on 25 Dec 2023 jointly by NDRC, the National Data Administration, CAC, MIIT and NEA; the full text is on the gov.cn policy library and sets a 2025 target that hub regions account for over 60% of new compute. Source: [gov.cn](https://www.gov.cn/zhengce/zhengceku/202401/content_6924596.htm) (archived `sources/archive/www.gov.cn-f1a05af069.agent.html`).
- **FACT (B).** The May 2014 Windows 8 ban was a requirement in a Central Government Procurement Center notice of 16 May 2014 on an energy-saving supplementary tender; according to Sina Tech, PCs on the list shipped with Windows 7, and Microsoft server OS and office products remained purchasable. Source: [eol.cn](https://www.eol.cn/it_rz/hang_ye_zi_xun/201405/t20140521_1117077.shtml) (archived `sources/archive/www.eol.cn-3972a98cf4.agent.html`).
- **FACT (A).** Linux kernel commit 6e90b675 (Greg Kroah-Hartman, 18 Oct 2024) removed MAINTAINERS entries 'due to various compliance requirements'; the commit text itself does not mention Russia or any company, and says the entries can return with sufficient documentation. Source: [github.com](https://github.com/torvalds/linux/commit/6e90b675cf942e50c70e8394dfb5862975c3b3b2.patch) (archived `sources/archive/github.com-9b785ccecd.agent.patch`).
- **FACT (A).** Apache Flink 1.9.0 (22 Aug 2019) shipped the Blink-based query processor, after Alibaba's donation of Blink, only as a preview; the pre-1.9 Flink processor remained the default and the one recommended for production. Source: [flink.apache.org](https://flink.apache.org/2019/08/22/apache-flink-1.9.0-release-announcement/) (archived `sources/archive/flink.apache.org-1cbe1d8612.agent.html`).
- **FACT (A).** The TobudOS README states that Tencent donated TencentOS Tiny to the OpenAtom Open Source Foundation for incubation in 2020 and that it was renamed TobudOS in 2023 (README fetched 30 Nov 2026). Source: [raw.githubusercontent.com](https://raw.githubusercontent.com/OpenAtomFoundation/TobudOS/master/README.md) (archived `sources/archive/raw.githubusercontent.com-634f9f5af8.agent.md`).
- **FACT (A).** On 24 Nov 2026 the ASF announced that Apache Fesod (Java spreadsheet library, formerly FastExcel, open-sourced Oct 2024, in the Incubator since Sep 2025) graduated to a Top-Level Project. Source: [news.apache.org](https://news.apache.org/foundation/entry/the-apache-software-foundation-announces-new-top-level-project-6) (archived `sources/archive/news.apache.org-40318a8e63.agent.html`).
- **FACT (C).** At the 2026 OpenHarmony Technical Conference in Nanjing on 28 Nov 2026, the community released RoboOH 2.0, described as its first embodied-intelligence (robotics) OS release; posts relayed from the event also claim over 100 million HarmonyOS phones, PCs and tablets based on OpenHarmony (self-reported). Source: [sina.cn](https://www.sina.cn/weibo/detail/5370695169345488.html) (archived `sources/archive/www.sina.cn-bb10cafe9e.agent.html`).
- **Not found.** ISO/IEC entries for SM2 (14888-3), SM3 (10118-3) and SM4 (18033-3 Amd 1): iso.org returned HTTP 403 to direct fetch; not verified this run.
- **Not found.** Nightingale donation to the CCF Open Source Development Committee (2022): the GitHub repo is under org 'ccfos' ('CCF Open Source'), but neither the README nor the repo metadata states the donation or its date. A CCF ODC primary is still needed.
- **Not found.** Fesod/Auron Chinese origin: the incubator proposal threads (mail-archive) and the cwiki proposal pages returned empty or 404, and the Auron README does not state its Kuaishou/Blaze origin. Still C.
- **Not found.** OpenHarmony Technical Conference (Nanjing, 28 Nov 2026) official figures (contributors 14,550+, 2,600+ compatible products): searched openatom/openharmony news via web search and found only weibo aggregation and pre-event releases. No primary yet.
- **Not found.** CNITSEC: searched for an Announcement No. 4 of 2026 (after No. 3, 20 Sep 2026) and found none as of 30 Nov 2026.
- **Not found.** Not attempted this run: Fujian tender file (seat count), Shenzhen Metro ticketing desktops, Big Fund phase II registration, 2016 安全可靠 pilots, T/CESA 1248-2023, OpenChain ISO/IEC 5230 adoption, Inspur/OpenBMC (OpenBMC MAINTAINERS path returned 404), Gitea, NuttX/Xiaomi.

## Changelog
- 2026-12-07: review queue: R05 cross-participation rewritten on governance and commit evidence (OpenBMC/Inspur, Kata, Istio, WAMR, Harbor, NuttX); Big Fund II/III as committed capital (A); kernel 2024 maintainer removal, Flink/Blink, Windows 8 wording corrected; HugeGraph/Curve/SuperEdge dates and Nightingale (A); Apache TLP count dated; CNITSEC baseline and expiry in 17.3; NDRC 1779号 and AI+ clause added; Harbor verdict in §7 revised to Partly (A).
- 26 Nov 2026: 17.1 verification (§7), two rounds: 18 confirmed, 28 partly, 1 not supported, 23 not archived; 13 corrections.
- 2026-11-24: first analysis. 55 primary sources archived: 53 by direct fetch, OceanBase/Alipay through the relay. The NDRC 2023 compute-network guidance link cited by the report (`ndrc.gov.cn/xxgk/jd/jd/202312/t20231229_1363000.html`) returns **404**, including from a residential IP; it needs a replacement source. 
- 2026-11-24 (later): the author gave permission. The PDF and the extracted dataset are published in data/external/ and on the site.
