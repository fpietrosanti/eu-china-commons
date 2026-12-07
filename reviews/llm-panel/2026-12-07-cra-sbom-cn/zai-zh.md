# GLM via Z.ai (web, free) — ZH — 2026-12-07

Prompt file: protocols/llm-panel/cra-sbom-cn-zh.txt
Page: https://chat.z.ai/c/630a5551-5043-4a6a-8bdd-d876744e5d79
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件领域的合作。下面是一份比较欧盟《网络弹性法案》与中国SBOM（软件物料清单）标准的研究笔记摘要。请尽可能使用联网搜索，并打开你所引用的页面。

摘要
- 欧盟以法律要求SBOM：第(EU) 2024/2847号条例（网络弹性法案，CRA）要求制造商编制“采用常用的机器可读格式、至少涵盖顶层依赖项”的SBOM，自2027年12月11日起适用。SBOM属于技术文档，经说明理由的请求提交给市场监督机构。CRA关于SBOM的条款未提及许可证。
- 中国有三份非强制性的SBOM文本：GB/T 47020-2026（TC260，2026年1月28日发布，2026年8月1日实施）；SJ/T 12097-2026（工信部，2026年3月11日发布，2026年6月1日实施）；以及国家工业信息安全发展研究中心（NIISDRC）的团体标准草案《软件物料清单构成和要求》，其自有JSON格式为“DP-SBOM 1.0”。
- 中国文本把许可证信息列为必填字段，并将监管部门列为SBOM使用方；GB/T 47020期待建立“SBOM共享平台”。由NIISDRC在工信部指导下运营的国家级SBOM平台项目（链图，csbom.cn）已于2025年7月24日上线。
- 两边都使用PURL；NIISDRC草案的字段映射到SPDX 2.2和CycloneDX 1.6，但我们没有发现任何中国文本把ISO/IEC 5962（SPDX）作为规范性引用文件。GB/T 47020唯一的规范性引用文件似乎是GB/T 25069-2022。
- 欧盟标准化：向CEN-CENELEC下达的M/606标准化授权；EN 40000-1-1和EN 40000-1-2已于2026年11月19日发布；与SBOM相关的EN 40000-1-3正在正式投票。
- 中国的强制性规则涉及漏洞（而非SBOM）。七国集团机构于2026年5月12日发布了“人工智能SBOM”文件。

任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（标准号、条例条款、公告号、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。 
Show full message
Thought Process

我将通过网络搜索系统地核查这些主张。让我先对最关键的事实进行并行搜索。

1 Searches

已确认欧盟方面的部分细节。现在我来核查关于中国标准和 NIISDRC 平台的具体主张。

1 Searches

太棒了，已找到非常重要的发现。NIISDRC 团体标准的格式似乎是“BOM-SW” (T/CQAE 19004-2025)，而不是“DP-SBOM 1.0”。现在我来核实一下剩余的结论：欧盟 EN 40000 系列、M/606、G7 AI SBOM 以及 SJ/T 12097-2026。

1 Searches

现在让我搜索剩余的内容：G7 AI SBOM、SJ/T 12097-2026，以及关于 ISO/IEC 5962 SPDX 是否在中国标准中被引用的说法。

1 Searches

让我来核实有关 GB/T 47020 内容的剩余声明（许可证必填、监管部门作为用户、PURL、ISO/IEC 5962 参考文件）以及关于“DP-SBOM 1.0”的具体主张。

1 Searches

已用WebSearch联网核查（内容来自搜索返回的页面摘要，未单独WebFetch二次抓取，故"打开"一列标"是（搜索摘要）"）。按重要性排序：

#
	
(1) 摘要中错误、缺失或有争议之处
	
(2) 确切标识（标准号、条例条款、公告号、网址）
	
(3) 我打开了该页面
	
(4) 把握程度

1	摘要未给出该团体标准号，且称其为"NIISDRC的团体标准草案"不准确：该标准已发布（非草案）；发布单位是中国电子质量管理协会（CQAE），NIISDRC是"牵头制定单位"而非发布方。2025年12月已开展首批符合性测评（悬镜安全、酷德啄木鸟等通过）。	T/CQAE 19004-2025《软件物料清单构成和要求》；发布单位：中国电子质量管理协会；牵头制定：国家工业信息安全发展研究中心；DP-SBOM格式见附录A（规范性）；报批公示网址：https://www.cqae.org.cn/details/1210	是（搜索摘要）	高
2	摘要称"GB/T 47020期待建立'SBOM共享平台'"——把标准与平台混为一谈。GB/T 47020-2026适用范围是"指导软件供应链相关方之间进行软件物料清单信息的生成、共享和使用"，未要求建立平台。链图·SBOM管理服务平台（csbom.cn）是NIISDRC依托"开源社区SBOM平台"国家专项、于2025-07-24在2025开放原子开源生态大会SBOM分论坛发布的独立项目，非GB/T 47020产物。	①GB/T 47020-2026《网络安全技术 软件物料清单数据格式》，TC260归口，国家市场监督管理总局/国家标准化管理委员会2026-01-28发布、2026-08-01实施；网址：https://std.samr.gov.cn/gb/search/gbDetailed?id=SGhAl4vKskI ②链图·SBOM管理服务平台 https://www.csbom.cn （NIISDRC牵头11家单位，2025-07-24发布）；发布新闻：https://cics-cert.org.cn/web_root/webpage/articlecontent_101001_1948564423723454466.html	是（搜索摘要）	高
3	摘要称"与SBOM相关的EN 40000-1-3正在正式投票"——两处不精确：①EN 40000-1-3是漏洞处理（vulnerability handling）标准，并非专门SBOM标准；CRA的SBOM法律依据是Annex I Part II point 1，与EN 40000-1-3不是同一文件。②截至2026-12-07，CEN-CENELEC仍未宣布其批准/交付，状态仍为FprEN（最终草案，正式投票阶段），且已错过2026-11-30交付期限（依据Implementing Decision C(2026) 7861 final）。	FprEN 40000-1-3 'Cybersecurity requirements for products with digital elements – Vulnerability handling'（CEN-CLC/JTC 13/WG 9，仍在正式投票，未批准）；CRA SBOM法律依据：Regulation (EU) 2024/2847, Annex I, Part II, point 1；M/606：Commission Implementing Decision C(2025) 618 final；EN 40000-1-1、EN 40000-1-2已于2026-11-19由CEN-CENELEC发布；网址：https://cencenelec.eu/news-events/news/2026/en-in-the-spotlight/2026-11-19-cra-standards-en-40000-1-1-and-en-40000-1-2	是（搜索摘要）	高
4	摘要称NIISDRC草案"字段映射到SPDX 2.2和CycloneDX 1.6"，并称其格式为"DP-SBOM 1.0"。T/CQAE 19004-2025附录A（规范性）确有"DP-SBOM格式参考"、附录B（资料性）确有"DP-SBOM与SPDX、CycloneDX的对比"，但已公开的报批稿目录及搜索可见材料未显式标注版本号"1.0""2.2""1.6"。SPDX 2.2已较旧（现行SPDX 3.x）；CycloneDX 1.6为当前主流版本。	T/CQAE 19004-2025 附录A（规范性）"DP-SBOM格式参考"；附录B（资料性）"DP-SBOM与SPDX、CycloneDX的对比"；具体版本号"DP-SBOM 1.0""SPDX 2.2""CycloneDX 1.6"——不确定（公开报批稿目录中未见）；报批稿网址：https://max.book118.com/html/2025/0520/5344200024012210.shtm	是（搜索摘要，仅见目录，未见附录正文）	中
5	摘要给出SJ/T 12097-2026的发布/实施日期与"工信部"主管，但缺公告号与归口委员会，且未点明归口单位非TC260。	SJ/T 12097-2026《信息技术 软件物料清单数据格式规范》；发布：工业和信息化部公告2026年第3号；备案号107733-2026；主管部门：工业和信息化部；归口：全国信息技术标准化技术委员会（非TC260）；发布2026-03-11、实施2026-06-01；网址：https://std.samr.gov.cn/hb/search/stdHBDetailed?id=594CC6BA568A739BE06397BE0A0A82A6	是（搜索摘要）	高
6	摘要称"两边都使用PURL"——对中国文本准确（T/CQAE 19004-2025把PURL列为基本数据字段的唯一标识符）。但对欧盟侧不精确：CRA条例本身（Annex I Part II point 1）只要求"常用的、机器可读的格式"，并未提及PURL；PURL是SPDX/CycloneDX规范及BSI TR-03183-2、CISA Minimum Elements等实践层面的要求，非CRA法律文本要求。	Regulation (EU) 2024/2847, Annex I, Part II, point 1（原文仅"a software bill of materials in a commonly used and machine-readable format covering at least the top-level dependencies"，未提及PURL）；PURL实践来源：BSI TR-03183-2、CISA 2026 Minimum Elements、SPDX/CycloneDX规范	是（搜索摘要）	高

其余事实核查基本准确：CRA Annex I Part II point 1、2027-12-11适用、Annex VII point 8 reasoned request、CRA SBOM条款未提许可证、GB/T 47020唯一规范性引用为GB/T 25069-2022、未规范性引用ISO/IEC 5962、csbom.cn 2025-07-24上线、G7 AI SBOM 2026-05-12发布、三份中国文本均非强制性。

Plugins
Connect IM
GLM-5.2
Max
