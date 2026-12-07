# GLM via Z.ai (web, free) — ZH — 2026-12-07

Prompt file: protocols/llm-panel/contribution-flows-zh.txt
Page: https://chat.z.ai/c/a0a745dc-315c-43ac-99c1-63810e73f37f
Level D: model output, not a source. Page text as captured (UI labels included).

---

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
Show full message
2 Searches

让我来核实一下这些具体的链接和数字。

Explored 3 files，1 Searches

让我来核实具体的 LWN URL 和 GitHub Innovation Graph CSV 数据。

Explored 4 files

我来核实一下 GitHub Innovation Graph 的 CSV 数据，以及 WIPO GII 对中国的覆盖范围。

Explored 3 files

让我直接下载 CSV 文件，以核实欧盟与中国之间的实际数值。

1 Searches，Ran 1 commands

让我从 CSV 文件中提取欧盟与中国之间的确切数值，并查看 COM(2026) 503 附件。

Explored 1 files，Ran 1 commands

让我核实一下剩余的数值：EU→US 2025，2021年的峰值，2020年的CN→EU，以及2026年Q2的同比增长。

Ran 1 commands

我来核实一下 CIKM 2025 论文的 PDF，以及 COM(2026) 503 Annex I 中的 KPI。

Explored 2 files，1 Searches，Ran 3 commands

我来尝试通过其他 URL 获取 COM(2026) 503 附件，并核实 WIPO GII 7.3.2 对中国的覆盖范围。

Ran 4 commands

让我来核实一下 WIPO GII 7.3.2 是否涵盖了中国的数据。

Ran 2 commands

基于我下载的 CSV、PDF 和 LWN 文章，验证完成。以下是结果。

摘要中可纠正之处（在表外先列出）

"EU占CN国外协作3.8%" → 实为 3.69%（21,241 ÷ 575,719，CSV 实测）
"6.19内核欧盟6.6%" → 我读到的严格EU（SUSE 3.2% + NXP 2.3%）= 5.5%；含UK（+Arm 1.4% + Linaro 2.2%）= 9.1%；6.6% 与两者均不符
"GitHub Innovation Graph 2026年10月28日发布" → 该发布日期我在仓库未确认
"WIPO GII 7.3.2 不覆盖中国" → WIPO 页面 JS 渲染、仅显顶部20，无法确认
重要性
	
错误 / 缺失 / 有争议
	
确切标识
	
我打开了该页面
	
把握程度

1	"EU开发者占CN国外协作3.8%"应为 3.69%（=21,241 / 575,719，2025年CSV四季度实测）。CN→EU占EU国外协作0.26% 已核实（=11,760 / 4,576,403 = 0.257%）。EU→US 8,146,063 与 EU→CN 21,241 之比 ≈ 1:383.4 已核实；2021峰值47,164、2020 CN→EU 39,181、2025 CN→EU 11,760、2026Q2 EU→CN 9,140（+64% YoY）、2026Q2 CN→EU 6,249（+115% YoY）均与CSV逐行吻合	GitHub Innovation Graph, economy_collaborators.csv, https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv	是（curl下载CSV，awk按源/目的/年份聚合计算）	高
2	"6.19内核 欧盟6.6%"无法在我读到的榜单内重现：严格EU（SUSE 3.2% + NXP 2.3%）=5.5%；含UK（+Arm 1.4% + Linaro 2.2%）=9.1%；6.6% 居中，可能含我榜单外更小的EU公司（如Linutronix/BayLibre/Bootlin/SerNet），需补完整表确认。中国1.8%（仅Huawei）已核实；6.19总非合并变更集14,344 已核实	LWN "Development stat		
Plugins
Connect IM
GLM-5.2
Max
