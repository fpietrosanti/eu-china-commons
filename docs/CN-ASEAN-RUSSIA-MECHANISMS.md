# China's open-source cooperation mechanisms with ASEAN and Russia, and whether they could be adapted for Europe

China's open-source cooperation with Russia is, so far, a sequence of summit pledges with no documented meeting or project; with ASEAN it produces real activity, but state-led and mostly built around access to Chinese models and compute. This note inventories every mechanism we could trace to a primary text, separates announcements from delivered results, and tests each one for adaptation to EU–China cooperation.

Research note for the EU–China Digital Commons Observatory. Compiled 27 November 2026. Evidence levels follow docs/METHODOLOGY.md §4:
- **A**: primary text read in the original language and archived.
- **A-v**: primary text read via relay.
- **B**: reliable secondary source.
- **C**: single or self-reported source.
- **D**: unverified.

Every primary cited here is archived in [`sources/archive/`](../sources/archive/) (method `research-agent` in `index.tsv`), and the full list with verbatim quotes, checked by script against the archived text, is in [`data/external/research-2026-11/asean-russia-sources.tsv`](../data/external/research-2026-11/asean-russia-sources.tsv).

---

## 1. Summary

- **FACT (A).** China's open-source cooperation with Russia exists mainly as **treaty-style language in top-level texts**. It has moved from operating systems (2021) to "AI and open-source technologies" (2024) to a "software cooperation mechanism" (2026). The 16 May 2024 joint statement commits both sides to "建立并用好定期磋商机制加强人工智能和开源技术合作". The Russian text reads "запустить механизм регулярных консультаций в целях укрепления сотрудничества в области развития искусственного интеллекта и технологий открытого кода".
- **FACT (A).** The prime ministers' communiqué of 3 November 2025 placed this work in an **AI Working Group under the Communications and IT Cooperation Subcommission** of the Regular Meeting of Heads of Government. It created an "AI Cooperation Expert Committee" there, described as an "analysis and consultation mechanism".
- **FACT (A).** The communiqué of 21 October 2026 still only commits both sides to "制定并批准…专家委员会运作规程" (draft and approve the committee's rules of procedure). The Russian text calls the body "Экспертный совет по сотрудничеству в области искусственного интеллекта" (Expert Council), not committee ([government.ru](http://government.ru/news/60255/), archived `government.ru-672e228700.agent.html`).
- **INFERENCE.** Two and a half years after the 2024 pledge, the consultation mechanism exists on paper. No public record of a meeting dedicated to AI and open source was found, and no joint open-source project was found.
- **FACT (A).** China–ASEAN cooperation is **denser and more operational**, but it is **state-led and industrial-promotion oriented**.
  - In September 2025 in Nanning, MOST published a three-year AI capacity plan for ASEAN (2025–2027), whose items include co-building "人工智能开源开放社区" (B).
  - At the same event, MOST launched a "China–ASEAN AI Open Source Alliance" (B).
  - NDRC and Guangxi launched a "China–ASEAN Countries AI Application Cooperation Center" whose remit includes "提供开源开放服务" (A).
  - In January 2026 ASEAN digital ministers endorsed an **ASEAN-China Digital Work Plan for 2026** that names "open-sources" as one of its focus areas (A).
  - MIIT and CAICT opened a China–ASEAN AI Industry Innovation Center in Beijing on 24 May 2026, with the ASEAN Secretary-General present (A).
  - On 16 November 2026 China–ASEAN leaders welcomed China's proposal to make 2027 the "China–ASEAN Year of AI Cooperation" (A). Like the 2024 leaders' statement, this text does not contain "开源". At leaders' level open source is absent; it appears only in ministerial work plans (ADGMIN 2026) and Chinese unilateral plans.
- **FACT (B/C).** The most concrete open-source output in ASEAN with a Chinese component is not intergovernmental. It is **AI Singapore's Qwen-SEA-LION-v4** (Nov 2025), an open-weight regional model built on Alibaba's Qwen3-32B (B).
- **FACT (C).** A Malaysian university, UTAR, opened an OpenHarmony club with the OpenHarmony TSC chair in July 2026.
- **FACT (B).** One year after launch, Chinese official media report Guangxi AI agreements with 8 ASEAN states, but they report **no outputs of the open-source alliance** (no repository, membership list or charter was found).
- **INFERENCE.** The Chinese template is the same across partners:
  - The SCO "AI Application Cooperation Center" (Tianjin, May 2025) and the ASEAN centre (Nanning, Sept 2025) use an identical four-part remit: development foundations, **open-source and open services**, industry matchmaking, and talent.
  - "Open source" here means mainly **access to Chinese open-weight models, compute and platforms**. It does not mean jointly governed commons.
  - The model is asymmetric: China is the provider and the partner is the recipient.
- **Verdict for Europe:**
  - The China–Russia model is **not adaptable**. It is a geopolitical alignment instrument, and EU sanctions and the suspension of cooperation with Russia exclude it.
  - The China–ASEAN model is **not adaptable as a package**, because Europe is not a capacity-building recipient. **Several of its instruments are adaptable with changes**:
    - an open-source line in an existing digital dialogue's work plan;
    - a technical expert group;
    - foundation-hosted joint projects instead of state-launched "alliances";
    - reciprocal OSPO and training exchanges;
    - transparent evaluation of open-weight models.
  - The ASEAN-China 2026 work plan lists open source as a focus area. The **ASEAN-EU 2026 Digital Work Plan does not** (A, two primaries: the ADGMIN 6 statement and the 25th AEMM joint statement). This is a gap in Europe's own ASEAN offer.

---

## 2. Mechanism inventory

"Delivered" means a documented result, not an announcement. Announced items are marked *(announced)*.

| # | Mechanism | Partners | Instrument | Start | Owner (CN side) | Delivered outputs | Level | Source |
|---|---|---|---|---|---|---|---|---|
| R1 | Cooperation on terminal OS (Aurora, HarmonyOS, openEuler) under the MIIT–Mintsifry MoU on digital technology development | CN–RU | PM regular-meeting communiqué | 30 Nov 2021 | MIIT | None documented. A Russian openEuler derivative, OpenScaler, exists as a community and company effort (C). | A (text); C (OpenScaler) | mfa-cn-ru-pm26-communique-2021-12-01.html |
| R2 | "Regular consultation mechanism" on AI and open-source technologies | CN–RU | Heads-of-state joint statement | 16 May 2024 | Not named | No public meeting record found | A (CN + RU) | mfa-cn-ru-2024-05-16.html; kremlin-supplement-6132-ru-cn-2024-05-16.html |
| R3 | AI Working Group plus AI Cooperation Expert Committee, under the Communications and IT Cooperation Subcommission | CN–RU | PM communiqué (intergovernmental commission) | 3 Nov 2025 (*committee announced*) | Subcommission (MIIT side inferred, not stated) | Rules of procedure still to be approved as of Oct 2026. The Russian text (2026) names the body "Экспертный совет" (Expert Council); the Chinese text has 专家委员会. | A | mfa-cn-ru-pm30-communique-2025-11-04.html; xinhua-cn-ru-pm31-2026-10-22.html; government.ru-672e228700.agent.html |
| R4 | Open-source cooperation clause (projects, communities, industrial uptake) | CN–RU | PM communiqués 2025, 2026; summit statement 2026 | Nov 2025 | Not named | None documented | A | same as R3; mfa-cn-ru-2026-05-20.html |
| R5 | "Software cooperation mechanism" to explore | CN–RU | Heads-of-state joint statement | 20 May 2026 (*announced*) | Not named | None | A | mfa-cn-ru-2026-05-20.html |
| R6 | Russia–China inter-agency working group (Mintsifry plus Chinese agencies) on AI | CN–RU | Ministerial working group | Before May 2026 | Not named | Manturov says it "has been created" | C | comnews-digital-silk-road-moscow-beijing-2026-05-21.html |
| R7 | Consultations on military applications of AI | CN–RU | Foreign-ministry consultations | 20 Nov 2025 | MFA | Meeting held; no open-source content | B | profile-ru-cn-military-ai-consultations-2025-11-21.html |
| A1 | ASEAN-China Joint Statement on a Sustainable and Inclusive Digital Ecosystem | ASEAN–CN | Leaders' joint statement (27th summit, Vientiane) | 10 Oct 2024 | MFA / MIIT | Basis for the 2026–2030 action plan. The statement **does not mention open source**. | A | asean-china-2024-joint-statement-digital-ecosystem.pdf |
| A2 | MOST three-year work plan on AI capacity for ASEAN (2025–2027): local-language LLMs, compute alliance, "co-build AI open-source/open communities" | ASEAN–CN | Unilateral ministry plan, presented at a conference | 16 Sep 2025 | MOST (Intl. Cooperation Dept.), Guangxi | Training courses (see A7); target "AI cooperation system by 2027" | B (full text not found) | chinanews-most-asean-ai-plan-2025-09-16.html |
| A3 | China–ASEAN AI Open Source Alliance (中国—东盟人工智能开源联盟) | ASEAN–CN | State-launched alliance, presented as a project supporting the China–ASEAN AI Innovation Cooperation Center | 16 Sep 2025 | MOST / Guangxi | **None found.** No charter, members or repository located. | B (launch); D (activity) | chinanews-most-asean-ai-plan-2025-09-16.html |
| A4 | China–ASEAN Countries AI Application Cooperation Center ("南A中心", Nanning) | ASEAN–CN | NDRC-led centre, provincial implementation | 18 Sep 2025 | NDRC, Guangxi gov. | By Dec 2025: 61 domestic AI projects signed, 54 "AI+" opportunity lists, 84 ASEAN scenario demands, 14 ASEAN firms signed. These figures are self-reported. On 26 May 2026 an Enterprise Alliance of the centre was founded in Nanning (founders Moore Threads, AgiBot/智元创新, ZTE and the Guangxi Guoyan ASEAN Innovation-Driven Development Center; 55 first-batch members; no ASEAN members named; remit does not mention open source). It is a different body from the AI Open Source Alliance (A3). | A (launch); C (figures); B (Enterprise Alliance) | ndrc-cn-asean-ai-ministerial-roundtable-2025-09-18.html; stdaily-2026-10-13-guangxi.html; finance.eastmoney.com-72ec5809f1.agent.html |
| A5 | China–ASEAN AI Ministerial Roundtable and proposed "China–ASEAN AI ministerial cooperation mechanism" | ASEAN–CN | Ministerial roundtable | 18 Sep 2025 (*mechanism proposed*) | NDRC, Guangxi | Roundtable held; mechanism status unknown | A | ndrc-cn-asean-ai-ministerial-roundtable-2025-09-18.html |
| A6 | ASEAN-China Digital Work Plan 2026 (focus: policy alignment, infrastructure, **open-sources**, security) and Action Plan 2026–2030 | ASEAN–CN | ADGMIN+China work plan, endorsed by ASEAN ministers | 16 Jan 2026 | MIIT | Endorsed; implementation reports not yet published | A | adgmin6-jms-2026-digital-go-jp.pdf; chinadaily-adgmin6-china-2026-01-16.html |
| A7 | ASEAN "AI+" industrial talent training course (15 days; 20+ participants from 8 ASEAN states) | ASEAN–CN | Government training programme | 20 Jul 2026 | MOST Intl. Cooperation Dept.; Guangxi ASEAN Technology Transfer Center | Course held | B | stdaily-2026-07-21.html |
| A8 | China–ASEAN AI Industry Innovation Center (Beijing; Guangxi sub-centre from 17 Sep 2026) | ASEAN–CN | MIIT/CAICT centre under the ADGMIN+China channel | 24 May 2026 | MIIT, CAICT | Inaugurated; ASEAN SG speech | A (SG remarks) | asean-sg-remarks-china-asean-ai-industry-innovation-center-2026-05.pdf |
| A9 | Qwen-SEA-LION-v4 (open-weight regional LLM on Qwen3-32B) | AI Singapore (SG national programme) plus Alibaba Cloud | Company–national programme collaboration | 24 Nov 2025 | Alibaba (company) | Model released, free download on AISG site and Hugging Face. MIT licence (model card). Successor Qwen-SEA-LION-v4.5-27B-IT is post-trained on Qwen3.6-27B, also MIT. | B (company press release; multiple media); A (licence, model cards) | alibabacloud-qwen-sea-lion-v4-2025-11-24.html; huggingface.co-c925a305ef.agent.html; huggingface.co-f45d5ffbed.agent.html |
| A10 | UTAR OpenHarmony club (Malaysia) | UTAR plus OpenHarmony TSC / Huawei | University–community link | 1 Jul 2026 | Huawei / OpenHarmony TSC | Club inaugurated | C | thestar-utar-openharmony-club-2026-07-19.html |
| A11 | China–ASEAN Year of AI Cooperation 2027 | ASEAN–CN | Leaders' joint statement (5th anniversary of the Comprehensive Strategic Partnership, Manila) | 16 Nov 2026 (*announced*) | MFA | Proposal welcomed by ASEAN. The statement **does not mention open source**. | A | id.china-embassy.gov.cn-29e0613ca8.agent.html |
| A12 | ACFTA 3.0 Upgrade Protocol, Chapter 9 (Digital Economy) | ASEAN–CN | Binding trade agreement | In force 1 Dec 2026 | MOFCOM | Art. 9.18 on AI cooperation; Art. 9.26 sets up a committee and, within two years, discussions on a work programme including "source code". **No reference to open source** in the chapter. | A (EN chapter); A-v (MOFCOM Q&A) | www.enterprisesg.gov.sg-eca03ebe29.agent.pdf; www.news.cn-8d996e96d1.agent.html |
| O1 | China–SCO AI Application Cooperation Center (same four-part remit incl. "提供开源开放服务") | SCO–CN | NDRC-led centre | 29 May 2025 | NDRC, Tianjin | Not assessed | B | xinhua-china-sco-ai-forum-2025-05-30.html |
| O2 | China–BRICS AI Development and Cooperation Center (at CAICT) | BRICS–CN | MIIT-led centre | 19 Jul 2024 | MIIT, CAICT | First overseas "transfer centre" (Kuaishou, Brazil, May 2025) | C | search summary only (not archived) |
| O3 | Global AI Governance Action Plan, point 5 ("打造跨国开源社区和安全、可靠开源平台"; open-source compliance and community security guidelines) | Global | Unilateral Chinese action plan (WAIC) | 26 Jul 2025 | MFA / WAIC | Text | A | mfa-global-ai-governance-action-plan-2025-07-26.html |
| O4 | World AI Cooperation Organization (29 founding states incl. Russia, Indonesia, Laos, Cambodia) | Global | Intergovernmental treaty organisation, HQ Shanghai | 16 Jul 2026 | MFA | Agreement signed | A | mfa-en-waico-2026-07-17.html |
| O5 | NDRC "AI Cooperation Development Action Plan", action 3 "开源生态共享行动" | Global | Unilateral Chinese plan | 17 Jul 2026 | NDRC | Text | A | ndrc-ai-cooperation-action-plan-2026-07-17.html |
| O6 | APEC Digital and AI Ministerial (Chengdu): "open source" raised to APEC ministerial level for the first time | APEC | Ministerial statement (China host) | 23 Jul 2026 | MIIT | Text (as reported by MIIT minister) | B | thepaper-apec-digital-ai-ministerial-2026.html |

---

## 3. China–ASEAN

### 3.1 Formal layer: ADGMIN+China

- **FACT (A).** On 10 October 2024, at the 27th ASEAN-China Summit, the parties adopted the *ASEAN-China Joint Statement on Facilitating Cooperation in Building a Sustainable and Inclusive Digital Ecosystem*.
  - It covers policy exchange, infrastructure, emerging technologies including "best practices in artificial intelligence principles, development, safety and governance", digital security and literacy.
  - **It does not mention open source.**
  - It names the ASEAN-China Digital Ministers' Meeting as the delivery mechanism.
- **FACT (A).** The 6th ADGMIN (Hanoi, 15–16 January 2026) recorded four China items:
  - It "noted the establishment of the China-ASEAN AI Industry Innovation Center and the China-ASEAN Digital Academy".
  - It "endorsed the Action Plan for China-ASEAN Cooperation on Building a Sustainable and Inclusive Digital Ecosystem (2026–2030)".
  - It also endorsed the "ASEAN-China Digital Work Plan for 2026 focusing on policy and strategy alignment, digital infrastructure, open-sources, digital security and trust".
  - China was represented by MIIT Vice-Minister Zhang Yunming (B, China Daily).
- **FACT (A).** In the same statement the ASEAN-EU 2026 Digital Work Plan covers:
  - secure and trusted connectivity;
  - AI governance;
  - digital platforms and online scams;
  - digital standards;
  - digital trade;
  - Earth observation.

  It does **not** list open source. The text of the 2026 work plans themselves was not found.
- **FACT (A).** The 25th ASEAN-EU Ministerial Meeting (27–28 April 2026, joint statement para 29) gives the same topic list for the ASEAN-EU 2026 Digital Work Plan and does not mention open source ([data.consilium.europa.eu](https://data.consilium.europa.eu/doc/document/ST-8291-2026-INIT/en/pdf), Council 8291/26, archived `data.consilium.europa.eu-315e79b29c.agent.pdf`). This is a second primary for the gap.
- **FACT (A).** The 12th EU-Singapore Senior Officials' Meeting (13 November 2026) recalled the EU-Singapore Digital Partnership priorities: AI, online safety and scams, cybersecurity, verifiable credentials and trust services, cross-border data flows, semiconductors and quantum. Open source is not among them ([eeas.europa.eu](https://www.eeas.europa.eu/eeas/eu-and-singapore-hold-12th-senior-officials-meeting_en), archived `www.eeas.europa.eu-a7f5745898.agent.html`). **INFERENCE.** A bilateral EU-Singapore entry point for E2b would also be a new item.
- **FACT (A).** On 16 November 2026 China and ASEAN leaders adopted a joint statement on the 5th anniversary of their Comprehensive Strategic Partnership (A11). ASEAN welcomed China's proposal to make 2027 the "China–ASEAN Year of AI Cooperation" (point 14). Point 13 routes digital cooperation through the Digital Ministers' Meeting, the 2026–2030 Action Plan and the annual digital work plans. The statement does not contain "开源" ([id.china-embassy.gov.cn](https://id.china-embassy.gov.cn/wjyw/202611/t20261118_12061938.htm), archived `id.china-embassy.gov.cn-29e0613ca8.agent.html`).
  - **To monitor:** whether the 2027 Year programme and the ASEAN-China Digital Work Plan 2027 keep the "open-sources" line.
- **FACT (A).** Chapter 9 (Digital Economy) of the ACFTA 3.0 Upgrade Protocol entered into force on 1 December 2026 (A12). Article 9.18 sets out AI cooperation. Article 9.26 establishes a committee and commits the Parties to start, within two years, discussions on a work programme that includes "source code" and ICT products using cryptography. The chapter contains no reference to open source ([enterprisesg.gov.sg](https://www.enterprisesg.gov.sg/-/media/esg/Files/Non-Financial-Assistance/For-Companies/Free-Trade-Agreements/ACFTA/ACFTA-9-Digital-Economy), archived `www.enterprisesg.gov.sg-eca03ebe29.agent.pdf`). MOFCOM's Q&A of 16 November 2026 confirms the entry-into-force date and the digital sub-committee, and does not mention 开源 (A-v, [news.cn](https://www.news.cn/fortune/20261116/ca0b26a84de14a4eb70811a94e5e3851/c.html), archived `www.news.cn-8d996e96d1.agent.html`).
- **FACT (A).** On 24 May 2026 the ASEAN Secretary-General opened the **China-ASEAN AI Industry Innovation Center** in Beijing. In his speech:
  - He thanked MIIT and CAICT and called the inauguration the implementation of the 2026–2030 Action Plan.
  - He urged "low-cost, replicable Large Language Models tailored to ASEAN needs".
  - He announced an ASEAN AI Safety Network (AI SAFE) with regulatory-sandbox cooperation "between ASEAN and China".
  - He said ACFTA 3.0, signed in October 2025, contains Digital Economy chapters.
  - He said DEFA was "set for signing in November 2026". **Update (B):** DEFA was signed in Manila on 14 November 2026 and enters into force 180 days after signature, according to Singapore's METI as reported by The Straits Times ([thestar.com.my](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/14/asean-states-sign-digital-economy-framework-agreement-which-kicks-in-from-early-2027), archived `www.thestar.com.my-d6144233a5.agent.html`). The same report notes Singapore's ASEAN chairmanship in 2027.

  The speech does not mention open source.

### 3.2 Operational layer: Guangxi as the delivery platform

- **FACT (B).** On 16 September 2025 MOST published in Nanning the *面向东盟人工智能赋能发展科技能力提升行动三年工作方案(2025-2027)*. Its main items are:
  - joint R&D;
  - LLMs in local languages;
  - sector scenarios;
  - visiting scientists;
  - a China–ASEAN AI cooperation network;
  - a China–ASEAN AI Compute Alliance;
  - "携手开展人工智能全球治理，共建人工智能开源开放社区，推动模型开源和基础设施开放共享".

  The target is "到2027年…基本建立中国与东盟各国的人工智能合作体系". Officials from Cambodia, Indonesia, Laos and Malaysia reportedly endorsed it. The full text was not found on most.gov.cn.
- **FACT (B).** The same day, a "China–ASEAN AI Open Source Alliance" was launched as one of the projects supporting the China–ASEAN AI Innovation Cooperation Center.
  - **NOT VERIFIED:** founders, members, governance, licence policy, repositories and platform. No trace was found in follow-up reporting from 2026.
- **FACT (A).** On 18 September 2025 NDRC and the Guangxi government co-hosted the 2025 China–ASEAN AI Ministerial Roundtable. The roundtable:
  - launched the **China–ASEAN Countries AI Application Cooperation Center**, explicitly to implement Xi's SCO+ pledge on "人工智能应用合作中心";
  - set the centre's remit as "夯实人工智能发展基础、提供开源开放服务、加强产业合作对接、促进人才培育";
  - proposed a China–ASEAN "AI+" action;
  - proposed a **China–ASEAN AI ministerial cooperation mechanism**.

  ASEAN states and observer states sent representatives of their AI authorities.
- **FACT (B, figures C).** The centre ("南A中心") follows a "北上广研发+广西集成+东盟应用" path, with R&D in Beijing, Shanghai and Guangzhou, integration in Guangxi, and application in ASEAN. Nanning has issued 22 support measures. Self-reported results as of December 2025 are 61 domestic AI projects signed, 54 "AI+" opportunity lists, 84 ASEAN scenario demands and 14 ASEAN firms signed.
- **FACT (B).** On 20 July 2026 MOST's International Cooperation Department ran a 15-day "AI+" training course in Nanning. It had 20+ participants (executives, researchers and officials) from Brunei, Cambodia, Indonesia, Laos, Malaysia, Myanmar, Thailand and Viet Nam. The Guangxi ASEAN Technology Transfer Center hosted it.
- **FACT (B, C for figures).** At the September 2026 technology-transfer conference, Xinhua and S&T Daily reported three things:
  - One year after the plan, Guangxi had AI cooperation with 8 ASEAN states.
  - "ASEAN sets the problem, Guangxi publishes the challenge" scenarios were released covering 7 ASEAN states.
  - Since 2013 China has bilateral technology-transfer mechanisms with 9 ASEAN states and has trained 1,400+ technical staff.

  **Neither report mentions the open-source alliance.**
- **FACT (B).** A September 2026 S&T Daily report describes iFlytek's "Spark ASEAN multilingual LLM" and private deployment, CSG power-line AI in Laos, and Runjian (80+ compute and data-centre projects in ASEAN). These are commercial deployments, not open-source projects.

### 3.3 Company and community layer

- **FACT (B).** On 24 November 2025 AI Singapore, the national programme launched by Singapore's National Research Foundation, released **Qwen-SEA-LION-v4**:
  - It is "built on Alibaba's Qwen3-32B foundation model".
  - It is free to download from AISG and Hugging Face.
  - AISG contributed "open-source region-specific data curation".
  - Media reported the switch from Meta's Llama family (B, TechNode, SCMP, Computer Weekly).

  **INFERENCE.** This is the clearest delivered "China–ASEAN open-source AI" output, and it came from company-to-programme cooperation on open weights, not from an intergovernmental mechanism.
- **FACT (A).** AI Singapore's Hugging Face model card gives the licence of Qwen-SEA-LION-v4-32B-IT as MIT, with base model Qwen3-32B. The successor Qwen-SEA-LION-v4.5-27B-IT is post-trained on Qwen3.6-27B and is also MIT-licensed (cards fetched 28 Nov 2026; [huggingface.co](https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT), archived `huggingface.co-f45d5ffbed.agent.html`). The licence of the Qwen base models was not re-checked.
  - **INFERENCE.** The Qwen lineage has persisted across two SEA-LION generations. This reinforces E5.
- **FACT (B).** On 19 May 2025 Malaysia's Communications Ministry launched a "Strategic Artificial Intelligence Infrastructure" run by the Malaysian firm Skyvast Cloud. It hosts DeepSeek, described by the Deputy Minister as Malaysia's first national-scale sovereign LLM and DeepSeek's first such deployment outside China ([developingtelecoms.com](https://www.developingtelecoms.com/telecom-technology/data-centres-networks/18504-malaysia-launches-sovereign-ai-stack-with-deepseek-and-huawei-gpus.html), archived `www.developingtelecoms.com-258ca72137.agent.html`).
- **FACT (B).** The next day the Deputy Minister's office retracted her remarks that Huawei Ascend GPUs powered the stack. No reason was given; the retraction came shortly after criticism by the US AI adviser David Sacks. Only the Huawei remarks were retracted ([developingtelecoms.com](https://developingtelecoms.com/telecom-technology/data-centres-networks/18512-malaysia-ministry-backtracks-on-use-of-huawei-gpus-in-sovereign-ai-stack.html), archived `developingtelecoms.com-b4ad93102c.agent.html`).
  - **INFERENCE.** This is a second ASEAN government-linked deployment of a Chinese open-weight model, beside Qwen-SEA-LION. The "model access" strand of Chinese open source is easier for ASEAN governments to adopt than the hardware strand, which draws US export-control pressure. This supports E5.
- **FACT (C).** On 1 July 2026 Universiti Tunku Abdul Rahman (Malaysia) inaugurated an OpenHarmony club, described as the first outside China. Huawei's Chen Haibo, who chairs the OpenHarmony TSC, co-officiated. OpenAtom is not mentioned.
- **FACT (C).** openEuler exhibited at FOSSASIA Summit 2024 (Viet Nam participants mentioned). These are not structured ASEAN programmes.
- **NOT FOUND:** Gitee or ModelScope international programmes targeting ASEAN, and OpenAtom MoUs with ASEAN governments or foundations.

### 3.4 Governance reading

- **INFERENCE.** The China–ASEAN layer stacks several instruments:
  - leaders' statements (A1);
  - ministerial work plans in an ASEAN-owned forum (ADGMIN, A6);
  - Chinese unilateral ministry plans presented to ASEAN (A2);
  - state-launched alliances and centres hosted by a Chinese province (A3, A4, A8);
  - company deals (A9, A10).
- **INFERENCE.** Funding is Chinese central and provincial (Nanning's 22 measures). No ASEAN co-funding was found.
- **INFERENCE.** Three ministries run parallel China–ASEAN AI centres: MOST (innovation centre and alliance), NDRC (application centre) and MIIT/CAICT (industry innovation centre).
  - **FACT (A).** In point 14 of the 16 November 2026 joint statement ASEAN leaders acknowledged China's efforts to build all three centres together. The China–ASEAN AI Open Source Alliance (A3) is not mentioned (archived `id.china-embassy.gov.cn-29e0613ca8.agent.html`).
  - **INFERENCE (revised).** ASEAN has acknowledged the three-centre structure at leaders' level. Whether it reflects competition or division of labour is not documented.
- **FACT (A).** A fourth Chinese body is active in bilateral digital channels with ASEAN states: the National Data Administration (NDA, administered by NDRC). On 22 November 2026 NDA head Liu Liehong and Singapore's Senior Minister of State Tan Kiat How co-chaired the 3rd China-Singapore Digital Policy Dialogue in Singapore. Topics were cross-border data flows, data infrastructure, mutual recognition of rules and standards, and trusted data for industry AI. The readout does not mention open source ([ndrc.gov.cn](https://www.ndrc.gov.cn/fzggw/wld/llh/zyhd/202611/t20261126_1409074.html), archived `www.ndrc.gov.cn-811f456e11.agent.html`).
- **INFERENCE.** The binding trade layer (ACFTA 3.0, A12) treats code only as "source code", a trade-secret and disclosure topic, not as a commons. China–ASEAN "open source" remains confined to ministerial work plans and Chinese unilateral plans.
- **INFERENCE.** "Open source" is used in two senses:
  - mainly, as access to Chinese open-weight models, compute and tooling for ASEAN users;
  - only secondarily, as jointly governed communities.

  No evidence was found of ASEAN maintainers in governance roles in Chinese foundations.

---

## 4. China–Russia

### 4.1 Text trail (all A unless stated)

| Date | Document | Open-source wording |
|---|---|---|
| 30 Nov 2021 | 26th PM regular meeting communiqué | Cooperation in terminal operating systems, "包括极光、鸿蒙、欧拉操作系统", under the MIIT–Mintsifry MoU on digital technology development |
| 16 May 2024 | Heads-of-state joint statement, 75th anniversary | ICT list includes "开源" / "открытый исходный код"; and "建立并用好定期磋商机制加强人工智能和开源技术合作" / "запустить механизм регулярных консультаций… искусственного интеллекта и технологий открытого кода" |
| 8 May 2025 | Heads-of-state joint statement, 80th anniversary of victory | **No "开源"**. The AI paragraph refers to the China–BRICS AI Development and Cooperation Center and the AI capacity-building plan. |
| 3–4 Nov 2025 | 30th PM communiqué (Hangzhou) | Creates the AI Cooperation Expert Committee within the subcommission's AI Working Group "作为分析与协商机制". Separate open-source clause: "在开源领域持续加强合作，鼓励企业、开发者等积极拥抱开源，共同打造优质开源项目和社区，推动优质开源成果在重点行业的产业化落地". Also CAC–Roskomnadzor exchanges. |
| 20 May 2026 | Heads-of-state joint statement (treaty extended) | "双方商定探索建立软件合作机制，共同赋能数字基础设施建设。深化开源领域合作交流…" |
| 21 Oct 2026 | 31st PM communiqué (St Petersburg) | "制定并批准人工智能合作专家委员会运作规程"; "持续加强软件领域开源合作…推动在工业领域重点行业推广". Also: joint AI conference in China in 2027; federated-learning pilot; MOST–Russian Ministry of Economic Development innovation MoU (20 May 2026); resumption of the 4th China–Russia Innovation Dialogue. Russian text (government.ru): "Экспертный совет" for the committee, and a new phrase "осуществлять совместное развитие в области открытого исходного кода между двумя странами" (joint development in open source between the two countries). |

### 4.2 Did the consultation mechanism meet?

- **NOT VERIFIED.** No dated meeting of an "AI and open-source consultation mechanism" was found in Chinese or Russian sources (MFA, gov.cn, Kremlin, Russian press).
- **FACT (A).** The 2025 and 2026 PM communiqués place AI cooperation in the **AI Working Group of the Communications and IT Cooperation Subcommission**. The 2026 communiqué shows the expert committee's rules were still not approved.
- **FACT (C).** In May 2026 First Deputy PM Manturov said a Russian–Chinese inter-agency working group of Mintsifry and Chinese agencies "has been created" (ComNews). The same article finds no open-source content in practical Russia–China digital cooperation.
- **FACT (B).** On 20 November 2025 Moscow hosted Russia–China foreign-ministry consultations on military applications of AI. Open source was not mentioned.
- **INFERENCE.** The 2024 "regular consultation mechanism" has most likely been folded into the existing subcommission structure. No public output is documented (no minutes, projects or repositories). The level is not verified.

### 4.3 Russian open-source context

- **FACT (B).** On 18 October 2024 a Linux kernel MAINTAINERS patch removed about a dozen entries, most of them Russian maintainers, "due to various compliance requirements". kernel.org's administrator linked the removals to employers on US/EU sanctions lists. Linus Torvalds publicly backed the removal (The Register, Heise, LWN). Their code remained in the tree.
- **FACT (C).** GitFlic, a Russian code-hosting platform, belongs to Resolute, which is controlled by Astra Group (CNews, Oct 2024). Mintsifry's national open-source repository experiment (2022–2024, operator ANO "Открытый код") was reoriented to existing platforms and then to rules for domestic repositories. This comes from secondary search results; the Mintsifry primary was not fetched.
- **FACT (C).** OpenScaler is a Russian community distribution derived from openEuler. The company "Личи Технологии" offers paid support, including on Yandex Cloud Marketplace. It is the only concrete Russian product found that is based on a Chinese open-source operating system.
- **NOT VERIFIED.** Any Russian distribution of OpenHarmony; any role for Kaspersky or Yandex in China–Russia open-source cooperation.
- **NOT FETCHED (B, from background knowledge).** GitHub restricted accounts of sanctioned Russian entities from 2022. Re-fetch before publishing.

### 4.4 Reading

- **INFERENCE.** For Russia, open-source cooperation with China is a **substitute channel** after sanctions cut it off from Western foundations and platforms (see the kernel episode).
  - **FACT (A).** The Kremlin primaries qualify this. Pr-2812 (30 December 2024, item 2a) tasks the Government with Sberbank to ensure further cooperation with the PRC in AI research and development; open source is not mentioned ([kremlin.ru](http://kremlin.ru/acts/assignments/orders/76076), archived `kremlin.ru-00ed1e7641.agent.html`). Pr-22 (3 January 2026) orders the priority use of Russian generative-AI foundation models in public administration and critical information infrastructure, and does not mention China ([kremlin.ru](http://kremlin.ru/acts/assignments/orders/78992), archived `kremlin.ru-be911cf7e8.agent.html`).
  - **FACT (A).** In his AI Journey speech of 26 November 2026 Putin said Russia "bets on sovereign foundation models" (GigaChat, Yandex) and proposed more support for them. The transcript does not mention China or open source ([kremlin.ru](http://kremlin.ru/events/president/news/81358), archived `kremlin.ru-492146f263.agent.txt`).
  - **INFERENCE.** Russia pursues AI R&D cooperation with China while reserving government and critical-infrastructure deployment for domestic models. Chinese open-weight models are not positioned as a substitute in the state sector. The substitute-channel reading holds for platforms and R&D, not for model supply. This is consistent with zero documented open-source outputs of the CN–RU mechanisms.
- **INFERENCE.** For China, it adds a partner to the "against politicisation of technology" narrative found in the 2025 and 2026 statements.
- **INFERENCE.** The delivery record is thin. The text has escalated (consultation, then expert committee, then software mechanism) while documented outputs stay at zero.

---

## 5. Other comparable mechanisms

- **SCO (B).** On 29 May 2025 NDRC and Tianjin published the *中国—上合组织国家人工智能应用合作中心建设方案*. Its four-part remit is identical to the ASEAN centre's and includes "提供开源开放服务".
  - **FACT (A).** The SCO heads-of-state statement on AI (1 September 2025) does not contain "开源".
  - **INFERENCE.** Nanning copies the Tianjin design.
- **BRICS (C).** The China–BRICS AI Development and Cooperation Center was launched at CAICT on 19 July 2024. MIIT Vice-Minister Shan Zhongde attended. No open-source content was found.
- **Africa.**
  - **FACT (A-v via secrss).** The *China–Africa Digital Cooperation Development Action Plan* (29 July 2024) proposes "共建人工智能合作中心" but contains no "开源".
  - **NOT VERIFIED.** The KAIYUANSHE lead that MIIT promoted openEuler in Africa in July 2024.
- **Global layer.**
  - **FACT (A).** Point 5 of the WAIC *Global AI Governance Action Plan* (26 July 2025, 13 points) calls for cross-border open-source communities, secure open-source platforms, open-source compliance systems and community security guidelines.
  - **FACT (A).** Point 12 covers capacity building for developing countries generally.
  - **FACT (A).** **The plan does not mention ASEAN.** This corrects the KAIYUANSHE lead.
  - **FACT (A).** NDRC's *人工智能合作发展行动计划* (17 July 2026), action 3, adds "协同制定开源合规体系与安全准则" and "支持各国基于开源模型开展本土化创新".
  - **FACT (A).** The WAICO founding agreement was signed on 16 July 2026 by 29 states, including Russia, Indonesia, Laos and Pakistan.
  - **FACT (B).** The APEC Digital and AI Ministerial (Chengdu, July 2026) raised "open source" to APEC ministerial level for the first time, according to MIIT.
- **MIIT "International AI Open Source Cooperation Initiative".**
  - **FACT (C).** It was announced on 10 July 2025 for release at WAIC with OpenAtom, CSDN and OSChina (aibase).
  - **NOT VERIFIED.** Whether it was actually released.
  - **FACT (B).** In October 2026 MIIT referred to building the AI open-source community **AtomGit**.

---

## 6. Adaptability matrix for Europe

EU baseline (from this repo's EU-CN-COOPERATION-MAP, level A):
- The EU–China High-Level Digital Dialogue is dormant; its last round was in September 2023. The Council's 2026 calendar for the International Digital Strategy (note 5270/26, 14 January 2026) lists it only as "TBC" (A, [data.consilium.europa.eu](https://data.consilium.europa.eu/doc/document/ST-5270-2026-INIT/en/pdf), archived `data.consilium.europa.eu-ea8faa8989.agent.pdf`). No 2026 round was found by 28 November 2026, so E2 depends on a dialogue that is not scheduled.
- The EU–China ICT Dialogue (DG CONNECT–MIIT) has not met since 2020; resumption was agreed in 2023.
- The Cross-Border Data Flow Communication Mechanism is active (2024; 2nd meeting July 2025).
- The Joint Steering Committee on S&T is active.

Legal anchors:
- the Council Recommendation on research security, C/2024/3510 (A, EUR-Lex);
- the CRA, including open-source steward obligations;
- NIS2;
- the EU restrictive measures on Russia;
- the EU dual-use regulation;
- the AI Act obligations for GPAI providers and modifiers.

| Mechanism (ref) | Instrument type | What it actually delivers | Dependencies created | EU law and values compatibility | Verdict | EU–China version |
|---|---|---|---|---|---|---|
| CN–RU regular consultation on AI and OSS (R2) | Heads-of-state joint statement | Political signal; no documented meetings | Russian reliance on Chinese platforms (OpenScaler / openEuler) | **Incompatible for EU–Russia.** EU sanctions, the suspension of R&I cooperation with Russian public entities since 2022, and foundation compliance practice (kernel 2024) exclude it. For EU–China, a summit-level pledge without a work plan repeats the CN–RU failure mode. | **Not adaptable** (EU–RU). Not useful as a template (EU–CN). | None. Use it as a negative lesson: a pledge without a body, rules and minutes delivers nothing. |
| CN–RU AI Working Group and Expert Committee (R3) | Working group under an intergovernmental commission; expert committee with industry and academia | Not yet operational (rules pending, Oct 2026) | None yet | The **form** (expert committee under a sectoral subcommission) matches EU practice, e.g. the ICT Dialogue working groups. The content (sovereignty, regulation coordination against "politicisation") does not. | **Adaptable with changes** (form only, EU–CN) | **E1:** a technical expert group on open-source supply-chain security under the ICT Dialogue or Digital Dialogue, with published ToR and minutes and multistakeholder observers (foundations, OSPOs). |
| CN–RU "software cooperation mechanism" (R5) | Summit pledge | Nothing yet | — | Not applicable to the EU. EU–China software cooperation is market-based and subject to CRA, NIS2 and procurement rules. | **Not adaptable** | — |
| ADGMIN+China work plan with an "open-sources" line (A6) | Annual ministerial work plan in a partner-owned forum | Work plan endorsed; implementation reports pending | Low by itself | Compatible: it is a dialogue work-plan item. | **Adaptable** | **E2:** add an "open source and digital commons" line to the work plan of the EU–China Digital Dialogue or ICT Dialogue when they resume. **E2b (EU–ASEAN):** add open source to the ASEAN-EU Digital Work Plan 2027, closing the gap with ASEAN-China 2026. |
| MOST three-year AI capacity plan (A2) | Unilateral donor plan presented to partners | Training, scenarios, LLMs in local languages | High. Partners depend on Chinese models, compute and integrators (the "北上广研发+广西集成+东盟应用" design). | The EU is not a recipient. The donor–recipient asymmetry is inapplicable, and the Global Gateway already plays this role for the EU in ASEAN. | **Not adaptable** (EU–CN) | Reciprocal version only (E4). |
| China–ASEAN AI Open Source Alliance (A3) | State-launched alliance | Nothing documented | Unknown | Opaque membership and governance conflict with open-governance norms. Research-security due diligence would be hard. | **Adaptable with changes** | **E3:** joint projects hosted by a **neutral foundation** under existing open governance (e.g. Eclipse Foundation or Linux Foundation Europe with OpenAtom; the OpenHarmony × Eclipse Oniro precedent, KAIYUANSHE C). Requirements: open membership, public repositories, IP policy, sanctions and export-control screening of members. |
| AI Application Cooperation Centers, SCO / ASEAN (A4, O1) | NDRC centre with provincial implementation | Deal pipeline: projects signed, demand lists | High. Commercial market access for Chinese AI firms. | An industrial-promotion vehicle, not a commons. Data, AI Act and procurement issues would arise in the EU. | **Not adaptable** | — |
| MIIT/CAICT AI Industry Innovation Center (A8) | Ministry-affiliated centre | Showcase, dialogue, standards coordination | Medium | CAICT is MIIT-affiliated. Standards coordination is compatible via ETSI/CEN-CENELEC channels, but not via a China-hosted centre. | **Adaptable with changes** | Standards and OSS-compliance exchange inside E1. No physical centre. |
| Training courses (A7) | Government-funded short courses | 20+ trainees per course | Soft dependency (network, product familiarity) | Reciprocal exchanges are compatible, subject to research security (C/2024/3510). | **Adaptable with changes** | **E4:** reciprocal OSPO-to-OSPO exchange: EU OSPO network / OSOR and university OSPOs with Chinese university OSPOs. Short, symmetric, public curricula, and no sensitive technologies. |
| Qwen-SEA-LION (A9) | Company plus public programme, open weights | Released regional model | Model-lineage dependency on Qwen, persisting across two generations (v4 on Qwen3-32B, v4.5 on Qwen3.6-27B; both MIT, A). Update cadence controlled by Alibaba. Malaysia's sovereign AI stack hosting DeepSeek (May 2025, B) shows the same pattern. | Compatible if licence terms are met. AI Act GPAI duties fall on modifiers in scope. A security evaluation is advisable. | **Adaptable with changes** (it already happens de facto) | **E5:** EU public LLM programmes publish open, reproducible evaluations (safety, bias, provenance) of Chinese open-weight bases before use. A joint benchmark on European low-resource languages with Chinese labs is possible on neutral infrastructure. |
| UTAR OpenHarmony club (A10) | University–community link | One club | Low | Compatible | **Adaptable** | Already exists in EU form (Oniro). Extend it through student-club and maintainer-mentoring programmes. |
| WAIC Action Plan pt 5 / NDRC plan action 3 (O3, O5) | Unilateral global plans | Text | — | Shared topics with the CRA: OSS compliance and security guidelines | **Adaptable with changes** (as an agenda) | E1 agenda item: compare CRA steward obligations with China's SBOM standards SJ/T 12097-2026 (project 2024-1400T-SJ) and GB/T 47020-2026 ([CRA-SBOM-CN](CRA-SBOM-CN.md)) and open-source compliance guidelines. |
| WAICO (O4) | Treaty organisation, HQ Shanghai | Organisation established | Institutional dependency on a China-hosted body | The EU and its member states are not founders (as reported). Joining is a political decision beyond this project's scope. | **Not adaptable** (as a channel for this project) | Engage through the UN Global Dialogue on AI Governance instead. |

---

## 7. Concrete proposals

These are recommendations (INFERENCE), ranked by feasibility.

1. **E2: an open-source line in an existing dialogue.** When the EU–China High-Level Digital Dialogue or the ICT Dialogue resumes, add a work-plan item called "open source and digital commons".
   - Model: the ASEAN-China 2026 work plan line, but with EU-style transparency (public agenda and outcome note).
   - No new body is needed.
   - Owners: DG CONNECT with MIIT. The EU-CN-COOPERATION-MAP already identifies the HL Digital Dialogue as owner (map row 1).
2. **E1: a technical expert group on open-source supply-chain security.** This is the EU counterpart of the China–Russia "expert committee", but with published ToR and minutes and foundation observers. Agenda:
   - CRA open-source steward obligations against China's SBOM data-format standards ([CRA-SBOM-CN](CRA-SBOM-CN.md)) and OSS compliance guidelines (WAIC pt 5, NDRC action 3);
   - vulnerability-disclosure interoperability (CVE / CNVD);
   - licence-compliance case law ([GPL-CASE-LAW](GPL-CASE-LAW.md)).
3. **E3: neutral-foundation hosting rule.** Any EU-supported joint project with Chinese partners is hosted by an established open-governance foundation. A state-launched "alliance" is not acceptable. Members are screened against EU sanctions lists, which matters because several EU Russia packages list Chinese entities (B, not re-fetched). Founding members of Chinese alliances such as the AI Application Cooperation Center Enterprise Alliance (A4) should be screened against EU and US export-control lists before any EU participation. Whether any of its founders is listed was not verified.
4. **E4: reciprocal OSPO exchanges.** Run symmetric 1–2 week exchanges between EU and Chinese public-sector and university OSPOs on topics such as governance, licence compliance, maintainer funding and procurement. These are reviewed under the 2024 research-security Recommendation.
5. **E5: transparent evaluation of open weights.** EU-funded LLM programmes publish reproducible evaluations of Chinese open-weight base models before using them. This would make the de facto "Qwen-SEA-LION" pattern auditable.
6. **E2b: EU–ASEAN.** Propose an open-source item for the ASEAN-EU Digital Work Plan 2027 and for a Global Gateway SCOPE-Digital component. This would give ASEAN partners a jointly governed option beside the Chinese model-access offer.
   - Concrete entry points: the ASEAN-EU digital dialogue (held in Hanoi on 13 January 2026, Council 5270/26, A), the non-binding ASEAN-EU Digital Trade Principles under negotiation (AEM-EU, 22 September 2026, A, [asean.org](https://asean.org/wp-content/uploads/2026/09/AEM-EU-22-JMS-f.pdf), archived `asean.org-eee1cf96ad.agent.pdf`), and the EU-Singapore Digital Partnership.
   - The EU-Singapore DTA and the ASEAN-EU Digital Trade Principles could pair source-code protection with an explicit open-source cooperation clause. This would differentiate the EU offer from ACFTA 3.0, which treats code only as "source code" (A12).
   - Timing: 2027 brings Singapore's ASEAN chairmanship, the China–ASEAN Year of AI Cooperation and the first year of DEFA implementation.
7. **Russia: no adaptation; monitor instead.** Track the China–Russia expert committee and software mechanism (31st PM communiqué follow-up, 2027). Flag any project in which EU-hosted foundations could be asked to accept sanctioned entities through Chinese intermediaries.

---

## 8. Not verified, corrections, and open questions

**Corrections to the KAIYUANSHE leads (level C):**
- **Lead 1 (China–Russia, May 2024): confirmed (A)** in both the Chinese and the Russian text.
- **Lead 2a (MIIT "International AI Open Source Cooperation Initiative"):** the announcement is confirmed (C). Its release at WAIC 2025 is **not verified**.
- **Lead 2b (MOST China–ASEAN AI open-source community):** **partly confirmed (B).**
  - The MOST plan says "共建人工智能开源开放社区".
  - The body actually launched is a "China–ASEAN AI Open Source Alliance".
  - No community platform was found.
- **Lead 3 (WAIC action plan):** the 13 points are confirmed and point 5 is confirmed (A). **"China–ASEAN capacity building" is not in the text**; point 12 is generic. Correction.
- **Lead 4 ("co-builds communities with ASEAN"):** **not supported** by any delivered community found. It is an aspiration (C).

**Open questions:**
1. Membership, charter and repositories of the China–ASEAN AI Open Source Alliance. Next step: ask the Guangxi S&T Department and the China–ASEAN Technology Transfer Center.
2. Full texts of the MOST 2025–2027 plan, the ASEAN-China Digital Work Plan 2026 and Action Plan 2026–2030, and the ASEAN-EU Digital Work Plan 2026.
3. Whether the "China–ASEAN AI ministerial cooperation mechanism" (proposed September 2025) has met.
4. Dates and minutes of meetings of the China–Russia Communications and IT Subcommission AI Working Group, 2024–2026. *Partly closed (2026-12-07):* the Russian text of the 31st communiqué was fetched (see §4.1); the 30th is still not fetched.
5. *Partly closed (2026-12-07):* Qwen-SEA-LION-v4 and v4.5 are MIT-licensed (A, see §3.3). Still open: the licence of the Qwen3 / Qwen3.6 base models, and whether AISG's funding comes from the National Multimodal LLM Programme.
6. The openEuler-in-Africa lead (July 2024) and Huawei's OpenHarmony/openEuler work in the Middle East (opensourceforu, Nov 2025; not fetched).
7. The ChinaDaily claim that the 2026 ASEAN-China work plan includes "open-source technologies" exchanges is consistent with the ADGMIN statement (A). Concrete activities are unknown.
8. Mintsifry's primary decision on the national repository, and the GitHub 2022 restrictions. Both need a primary re-fetch.
9. Whether any EU member state already runs an open-source item in a bilateral China dialogue (cross-check the EU-CN-COOPERATION-MAP member-state rows).

## Updates (continuous research)

*Entries added by the continuous-research agents (see [tools/research_loop](../tools/research_loop/README.md)). Each fact has an archived source and a verbatim quote checked by script. They have not yet been reviewed: the text and conclusions above change only after review ([review queue](research-loop/REVIEW-QUEUE.md)).*

### 2026-12-10
- **FACT (A).** On 13 September 2026, at Session II of the 18th BRICS Summit in New Delhi, Xi Jinping put forward an 'AI open-source and inclusiveness initiative' (人工智能开源普惠倡议), the first of five initiatives, under which China will take the lead in building a 'BRICS AI open-source zone' (MFA English: 'BRICS AI open source community'), support LLM development and application cooperation and run AI training courses. This is an announcement; no platform, members or repository were found, and Russia is a BRICS member, so it is a new multilateral channel that includes Russia. Source: [ve.china-embassy.gov.cn](https://ve.china-embassy.gov.cn/zgxw/202609/t20260913_12021298.htm) (archived `sources/archive/ve.china-embassy.gov.cn-43e6a97601.agent.html`).
- **FACT (A).** The MFA English readout of 13 September 2026 renders Xi's BRICS proposal as 'the open source and inclusive AI initiative', under which China 'will be a pioneer in establishing a BRICS AI open source community'. Source: [mfa.gov.cn](https://www.mfa.gov.cn/eng./zy/jj/xjpfydcxjzgjldrdsbchw/202609/t20260913_12021317.html) (archived `sources/archive/www.mfa.gov.cn-c9ccce3340.agent.html`).
- **FACT (A).** The New Delhi Declaration of the XVIII BRICS Summit (12 September 2026, adopted by all members including Russia and China) addresses AI in paragraph 81 (accessibility of AI resources, safety, the AI Impact Summit and WAIC) but contains no reference to open source; Xi's open-source zone proposal, made the next day, is a unilateral Chinese offer, not a BRICS commitment. Source: [d2jiw2zrmmyqt8.cloudfront.net](https://d2jiw2zrmmyqt8.cloudfront.net/wp-content/uploads/2026/09/12171332/New-Delhi-Declaration-2026.pdf) (archived `sources/archive/d2jiw2zrmmyqt8.cloudfront.net-83f2320ced.agent.txt`).
- **FACT (B).** On 17 September 2026 the 2026 China-ASEAN AI Ministerial Roundtable (theme: AI governance and security) was held in Nanning with ministers from Brunei, Laos and Myanmar, deputy-level officials from Cambodia, Viet Nam, Singapore (Senior Minister of State Low Yen Ling) and Malaysia, Indonesia's BRIN and Thailand's Big Data Institute, and CAC Deputy Director Wang Jingtao. It released an AI ethics and security cooperation initiative for ASEAN, unveiled a World Data Organization China-ASEAN data cooperation committee and a China-ASEAN AI Academy, and the chair's five-point consensus names 'encouraging open source and openness' as the first element of the framework. Source: [lztz.gov.cn](https://www.lztz.gov.cn/tzdt/szjj/zzq/t19700101_3796704.html) (archived `sources/archive/www.lztz.gov.cn-7ab94f07e3.agent.html`).
- **FACT (B).** A Guangxi-authored Economic Daily article of 3 December 2026 calls the September 2026 meeting the 'second China-ASEAN AI Ministerial Roundtable' and claims that in two years China-ASEAN AI cooperation moved 'from initiative to institutionalised operation'; the claim is self-reported and the article names no open-source project, only commercial deployments (Malaysia agriculture AI, Midea Thailand, Ant International). Source: [gxnews.com.cn](http://www.gxnews.com.cn/staticpages/20261203/newgx6b113af8-22022737.shtml) (archived `sources/archive/www.gxnews.com.cn-dbf44c960e.agent.html`).
- **FACT (A).** On 4 December 2025 the Cyberspace Administration of China published 'China's Initiative on Deepening China-ASEAN Cooperation on Digital Governance' with three chapters (cybersecurity, AI governance, cross-border data flows), including a CERT cooperation mechanism and a threat-information sharing platform; the text does not mention open source (开源). Source: [cac.gov.cn](https://www.cac.gov.cn/2025-12/04/c_1766577618120237.htm) (archived `sources/archive/www.cac.gov.cn-fdd3fb5216.agent.html`).
- **FACT (B).** According to Kommersant (23 July 2026), Russia's Ministry of Digital Development said the WAICO agreement signed on 16 July 2026 contains no obligation for members to use particular AI models and does not regulate technology transfer; the same report says Russia's AI law adopted in July 2026 distinguishes 'sovereign' models from 'national' models, whose components may include open-source solutions. Source: [kommersant.ru](https://www.kommersant.ru/doc/8832528) (archived `sources/archive/www.kommersant.ru-5e721c5dbf.agent.html`).
- **FACT (A).** In a signed article in Argumenty i Fakty republished by the Chinese Embassy in Moscow on 18 September 2026, Ambassador Zhang Hanhui cited the 2024 agreement to 'establish a regular consultation mechanism to strengthen AI and open-source cooperation' as a shared achievement but reported no meeting or output of it; he also wrote that 'nearly 40 countries including Russia' signed the WAICO agreement, whereas MFA and other official sources give 29 founding states. Source: [ru.china-embassy.gov.cn](https://ru.china-embassy.gov.cn/dshd/202609/t20260918_12025570.htm) (archived `sources/archive/ru.china-embassy.gov.cn-3e5a043edf.agent.html`).
- **FACT (B).** On 4 November 2026 the World Internet Conference Wuzhen Summit (theme 'open source and openness, joint building and sharing') released an 'Action Initiative on Jointly Building Global Open AI' (携手构建全球开放人工智能行动倡议), according to a Qiushi commentary; the initiative text itself was not found. Source: [qstheory.cn](http://qstheory.cn/20261104/3e2ff2b870694190a12cfd79e5bdbfbb/c.html) (archived `sources/archive/qstheory.cn-37778fb67a.agent.html`).
- **FACT (C).** Economic Daily (via Xinhua, 16 November 2026) reported at the Wuzhen Summit that China's 'national-level AI open-source community' has over 11 million users and over 70,000 hosted models, and that Qwen has over 470 open models; these are self-reported figures. Source: [news.cn](https://www.news.cn/tech/20261116/5cbcec6ab97e433b8ab337accd6fdaaf/c.html) (archived `sources/archive/www.news.cn-570278be79.agent.html`).
- **FACT (B).** The RIAC report No. 117/2026 on Russia-China dialogue (Moscow, 2026, Russian and Chinese co-authors) describes S&T and AI cooperation as increasingly applied but notes that the two countries are at different stages of technological development; its text contains no reference to open source. Source: [russiancouncil.ru](https://russiancouncil.ru/papers/Russia-China-2026-Report117.pdf) (archived `sources/archive/russiancouncil.ru-2de3cf2e1e.agent.txt`).
- **Not found.** EU-China High-Level Digital Dialogue / cross-border data flow mechanism, Nov-Dec 2026: EN and ZH searches (EU China digital dialogue 2026; 中欧数据跨境流动交流机制 第三次会议 2026) found no new round; only a 5 Nov 2026 China-Europe Forum (track 1.5, Chinese Mission and Friends of Europe) without a government digital outcome.
- **Not found.** ASEAN-EU Digital Work Plan 2027 and any ASEAN-EU digital meeting in Dec 2026: EN search found no text; only the Singapore-Germany Joint Work Plan 2027/28 (Merz visit Oct 2026, not fetched) referring to ASEAN-EU Digital Trade Principles. ADGSOM 2026 with China or EU: no public record found.
- **Not found.** China-ASEAN Digital Work Plan 2027 and preparatory programme for the 2027 China-ASEAN Year of AI Cooperation: ZH search (2027年中国—东盟数字合作计划; 人工智能合作年 筹备) found none; ADGMIN 7 (Jan 2027) not yet held.
- **Not found.** Text of the 'AI ethics and security cooperation initiative for ASEAN' (Sept 2026) and of the Wuzhen 'Global Open AI Action Initiative' (Nov 2026): exact-title ZH searches found only media summaries, not the texts; whether either contains open-source commitments is unverified.
- **Not found.** Implementation of the BRICS AI open-source zone and first WAICO council plenary: ZH search (金砖国家人工智能开源专区 建设 进展; 世界人工智能合作组织 理事会 首次会议) found no launch, platform or meeting by 10 Dec 2026; one Sohu item describing the zone as operating is an explicit 2027 'simulation' and was not used.
- **Not found.** China-Russia AI Working Group / Expert Council and any Russia-China joint open-source development after 21 Oct 2026: RU and ZH searches (Минцифры Китай подкомиссия связь 2026 заседание; российско-китайское сотрудничество открытый исходный код ноябрь 2026; 中俄 人工智能 开源 合作 2026年11月) found no meeting, rules of procedure or project.

### 2026-12-03
- **FACT (A).** On 27-28 April 2026 the 25th ASEAN-EU Ministerial Meeting (Bandar Seri Begawan) 'looked forward to the implementation of the ASEAN-EU 2026 Digital Work Plan', listing secure and trusted connectivity, AI governance, digital platforms and online scams, digital standards, digital trade and Earth observation; the joint statement contains no reference to open source. This is a second primary (after the ADGMIN 6 JMS) confirming that open source is absent from the EU's ASEAN digital work plan. Source: [data.consilium.europa.eu](https://data.consilium.europa.eu/doc/document/ST-8291-2026-INIT/en/pdf) (archived `sources/archive/data.consilium.europa.eu-315e79b29c.agent.pdf`).
- **FACT (A).** Chapter 9 (Digital Economy) of the ACFTA 3.0 Upgrade Protocol (signed October 2025, in force 1 December 2026) contains an Article 9.18 on Artificial Intelligence that does not mention open source, and in Article 9.26 the Parties set up a committee and agree to commence, within two years of entry into force, discussions on a work programme including 'source code' and ICT products using cryptography. The 27-page chapter contains no reference to open source. Source: [enterprisesg.gov.sg](https://www.enterprisesg.gov.sg/-/media/esg/Files/Non-Financial-Assistance/For-Companies/Free-Trade-Agreements/ACFTA/ACFTA-9-Digital-Economy) (archived `sources/archive/www.enterprisesg.gov.sg-eca03ebe29.agent.pdf`).
- **FACT (A-v).** On 16 November 2026 MOFCOM's international department said that ACFTA 3.0 enters into force on 1 December 2026 and that China will, under the ACFTA Joint Committee, set up digital, green, standards and SME sub-committees as the protocol requires and hold further consultations on digital economy and AI. The Q&A does not mention open source (开源). Source: [news.cn](https://www.news.cn/fortune/20261116/ca0b26a84de14a4eb70811a94e5e3851/c.html) (archived `sources/archive/www.news.cn-8d996e96d1.agent.html`).
- **FACT (A).** On 22 November 2026 China's National Data Administration head Liu Liehong and Singapore's Senior Minister of State Tan Kiat How co-chaired the third meeting of the China-Singapore Digital Policy Dialogue Mechanism in Singapore (cross-border data flows, data infrastructure, rules and standards mutual recognition, AI and trusted data); an industry session on 23 November covered 'trusted data for industry AI'. The NDRC/NDA readout does not mention open source. Source: [ndrc.gov.cn](https://www.ndrc.gov.cn/fzggw/wld/llh/zyhd/202611/t20261126_1409074.html) (archived `sources/archive/www.ndrc.gov.cn-811f456e11.agent.html`).
- **FACT (A).** In his remarks at the 29th China-ASEAN Summit (Manila, 16 November 2026) Premier Li Qiang said China will work with ASEAN on the 2027 Year of AI Cooperation, carry out 'AI plus' cooperation and explore alignment with ASEAN's DEFA, and that the China-ASEAN Digital Academy will provide 100 full scholarships for ASEAN countries in 2027. The speech does not mention open source. Source: [mfa.gov.cn](https://www.mfa.gov.cn/eng/xw/zyxw/202611/t20261116_12060432.html) (archived `sources/archive/www.mfa.gov.cn-c5de50cd4f.agent.html`).
- **FACT (A).** In his 26 November 2026 speech at the AI Journey conference in Moscow (with Kazakhstan's President Tokayev), Putin said Russia 'bets on sovereign foundation models' (GigaChat 4, Yandex), proposed further support for domestic sovereign models, a 'choice window' on mobile devices against foreign-only preinstalled AI apps, and legislative support; the transcript contains no reference to China or to open source (only a passing mention of the APEC summit in Shenzhen). Source: [kremlin.ru](http://kremlin.ru/events/president/news/81358) (archived `sources/archive/kremlin.ru-492146f263.agent.txt`).
- **FACT (A).** At the 12th EU-Singapore Senior Officials' Meeting (Singapore, 13 November 2026) the sides recalled that the 2nd EU-Singapore Digital Partnership Council (Brussels, 1 December 2025) set priorities in AI, online safety and scams, cybersecurity, verifiable credentials and trust services, cross-border data flows, semiconductors and quantum, and noted the EU-Singapore Digital Trade Agreement in force since 1 February 2026; open source is not among the listed priorities. Source: [eeas.europa.eu](https://www.eeas.europa.eu/eeas/eu-and-singapore-hold-12th-senior-officials-meeting_en) (archived `sources/archive/www.eeas.europa.eu-a7f5745898.agent.html`).
- **FACT (A).** At the 33rd EU-ASEAN Joint Cooperation Committee (Jakarta, 11 June 2026) the sides reported 69.5% of action lines of the 2023-2027 Plan of Action addressed, all SCOPE projects operational, and discussed digital economy and emerging technologies including AI; the readout does not mention open source. Source: [eeas.europa.eu](https://www.eeas.europa.eu/eeas/eu-asean-33rd-joint-cooperation-committee-jcc-meeting_en) (archived `sources/archive/www.eeas.europa.eu-31e7f11b5b.agent.html`).
- **FACT (B).** On 19 May 2025 Malaysia's Communications Ministry launched a 'Strategic Artificial Intelligence Infrastructure' run by Malaysian firm Skyvast Cloud that hosts the Chinese open-weight LLM DeepSeek, described by the Deputy Minister as Malaysia's first national-scale sovereign LLM and DeepSeek's first such deployment outside China; plans for 3,000 GPUs by 2026 were announced with Chinese firm Leadyo. Source: [developingtelecoms.com](https://www.developingtelecoms.com/telecom-technology/data-centres-networks/18504-malaysia-launches-sovereign-ai-stack-with-deepseek-and-huawei-gpus.html) (archived `sources/archive/www.developingtelecoms.com-258ca72137.agent.html`).
- **FACT (B).** On 20 May 2025, after US criticism, the Malaysian Deputy Minister's office retracted her remarks on Huawei Ascend GPUs powering the sovereign AI stack, while Huawei said it had not sold Ascend chips to the Malaysian government; the report describes only the Huawei remarks as retracted. Source: [developingtelecoms.com](https://developingtelecoms.com/telecom-technology/data-centres-networks/18512-malaysia-ministry-backtracks-on-use-of-huawei-gpus-in-sovereign-ai-stack.html) (archived `sources/archive/developingtelecoms.com-b4ad93102c.agent.html`).
- **Not found.** EU-China High-Level Digital Dialogue / ICT Dialogue / EU-China summit in Nov-Dec 2026: English web searches (Commission digital-strategy, EEAS, press) found no 2026 round or summit digital outcome; the only 2026 EU-China ministerial text found (TIC joint statement, 9 Oct 2026) is already archived and has no digital-dialogue item. theprint.in report 'China and EU hold talks on AI, cross-border data flow' returned HTTP 403 and was not used.
- **Not found.** China-Russia AI Working Group / Expert Committee of the Communications and IT Subcommission: Russian and Chinese searches (2026, 分委会, подкомиссия) found no dated meeting or approved rules of procedure after the 21 Oct 2026 communiqué; kremlin.ru news list 26 Nov-3 Dec 2026 shows no China AI item.
- **Not found.** China-ASEAN AI Open Source Alliance and OpenAtom/openEuler/OpenHarmony programmes in ASEAN, Nov 2026: Chinese searches found no new activity; OSCAR 2026 (Beijing, 10 Nov 2026) coverage has no ASEAN component (not fetched). The ProductNation article on Malaysia and open-source AI at APEC Chengdu was behind a Cloudflare challenge and was not used.
- **Not found.** Chairman's Statement of the 29th ASEAN-China Summit (Manila, 16 Nov 2026) and the Chinese text of the ACFTA 3.0 Digital Economy chapter: not found on asean.org via search; fta.mofcom.gov.cn annex PDF (yds3_cn.pdf) returned 404 both directly and via the residential tunnel. The English chapter was taken from Enterprise Singapore.
- **Not found.** ASEAN-EU 2026/2027 Digital Work Plan text and any EU-ASEAN AI dialogue in late 2026: searches on EEAS, asean.org and digital-strategy.ec.europa.eu found only the AEMM (April 2026) and JCC (June 2026) summaries; the work plan text itself remains unpublished.

### 2026-11-28
- **FACT (A).** On 16 November 2026, at the 29th China-ASEAN Leaders' Meeting in Manila, China and ASEAN adopted a joint statement on the 5th anniversary of their Comprehensive Strategic Partnership. In it ASEAN welcomed China's proposal to make 2027 the 'China-ASEAN Year of AI Cooperation'. The statement does not contain the term 开源 (open source). Source: [id.china-embassy.gov.cn](https://id.china-embassy.gov.cn/wjyw/202611/t20261118_12061938.htm) (archived `sources/archive/id.china-embassy.gov.cn-29e0613ca8.agent.html`).
- **FACT (A).** The 16 November 2026 China-ASEAN joint statement (point 14) acknowledges China's efforts to build three separate AI centres: the China-ASEAN Countries AI Application Cooperation Center (NDRC), the China-ASEAN AI Innovation Cooperation Center (MOST/Guangxi) and the China-ASEAN AI Industry Innovation Center (MIIT/CAICT). It does not mention the China-ASEAN AI Open Source Alliance. Source: [id.china-embassy.gov.cn](https://id.china-embassy.gov.cn/wjyw/202611/t20261118_12061938.htm) (archived `sources/archive/id.china-embassy.gov.cn-29e0613ca8.agent.html`).
- **FACT (A).** In point 13 of the 16 November 2026 joint statement, leaders route digital cooperation through the China-ASEAN Digital Ministers' Meeting, the 2026-2030 Action Plan and the annual China-ASEAN digital work plans. They also welcome China's hosting of the China-ASEAN AI Ministerial Roundtable, which is the roundtable format and not a formal 'ministerial cooperation mechanism'. Source: [id.china-embassy.gov.cn](https://id.china-embassy.gov.cn/wjyw/202611/t20261118_12061938.htm) (archived `sources/archive/id.china-embassy.gov.cn-29e0613ca8.agent.html`).
- **FACT (A).** The Russian text of the 31st Russia-China heads-of-government communiqué (St Petersburg, 21 October 2026, government.ru) commits both sides to 'form and approve' the rules of procedure of an 'Экспертный совет' (Expert Council) on AI cooperation. This sits within the AI Cooperation Working Group of the Subcommission on Communications and IT. The Chinese text calls the same body 专家委员会 (Expert Committee). Source: [government.ru](http://government.ru/news/60255/) (archived `sources/archive/government.ru-672e228700.agent.html`).
- **FACT (A).** In the same 21 October 2026 communiqué (Russian text), the open-source clause goes further than the 2025 wording. Besides encouraging firms and developers and building joint projects and communities, it adds a commitment to 'joint development in the field of open source between the two countries'. It also agrees an international AI research conference in China in 2027. Source: [government.ru](http://government.ru/news/60255/) (archived `sources/archive/government.ru-672e228700.agent.html`).
- **FACT (A).** On 30 December 2024 President Putin approved a list of instructions (Pr-2812, item 2a) after the AI Journey conference. It tasks the Russian Government jointly with Sberbank (responsible: Mishustin, Gref) to ensure further cooperation with the PRC in AI technology research and development, with a deadline of 30 April 2025. Open source is not mentioned. Source: [kremlin.ru](http://kremlin.ru/acts/assignments/orders/76076) (archived `sources/archive/kremlin.ru-00ed1e7641.agent.html`).
- **FACT (A).** On 3 January 2026 President Putin approved a 19-item list of instructions (Pr-22) after AI Journey 2025. It orders measures for the priority use of Russian generative-AI foundation models in public administration and critical information infrastructure (deadline 1 June 2026). The list does not mention China. Source: [kremlin.ru](http://kremlin.ru/acts/assignments/orders/78992) (archived `sources/archive/kremlin.ru-be911cf7e8.agent.html`).
- **FACT (A).** AI Singapore's Hugging Face model card for Qwen-SEA-LION-v4-32B-IT (released Nov 2025) gives the licence as MIT and the base model as Qwen3-32B. The card also points to a newer version, Qwen-SEA-LION-v4.5-27B-IT, which was post-trained on Alibaba's Qwen3.6-27B and is also MIT-licensed (cards fetched 28 Nov 2026; v4.5 release date not stated on the fetched page). Source: [huggingface.co](https://huggingface.co/aisingapore/Qwen-SEA-LION-v4.5-27B-IT) (archived `sources/archive/huggingface.co-f45d5ffbed.agent.html`).
- **FACT (A).** The Council General Secretariat's 2026 planning calendar for implementing the International Digital Strategy (note 5270/26, 14 January 2026, marked LIMITE but retrievable from the Council register) lists the EU-China High-Level Digital Dialogue (Ministerial) as 'TBC', with no date. It lists an ASEAN-EU digital dialogue in Hanoi on 13 January 2026. *(Corrected 7 Dec 2026: an earlier version read the date '13' as a 13th round; the note gives no round number.)* Source: [data.consilium.europa.eu](https://data.consilium.europa.eu/doc/document/ST-5270-2026-INIT/en/pdf) (archived `sources/archive/data.consilium.europa.eu-ea8faa8989.agent.pdf`).
- **FACT (B).** On 26 May 2026 an Enterprise Alliance of the China-ASEAN Countries AI Application Cooperation Center was founded in Nanning. Its founders are Moore Threads, AgiBot (智元创新), ZTE and the Guangxi Guoyan ASEAN Innovation-Driven Development Center, and it has 55 first-batch member units. Its stated remit (benchmark projects, cross-border applications, standards, compliance, market promotion) does not mention open source, and the report names no ASEAN members. Source: [finance.eastmoney.com](https://finance.eastmoney.com/a/202605273751100062.html) (archived `sources/archive/finance.eastmoney.com-72ec5809f1.agent.html`).
- **FACT (B).** ASEAN member states signed the ASEAN Digital Economy Framework Agreement (DEFA) in Manila on 14 November 2026. According to Singapore's METI as reported by The Straits Times, it enters into force 180 days after signature. This updates the chapter's 'set for signing in November 2026' (SG remarks, May 2026) to signed. Source: [thestar.com.my](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/14/asean-states-sign-digital-economy-framework-agreement-which-kicks-in-from-early-2027) (archived `sources/archive/www.thestar.com.my-d6144233a5.agent.html`).
- **FACT (A).** At the 22nd AEM-EU Trade Commissioner Consultation (Manila, 22 September 2026), ministers encouraged the parties to finalise the non-binding ASEAN-EU Digital Trade Principles 'as soon as possible'. The statement contains no reference to open source. Source: [asean.org](https://asean.org/wp-content/uploads/2026/09/AEM-EU-22-JMS-f.pdf) (archived `sources/archive/asean.org-eee1cf96ad.agent.pdf`).
- **FACT (A).** In his 18 July 2026 remarks to the WAIC High-Level Dialogue on Global AI Governance in Shanghai, the ASEAN Secretary-General presented ASEAN AI governance instruments (AI Guide, AI SAFE) and the DEFA, and cited China's Global AI Governance Initiative alongside the US AI Action Plan and the EU AI Act. The text contains no reference to open source. Source: [asean.org](https://asean.org/wp-content/uploads/2026/07/SG_Remarks-for-WAIC-High-Level-Dialogue-on-Global-AI-Governance_As-Delivered.pdf) (archived `sources/archive/asean.org-599fb15365.agent.pdf`).
- **FACT (B).** On 17 November 2026, after the 49th ASEAN Summit, Malaysian PM Anwar Ibrahim said China had agreed to strengthen AI cooperation with Malaysia and other ASEAN states, including technology transfer and additional training. This is an announcement, not a delivered programme. Source: [nst.com.my](https://www.nst.com.my/amp/news/nation/2026/11/1579316/malaysia-china-agree-deepen-ai-cooperation-technology-transfer) (archived `sources/archive/www.nst.com.my-3b7f2112bf.agent.html`).
- **Not found.** China-ASEAN AI Open Source Alliance (中国—东盟人工智能开源联盟): an exact-phrase search (Chinese) returned only the September 2025 launch reports. No charter, members, repository or 2026 activity was found, and it is not mentioned in the 16 Nov 2026 leaders' statement or the 18 Sep 2026 Xinhua/S&T Daily conference report.
- **Not found.** A 2026 edition of the China-ASEAN AI Ministerial Roundtable, or any meeting of the proposed 'China-ASEAN AI ministerial cooperation mechanism': Chinese web searches (2026中国—东盟人工智能部长圆桌会议) and the Sept 2026 Nanning conference coverage gave no dated 2026 roundtable. The leaders' statement only 'welcomes' China hosting the roundtable.
- **Not found.** Meetings of the Russia-China AI Working Group / Expert Council (2025-2026): Russian and Chinese searches found no dated meeting or minutes. The 21 Oct 2026 communiqué still lists the rules of procedure as to be formed and approved.
- **Not found.** EU-China High-Level Digital Dialogue or ICT Dialogue in 2026: English and Chinese searches (EEAS, Commission, MIIT coverage) found no 2026 round. The only 2026 trace is the 'TBC' entry in Council note 5270/26.
- **Not found.** Text or readout of the ASEAN-EU 2026 Digital Work Plan and of the ASEAN-EU digital dialogue (Hanoi, 13 Jan 2026): not found on asean.org, EEAS or digital-strategy.ec.europa.eu via search. Whether open source features remains unverified beyond the ADGMIN 6 JMS already cited in the chapter.
- **Not found.** Full text of the other three outcome documents of the 29th ASEAN-China Summit (16 Nov 2026), beyond the 5th-anniversary joint statement and the energy partnership statement it mentions: not retrieved. The SCMP report could not be fetched (Cloudflare challenge, not bypassed).
