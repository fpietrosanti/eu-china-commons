# Gemini (web) — ZH — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-zh.txt
Page: https://gemini.google.com/app/4279e47d803ba537
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源（digital commons）领域的合作。下面是一份研究笔记的摘要，内容是欧洲开发者向中国主导和美国主导的开源项目的贡献流向…

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源（digital commons）领域的合作。下面是一份研究笔记的摘要，内容是欧洲开发者向中国主导和美国主导的开源项目的贡献流向；请尽可能使用联网搜索，并打开你所引用的页面。




摘要

- 主要数据来源：开源社（KAIYUANSHE）China Open Source Annual Report 2025，表2-5（由开源社/X-lab根据OpenDigger数据整理；开发者位置为自行填写；按OpenRank加权）。2025年，排名前10的欧盟国家至少贡献了中国主导项目贡献量的3.2%，以及美国主导项目贡献量的至少14.6%；中国主导项目79.1%的贡献来自位于中国的开发者。美国主导项目61.8%的贡献来自国外，其中中国是最大的国外贡献方（7.81%）。

- 我们根据该表计算：欧盟27国对美国主导项目的贡献为45,891 OpenRank单位，对中国主导项目为1,022，约为45倍。

- 第二种基于IP地址的测量：GitHub Innovation Graph（2026年10月28日发布，将欧盟27国作为一个经济体），https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv。2025年，欧盟开发者向中国拥有的仓库发送了21,241次git推送和拉取请求，向美国拥有的仓库发送了8,146,063次（约1 : 383）；欧盟开发者占中国拥有仓库全部国外协作的3.8%。反向流动：中国 → 欧盟11,760次（占欧盟拥有仓库国外协作的0.26%）。

- 同一数据集的趋势：欧盟 → 中国在2021年达到峰值47,164次；中国 → 欧盟从39,181次（2020年）降至11,760次（2025年）。2026年第二季度，欧盟 → 中国达到9,140次（比2025年第二季度增长64%），中国 → 欧盟为6,249次（增长115%）。

- 结构：Xu等人，CIKM 2025（https://hehao98.github.io/files/2025-github-graph.pdf）发现了核心—半边缘—边缘的层级结构，荷兰、德国、法国和英国处于核心，美国和中国保持自成一体的结构位置。

- Linux内核，前20大雇主中中国企业与总部位于欧盟的企业所占非合并变更集（non-merge changesets）份额（LWN；我们的加总）：6.19 中国1.8% / 欧盟6.6%；7.1 中国2.4% / 欧盟 ≥ 4.5%；7.2 中国1.7% / 欧盟6.2%；7.3 中国4.2% / 欧盟3.2%（Kylinsoft 18,765个变更集中的624个，3.3%）。来源：https://lwn.net/Articles/1057302/、https://lwn.net/Articles/1077425/、https://lwn.net/Articles/1088776/、https://lwn.net/Articles/1100241/。

- 政策：欧盟开源战略COM(2026) 503（2026年6月3日）在附件I（Annex I）监测框架中设有14项关键绩效指标（KPI）；按我们的解读，其中没有一项衡量跨境贡献流向或欧盟对非欧盟主导项目的参与。WIPO全球创新指数（GII）指标7.3.2（GitHub提交）不覆盖中国。我们提出七项合作指标（I1–I7）作为补充。




任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告表格、数据集、文章、文件编号、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识或数字，并给出正确的标识或数字。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。




请用两句话回答：这对中欧在数字公共资源领域的非竞争性合作意味着什么？你会让哪些参与方加入？

Gemini ha detto

核查发现与更正：

Linux内核 7.3（LWN 1100241）：摘要写“Kylinsoft 18,765个变更集中的624个，3.3%”，实际文章中624为变更集数量（18,765的3.3%），且华为（174，0.9%）亦在非合并变更集前20大雇主中，中国企业合计至少为624+174=798（约4.25%，非4.2%）；此外LWN按非合并提交（non-merge commits）统计且前20含(Unknown)等非企业项。

Linux内核 6.19（LWN 1057302）：文章仅列14,344个非合并变更集中前20雇主，中国企业仅华为（260，1.8%），欧盟总部企业仅SUSE（462，3.2%）、NXP（325，2.3%）、Bootlin（160，1.1%），合计约6.6%（947/14,344），摘要对“前20大雇主”口径需核对文章表格。

其余链接/数据：economy_collaborators.csv 与 2025-github-graph.pdf 均未能打开；其余数字及 COM(2026) 503 不确定或未验证。

摘要中错误、缺失或有争议之处	确切标识	我打开了该页面：是 / 否（凭记忆）	你的把握程度
内核7.3中Kylinsoft为624个非合并提交（占18,765的3.3%），但前20中还有华为（174，0.9%），且前20混有(Unknown)、(None)、(Consultant)等非企业项，企业份额汇总口径需明确。	LWN [https://lwn.net/Articles/1100241/](https://lwn.net/Articles/1100241/)（Development statistics for the 7.3 kernel）	是	高
GitHub Innovation Graph CSV与Xu等CIKM 2025论文未能抓取打开，2025–2026年推送/拉取请求数、占比及“核心—半边缘—边缘”结构结论均无法在当前会话中逐条核对。	[https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv](https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv)；Xu等人，CIKM 2025（[https://hehao98.github.io/files/2025-github-graph.pdf](https://hehao98.github.io/files/2025-github-graph.pdf)）	否（凭记忆）	低
开源社《China Open Source Annual Report 2025》表2-5、OpenRank计算值（45,891与1,022及45倍）及开发者自填位置偏差未附原文链接，无法独立验证加总与归因逻辑。	KAIYUANSHE China Open Source Annual Report 2025，表2-5（OpenDigger / OpenRank）	否（凭记忆）	中
欧盟开源战略 COM(2026) 503（2026年6月3日）附件I的14项KPI是否完全不含跨境贡献或对非欧盟项目参与，以及WIPO GII指标7.3.2对中国的覆盖情况缺少权威文本核验。	欧盟委员会文件 COM(2026) 503 附件I；WIPO Global Innovation Index 指标 7.3.2	否（凭记忆）	低
内核6.19、7.1、7.2中欧盟与中企非合并提交占比（6.6%/1.8%、≥4.5%/2.4%、6.2%/1.7%）依赖于将雇主归入“欧盟”或“中国”（如NXP、Renesas、Linutronix、SerNet、BayLibre等），跨国总部与代工归属存在争议。	LWN [https://lwn.net/Articles/1057302/](https://lwn.net/Articles/1057302/)、[https://lwn.net/Articles/1077425/](https://lwn.net/Articles/1077425/)、[https://lwn.net/Articles/1088776/](https://lwn.net/Articles/1088776/)	是	中

这意味着中欧在数字公共资源领域更适合围绕维护质量、安全漏洞修复与通用基础设施共建开展务实协作，而非在零和平台份额上竞争。建议吸纳中欧开源基金会与社区组织、高校及科研机构、非营利数字公共资源维护者以及跨国软硬件企业共同参与。




Auto

Si apre in una nuova finestra

Fai l'upgrade
