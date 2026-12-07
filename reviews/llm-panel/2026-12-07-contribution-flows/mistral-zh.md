# Mistral Le Chat (web) — ZH — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-zh.txt
Page: https://chat.mistral.ai/work/361f292d-3f24-41ed-980b-b82ad6498430
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源（digital commons）领域的合作。下面是一份研究笔记的摘要，内容是欧洲开发者向中国主导和美国主导的开源项目的贡献流向；请尽可能使用联网搜索，并打开你所引用的页面。




摘要

\- 主要数据来源：开源社（KAIYUANSHE）China Open Source Annual Report 2025，表2-5（由开源社/X-lab根据OpenDigger数据整理；开发者位置为自行填写；按OpenRank加权）。2025年，排名前10的欧盟国家至少贡献了中国主导项目贡献量的3.2%，以及美国主导项目贡献量的至少14.6%；中国主导项目79.1%的贡献来自位于中国的开发者。美国主导项目61.8%的贡献来自国外，其中中国是最大的国外贡献方（7.81%）。

\- 我们根据该表计算：欧盟27国对美国主导项目的贡献为45,891 OpenRank单位，对中国主导项目为1,022，约为45倍。

\- 第二种基于IP地址的测量：GitHub Innovation Graph（2026年10月28日发布，将欧盟27国作为一个经济体），https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv。2025年，欧盟开发者向中国拥有的仓库发送了21,241次git推送和拉取请求，向美国拥有的仓库发送了8,146,063次（约1 : 383）；欧盟开发者占中国拥有仓库全部国外协作的3.8%。反向流动：中国 → 欧盟11,760次（占欧盟拥有仓库国外协作的0.26%）。

\- 同一数据集的趋势：欧盟 → 中国在2021年达到峰值47,164次；中国 → 欧盟从39,181次（2020年）降至11,760次（2025年）。2026年第二季度，欧盟 → 中国达到9,140次（比2025年第二季度增长64%），中国 → 欧盟为6,249次（增长115%）。

\- 结构：Xu等人，CIKM 2025（https://hehao98.github.io/files/2025-github-graph.pdf）发现了核心—半边缘—边缘的层级结构，荷兰、德国、法国和英国处于核心，美国和中国保持自成一体的结构位置。

\- Linux内核，前20大雇主中中国企业与总部位于欧盟的企业所占非合并变更集（non-merge changesets）份额（LWN；我们的加总）：6.19 中国1.8% / 欧盟6.6%；7.1 中国2.4% / 欧盟 ≥ 4.5%；7.2 中国1.7% / 欧盟6.2%；7.3 中国4.2% / 欧盟3.2%（Kylinsoft 18,765个变更集中的624个，3.3%）。来源：https://lwn.net/Articles/1057302/、https://lwn.net/Articles/1077425/、https://lwn.net/Articles/1088776/、https://lwn.net/Articles/1100241/。

\- 政策：欧盟开源战略COM(2026) 503（2026年6月3日）在附件I（Annex I）监测框架中设有14项关键绩效指标（KPI）；按我们的解读，其中没有一项衡量跨境贡献流向或欧盟对非欧盟主导项目的参与。WIPO全球创新指数（GII）指标7.3.2（GitHub提交）不覆盖中国。我们提出七项合作指标（I1–I7）作为补充。




任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告表格、数据集、文章、文件编号、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识或数字，并给出正确的标识或数字。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。




请用两句话回答：这对中欧在数字公共资源领域的非竞争性合作意味着什么？你会让哪些参与方加入？

Show more
1:22pm
Ran a web search · Ran 5 searches · Used a tool

我已联网核实：打开并确认了 LWN 四篇内核统计、CIKM 2025 论文 PDF、COM(2026) 503 附件 I（确认 14 项 KPI 均不含跨境贡献流向）、WIPO GII 7.3.2 页面（中国标注 n/a）；开源社报告与 GitHub CSV 因页面截断仅部分核实。

#
	
错误/缺失/有争议之处
	
确切标识
	
打开了该页面
	
把握

1	“表2-5”未能在已发布版本中核实： 数据篇与  data.md 可见“表 2.1、表 2.3”及“图 2.5/2.6（各国 OpenRank 贡献度/影响力）”，抓取被截断，未见“中国主导 vs 美国主导项目、按开发者位置”的表；编号与内容应核对原 PDF（正确标识：不确定）。另注意报告于 2026-06-22 发布，数据年份 2025。	《2025 中国开源年度报告》数据篇（kaiyuanshe.github.io/2025-China-Open-Source-Report/data.html）	是（部分，截断）	中
2	Innovation Graph 2025/2026 数字未能核实： CSV 格式（weight,source,destination,year,quarter）与 EU 经济体代码已确认（如 EU→US 2020Q1=873,657），但 2025 年 21,241/8,146,063、1:383、3.8% 及 2026Q2 数字超出可读取部分，无法验证（发布日 2026-10-28：不确定）。另注意该指标是“git 推送+拉取请求”合计，非“贡献量”，且 EU 为单经济体、与国家数据不可直接混用。	GitHub Innovation Graph, economy_collaborators.csv（main 分支）	是（部分，截断）	中
3	CIKM 论文表述有出入： 论文明确核心国家为“荷兰、德国、法国、英国，以及加拿大和西班牙”——英国非欧盟 27 国，且“美国和中国保持自成一体”未在正文找到原话，实为世界体系论下的同质性/块模型位置，建议改写并注明 UK、CA、ES 也在核心。	Xu, Yu & He, "The Structure of Cross-National Collaboration in Open-Source Software Development", CIKM 2025（hehao98.github.io/files/2025-github-graph.pdf）	是	高
4	LWN 份额数字未能在正文中复核（表格百分比列未随文本抽出）；可确认雇主排名结构：6.19/7.1/7.3 Huawei 在前 20，7.2 前二十为“Kylin”而 Huawei 不在，7.3 为 Kylinsoft（与摘要一致）。7.1 “欧盟 ≥4.5%”的口径（哪些企业计入欧盟）必须列出企业清单，否则不可复算。	LWN  6.19、 7.1、 7.2、 7.3	是（4 篇全部）	中
5	方法论争议（需在文中明示）：三种测量单位不同——OpenRank 加权贡献（自报位置）、pushes+PR 次数（IP 定位）、non-merge changesets（雇主归属）。EU 对中/美项目“45 倍”与"1:383"的差异主要是口径与分母效应，并非数据矛盾；"3.2% vs 14.6%"应注明是 OpenRank 权重而非提交数。	摘要自身计算部分（无外部标识）	否（凭记忆）	中
6	两项核实无误：COM(2026) 503（2026-06-03）附件 I 确为 14 项 KPI 且无一涉及跨境贡献流向；WIPO GII 7.3.2 在中国数据可用性页标注 n/a，2025 年数据，来源 GitHub/UN WPP 2024。	 附件 I（ec.europa.eu 文件注册号 COM(2026)503_1）； WIPO 7.3.2	是	高

这套证据说明：欧盟对两大开源生态的参与高度不对称，但流向随周期回升（2026Q2 双向增长），政策监测尚是空白，恰好是可合作而非竞争的切入点。建议邀请开源社/X-lab、GitHub Innovation Graph 团队、LWN/内核社区、欧盟 DG CONNECT 与 WIPO，加上中欧基金会（如 NGI、开放原子）共建 I1–I7 指标。

Sources
1:22pm
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
中欧开源合作数据分析
