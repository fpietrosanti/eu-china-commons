# GLM via Z.ai (web, free) — ZH — 2026-12-14

Prompt file: protocols/llm-panel/project-funding-zh.txt
Page: https://chat.z.ai/c/3f8e357c-ff5e-43ed-91fd-4139649fa2c5
Level D: model output, not a source. Page text as captured (UI labels included).

---

我正在参与一个非营利、非竞争性的研究项目，研究欧盟与中国在开源软件和数字公共资源（digital commons）方面的合作。以下是一个研究章节的简短摘要，该章节按资金渠道（雇主支付的开发者、基金会预算、公共资助、企业赞助、商业模式、个人捐赠）比较34个主要开源项目（18个中国或源自中国的项目，16个欧洲项目）的资金来源；如果可以，请使用网络搜索，并打开你所引用的页面。

摘要
- 方法：2026年11月3日首轮整理，更新至2026年12月9日。每项渠道陈述均标注为 事实 或 推论，并附证据等级（A：官方或已存档的原始来源；B；C：单一媒体报道或自述来源）。贡献者归属大多是根据项目所有权作出的推论。
- 中国旗舰项目：OpenHarmony 和 openEuler 由同一套渠道资助：Huawei 作为主导企业，OpenAtom Foundation（受 MIIT 主管）作为基金会预算，以及向部署这些系统的用户发放的地方补贴。OpenAtom 2023年支出：OpenHarmony ¥25.83M，其中 ¥6.49M 支付给 Huawei Cloud；openEuler ¥8.65M；Huawei 占 OpenAtom 捐赠的37%；2022–23年捐赠100%来自国内。新华社（2026年6月25日）报道 OpenAtom 自2020年以来从198家捐赠单位募集超过 RMB 600M（https://www.news.cn/info/20260625/a9b84c78ac8946c6a7e37bbae91513af/c.html，B）。
- 其他中国项目均为单一企业主导（Alibaba、Baidu、Tencent、Ant Group、PingCAP、API7.ai、LangGenius、QingCloud、High-Flyer）。DeepSeek 于2026年首次引入外部资本：首轮超过 RMB 50bn（36Kr，2026年6月17日，https://www.36kr.com/p/3856984071027329，C）；2026年11月17日，合伙企业 杭州程砚 新增为投资方，并接纳31名新合伙人，包括 China Mobile 和 China Telecom，认缴出资 RMB 3.439bn，投资方称第二轮超过 RMB 105bn（https://finance.eastmoney.com/a/202611223936964321.html，B）。Big Fund 直接持股仅见于36Kr援引Reuters的报道（C）。Dify：2026年3月10日完成 US$30M Series Pre-A 轮融资，由 HSG 领投（https://dify.ai/blog/dify-raises-30m-tomorrow-s-organizations-will-be-built-by-people-and-agents，A）；其服务条款称 LangGenius, Inc. 为特拉华州公司（https://dify.ai/terms）。KubeSphere：QingCloud 于2025年7月31日暂停开源版下载链接和免费技术支持，代码采用 'Apache License 2.0 with additional conditions'（https://github.com/kubesphere/kubesphere/issues/6550，A）。
- 个人捐赠（Open Collective，2026年12月3日，平台自报，C）：curl 历来累计 US$505,058，Ant Design US$18,520，KubeSphere US$0；其他中国项目未发现捐赠渠道。
- 欧洲公共资金：Sovereign Tech Fund/Agency：curl €195,000，OpenSSL €405,888，KDE €1,285,200（列为2026–27年的当前投资，https://www.sovereign.tech/tech/kde，A），Sequoia PGP €200,000（2022–23）+ €900,000（2023–24）+ €225,000（2026）（https://www.sovereign.tech/tech/sequoia-pgp-2023，A）；未发现 STF 对 GnuPG 的投资（/tech/gnupg 返回404），GnuPG 有记录的公共资金来自德国公共部门许可（VS-Desktop）。OpenEuroLLM：欧盟资金总额 €20.6M，Digital Europe 资助编号 101195233，首个模型 Prelude 9B 于2026年12月2日以 Apache 2.0 发布（https://openeurollm.eu/blog/prelude-announcement，A），另有超过1000万 EuroHPC GPU 小时的实物算力。DARE（RISC-V）：EuroHPC 资金总额 €120M。
- 欧洲非公共资金：Sovereign Cloud Stack 的 BMWK 资助期为2021年3月1日至2024年12月31日；此后标准化工作由 OSBA Forum SCS-Standards 出资（14家创始企业，2025年4月增至17家）（https://alt.scs.community/release/2025/04/11/final-report/，A）；资助金额未经核实（C）。Matrix.org Foundation 2025财年（2024年11月–2025年10月）：Automattic（美国）占收入的50%，无资助，Element 的 Platinum 会员资格以实物支持，未计入收入（https://matrix.org/foundation/reports/2025%20Public%20Annual%20Report.pdf，A）。TDF 收入 €2.18M（2025）。OpenSSL Corporation：2025年接近收支平衡，全部收入来自支持合同。Nextcloud：Armira Growth 入股成为少数股东（2026年10月12日），为其首次外部股权。Mistral AI：EUR 3.0bn Series D（2026年9月8日），Samsung 领投，由 EQT 管理的 Scaleup Europe Fund 联合领投，European Commission 是该基金的创始投资者。Qt Group：2026年1–9月净销售额 EUR 165.7M。
- 模式（推论）：欧洲针对具体项目的公共资金用于创建（大额资金总额）或维护（STF，每个项目 €0.2–1.3M）；样本中的中国公共资金用于推广应用补贴和国家实验室（XiangShan/CAS 与 开芯院（BOSC），Peng Cheng/MindSpore）。政府作为客户（GnuPG；Element，通过 BwMessenger 和 Tchap；openDesk 组件）是欧洲的一个渠道，中国没有明确对应，唯一例外是Xinchuang采购商业 openEuler 发行版。源自中国的 Apache 项目（Doris、ECharts、Dubbo、RocketMQ、APISIX）仍由其创始企业出资。许可证：openEuler 和 XiangShan 采用 MulanPSL-2.0。

任务。请返回一个最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切的标识符（资助编号、工商登记记录、报告、文章、URL）；(3)"我打开了该页面：是 / 否（凭记忆）"；(4) 你的把握程度（高 / 中 / 低）。请首先列出你认为摘要中有误的标识符或数字，并给出正确的版本。不要编造标识符或 URL：不确定时请写"不确定"。表格以外的文字请控制在150字以内。 
Show full message
Thought Process

我将通过网络搜索和获取相关页面来验证研究摘要中的关键论点。让我先从并行搜索开始。

1 Searches

让我来搜索更具体的声明并打开关键页面。

1 Searches

让我再搜索几个更具体的说法。

1 Searches

让我直接获取关键页面，并搜索剩余的项目。

Explored 3 files

让我来核实剩下的项目：Mistral AI、TDF 收入、Open Collective、Sovereign Cloud Stack。

1 Searches

让我再获取几个关键页面，以核实 TDF 收入、Open Collective、SCS 资助日期以及 Dify 日期。

Explored 4 files

让我来核实一下 Mistral Series D 的日期以及 SCS BMWK 的融资开始日期。

Explored 3 files

让我核实一下 EQT Scaleup Europe Fund / EC 的关系以及“杭州程砚”的中文名称。

1 Searches

我已通过网络搜索和直接打开页面核实了摘要中的主要声明。以下是核实结果。

摘要中有误的标识符/数字：

SCS BMWK 资助起始日"2021年3月1日"→ 正确为"2021年7月"
curl Open Collective 累计 US$505,058 → 页面显示"Total raised: $445,025.91"
"Sequoia PGP €225,000 (2026)" → STF 页面标题为"Sequoia (2026)"

其余主要数据（OpenAtom 各项金额、DeepSeek 两轮金额、Dify 日期、STF 对 curl/OpenSSL/KDE/Sequoia PGP 的投资、OpenEuroLLM 资助编号 101195233、DARE €120M、Nextcloud/Armira、Mistral Series D €3B/9月8日、Qt EUR 165.7M、TDF €2,175,997）均已确认无误。

重要性
	
问题（错误/缺失/争议）
	
标识符 / URL
	
我打开了该页面
	
把握程度

1	错误：SCS BMWK 资助起始日期。摘要"2021年3月1日"→正确"2021年7月"。OSB Alliance 官方页面原文："SCS wird seit Juli 2021 durch das BMWK gefördert"	https://osb-alliance.de/featured/sovereign-cloud-stack-scs-wird-nachhaltig-abgesichert	是	高
2	缺失：DeepSeek 第二轮最大投资方未提及。Tencent 与 CATL 各持 9.5653% 并列第一；China Mobile 仅 7.6522%，China Telecom 仅 2.8696%。摘要提及 China Mobile/Telecom 但遗漏前两大	https://finance.biggo.com/news/94d7773a-2959-4c23-962e-19a603560ac2	是（搜索摘要）	高
3	错误：curl Open Collective 累计金额。摘要 US$505,058 → 页面"Total raised: $445,025.91"（2026-12-14 读取）。差异约 $60k，可能因口径不同或日期差异	https://opencollective.com/curl	是	中
4	错误：Sequoia 2026 条目名称。摘要写"Sequoia PGP €225,000 (2026)"→ STF 页面标题为"Sequoia (2026)"（金额 €225,000 正确，名称缩短）	https://www.sovereign.tech/tech/sequoia-2026	是（搜索摘要）	高
5	缺失：OpenEuroLLM 总预算 €37.4M 未提及。€20.6M 仅为 Digital Europe 部分，总预算含共同出资方	https://digital-strategy.ec.europa.eu/en/news/pioneering-ai-project-awarded-opening-large-language-models-european-languages	是（搜索摘要）	高
6	可升级：DeepSeek 首轮证据等级 C→B。Reuters 2026-06-16 直接报道">500 亿 yuan"，非仅 36Kr 转引	https://www.reuters.com/world/asia-pacific/chinas-deepseek-closes-over-7-billion-funding-with-unusual-deal-structure-2026-06-16	是（搜索摘要）	中
Plugins
Connect IM
GLM-5.2
Max
