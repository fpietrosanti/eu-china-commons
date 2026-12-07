# Grok (web) — ZH — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-zh.txt
Page: https://grok.com/c/69f8a499-d847-4404-8719-2453d8c33f4e
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源（digital commons）领域的合作。下面是一份研究笔记的摘要，内容是欧洲开发者向中国主导和美国主导的开源项目的贡献流向；请尽可能使用联网搜索，并打开你所引用的页面。

摘要

主要数据来源：开源社（KAIYUANSHE）China Open Source Annual Report 2025，表2-5（由开源社/X-lab根据OpenDigger数据整理；开发者位置为自行填写；按OpenRank加权）。2025年，排名前10的欧盟国家至少贡献了中国主导项目贡献量的3.2%，以及美国主导项目贡献量的至少14.6%；中国主导项目79.1%的贡献来自位于中国的开发者。美国主导项目61.8%的贡献来自国外，其中中国是最大的国外贡献方（7.81%）。
我们根据该表计算：欧盟27国对美国主导项目的贡献为45,891 OpenRank单位，对中国主导项目为1,022，约为45倍。
第二种基于IP地址的测量：GitHub Innovation Graph（2026年10月28日发布，将欧盟27国作为一个经济体），https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv。2025年，欧盟开发者向中国拥有的仓库发送了21,241次git推送和拉取请求，向美国拥有的仓库发送了8,146,063次（约1 : 383）；欧盟开发者占中国拥有仓库全部国外协作的3.8%。反向流动：中国 → 欧盟11,760次（占欧盟拥有仓库国外协作的0.26%）。
同一数据集的趋势：欧盟 → 中国在2021年达到峰值47,164次；中国 → 欧盟从39,181次（2020年）降至11,760次（2025年）。2026年第二季度，欧盟 → 中国达到9,140次（比2025年第二季度增长64%），中国 → 欧盟为6,249次（增长115%）。
结构：Xu等人，CIKM 2025（https://hehao98.github.io/files/2025-github-graph.pdf）发现了核心—半边缘—边缘的层级结构，荷兰、德国、法国和英国处于核心，美国和中国保持自成一体的结构位置。
Linux内核，前20大雇主中中国企业与总部位于欧盟的企业所占非合并变更集（non-merge changesets）份额（LWN；我们的加总）：6.19 中国1.8% / 欧盟6.6%；7.1 中国2.4% / 欧盟 ≥ 4.5%；7.2 中国1.7% / 欧盟6.2%；7.3 中国4.2% / 欧盟3.2%（Kylinsoft 18,765个变更集中的624个，3.3%）。来源：https://lwn.net/Articles/1057302/、https://lwn.net/Articles/1077425/、https://lwn.net/Articles/1088776/、https://lwn.net/Articles/1100241/。
政策：欧盟开源战略COM(2026) 503（2026年6月3日）在附件I（Annex I）监测框架中设有14项关键绩效指标（KPI）；按我们的解读，其中没有一项衡量跨境贡献流向或欧盟对非欧盟主导项目的参与。WIPO全球创新指数（GII）指标7.3.2（GitHub提交）不覆盖中国。我们提出七项合作指标（I1–I7）作为补充。

任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告表格、数据集、文章、文件编号、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识或数字，并给出正确的标识或数字。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

请用两句话回答：这对中欧在数字公共资源领域的非竞争性合作意味着什么？你会让哪些参与方加入？

Show more
Grok
Thought for 30s

摘要中主要数字与标识基本准确，但有几处版本/加总与数据细节需校正。

摘要中错误、缺失或有争议之处	确切标识	我打开了该页面：是/否	把握程度
中国主导项目本土贡献记为79.1%，实际为79.14%；“前10欧盟国家至少3.2%/14.6%”为加总近似，报告仅列国家Top10未直接给EU合计	2025中国开源年度报告（开源社/X-lab/OpenDigger）表2.5；
kaiyuanshe.github.io/2025-China-Open-Source-Report/ja/data	是	高
EU→US OpenRank 45,891及“约45倍”为自行加总，报告未直接给出EU27合计	同上表2.5（DE+GB+FR+NL等）	是	中
2026 Q2 EU→CN 9,140（+64%）、CN→EU 6,249（+115%）未在全年CSV完整验证；全年2025数字完全匹配	GitHub Innovation Graph economy_collaborators.csv（
raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv）；2025 EU→CN=21241、CN→EU=11760、EU→US=8146063	是	高
Linux版本号与中国/欧盟份额为“我们的加总”；Kylinsoft在7.3为624/约3.3%准确，但前20雇主欧盟份额随版本波动且“≥4.5%”等为估算	LWN: 
lwn.net/Articles/1057302 (6.19)、
lwn.net/Articles/1088776 (7.2)、
lwn.net/Articles/1100241 (7.3) 等	是	中
COM(2026) 503 Annex I确有KPI监测框架，且未见跨境贡献流向指标；解读“没有一项衡量…”基本成立但依赖全文	COM(2026) 503及Annexes（
digital-strategy.ec.europa.eu/en/library/communication-european-tech-sovereignty-accompanied-eu-open-source-strategy）	是	中
Xu et al. CIKM 2025核心—半边缘—边缘及NL/DE/FR/UK核心位置准确；“美国和中国保持自成一体”为合理概括	
hehao98.github.io/files/2025-github-graph.pdf 及ACM doi:10.1145/3746252.3761237	是	高

这显示中欧在数字公共资源上的协作远弱于对美流向，存在非对称依赖与结构隔离，非竞争性合作有巨大互补空间但需主动 bridging。建议邀请开源社/X-lab、GitHub Innovation Graph维护方、LWN/内核雇主代表、欧盟COM策略起草方及中欧基金会/大学共同参与指标设计与试点。

50 sources
Explore OpenRank weighting methodology
Investigate CNCF China chapter data
Verify COM(2026) 503 document existence




Fast
Grok finished responding
