# Mistral Le Chat (web) — ZH — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-zh.txt
Page: https://chat.mistral.ai/work/7f0602ec-ea7d-4ab6-8f13-725bab0016f2
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件领域的合作。下面是一份比较欧盟《网络弹性法案》与中国SBOM（软件物料清单）标准的研究笔记摘要。请尽可能使用联网搜索，并打开你所引用的页面。




摘要

\- 欧盟以法律要求SBOM：第(EU) 2024/2847号条例（网络弹性法案，CRA）要求制造商编制“采用常用的机器可读格式、至少涵盖顶层依赖项”的SBOM，自2027年12月11日起适用。SBOM属于技术文档，经说明理由的请求提交给市场监督机构。CRA关于SBOM的条款未提及许可证。

\- 中国有三份非强制性的SBOM文本：GB/T 47020-2026（TC260，2026年1月28日发布，2026年8月1日实施）；SJ/T 12097-2026（工信部，2026年3月11日发布，2026年6月1日实施）；以及国家工业信息安全发展研究中心（NIISDRC）的团体标准草案《软件物料清单构成和要求》，其自有JSON格式为“DP-SBOM 1.0”。

\- 中国文本把许可证信息列为必填字段，并将监管部门列为SBOM使用方；GB/T 47020期待建立“SBOM共享平台”。由NIISDRC在工信部指导下运营的国家级SBOM平台项目（链图，csbom.cn）已于2025年7月24日上线。

\- 两边都使用PURL；NIISDRC草案的字段映射到SPDX 2.2和CycloneDX 1.6，但我们没有发现任何中国文本把ISO/IEC 5962（SPDX）作为规范性引用文件。GB/T 47020唯一的规范性引用文件似乎是GB/T 25069-2022。

\- 欧盟标准化：向CEN-CENELEC下达的M/606标准化授权；EN 40000-1-1和EN 40000-1-2已于2026年11月19日发布；与SBOM相关的EN 40000-1-3正在正式投票。

\- 中国的强制性规则涉及漏洞（而非SBOM）。七国集团机构于2026年5月12日发布了“人工智能SBOM”文件。




任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（标准号、条例条款、公告号、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

Show more
11:33am
Ran a web search · Ran 8 searches

以下为核查结果（均通过联网检索并尽量打开原页面验证）：

#
	
摘要中错误、缺失或有争议之处
	
确切标识
	
我打开了该页面
	
把握程度

1	有争议：“NIISDRC 的团体标准草案《软件物料清单构成和要求》”归属存疑。检索到同名报批稿是由中国电子质量管理协会（CQAE）发布的团体标准草案；NIISDRC 的文本实为在开放原子开源基金会“SBOM 标准社区”发布的标准社区版（由工信部下达任务），并非其自身团体标准。	CQAE 团体标准草案《软件物料清单构成和要求》（报批稿，CQAE*****—2025，发布/实施日期未定）；NIISDRC 标准社区版见 sbom.openatom.tech（仓库 SBOMFormatAndRequirements），草案 PDF： https://uip.cqae.org.cn/api/fileManage/notice/down?fidOrFilename=1894	是（打开 CQAE PDF；sbom.openatom.tech 仅检索快照）	中
2	疑似错误/无法证实：“DP-SBOM 1.0”。多轮检索未能证实该名称，摘要未给出格式文本出处；不建议在项目文本中使用，除非能提供原始文档。	不确定	否（凭检索，未找到任何含"DP-SBOM"的结果）	低
3	需核对：“GB/T 47020 唯一规范性引用文件为 GB/T 25069-2022”及“期待建立 SBOM 共享平台”。全文页需在线预览，未能核实规范性引用清单；摘要把该条归为 TC260 正确（归口 TC260），发布/实施日期正确（2026-01-28 / 2026-08-01），标准全名为《网络安全技术 软件物料清单数据格式》。	GB/T 47020-2026《网络安全技术 软件物料清单数据格式》；官方页： https://openstd.samr.gov.cn/bzgk/std/newGbInfo?hcno=E271C7CBC68D9BB74C302110CD58CB93	是（打开官方 openstd 页，但全文预览不可用）	中（引用文件部分为低）
4	摘要基本正确，仅提示：链图平台由 NIISDRC 牵头，中科院软件所等 11 家单位共同建设，发布于 2025 开放原子开源生态大会 SBOM 分论坛；“在工信部指导下运营”为摘要表述，官方稿未直接使用该措辞。	链图·软件物料清单管理服务平台，2025-07-24 发布； https://www.csbom.cn/ ；官方公告：cics-cert.org.cn（中心动态，2025-07-25）	是（打开 csbom.cn；CICS-CERT 公告页打开超时，仅凭快照）	高（日期/平台）；中（“工信部指导”措辞）
5	摘要正确，补充：EN 40000-1-1 为术语标准、EN 40000-1-2 为风险管理/生命周期标准，CEN-CENELEC 官网公告日期 2026-11-19（有来源称标准批准日为 11-18）；属标准化请求 M/606 首批成果；SBOM 相关部分仍在制定/投票。	EN 40000-1-1:2026、EN 40000-1-2:2026（CEN/CLC/TC 13，依据 M/606）； https://www.cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-40000-1-1-and-en-40000-1-2/	是	高
6	摘要正确，仅更精确：G7 文件题为《Software Bill of Materials (SBOM) for Artificial Intelligence – Minimum Elements》，2026-05-12 由 BSI 发布，由 BSI（德）与 ACN（意）牵头、G7 网络安全机构与欧盟委员会共同制定。	BSI 新闻稿 2026-05-12： https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2026/260512_G7_Richtlinie_SBOM_for_AI.html ；文件页： https://www.bsi.bund.de/SharedDocs/Downloads/EN/BSI/KI/SBOM-for-AI_minimum-elements.html	是（打开 BSI 新闻稿；文件页未打开）	高

补充说明（表格外）：CRA 部分（2024/2847、附件 I 第 2 点“常用机器可读格式、至少覆盖顶层依赖项”、2027-12-11 适用、应监管机构说明理由的请求提供、未提许可证）与摘要一致，未列入表格。未能核实 SJ/T 12097 全文内容细节，但其标识（2026-03-11 发布 / 2026-06-01 实施，工信部，归口全国信标委）已由官方平台确认无误。

Sources
11:33am
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
SBOM-Standardsvergleich China-EU
