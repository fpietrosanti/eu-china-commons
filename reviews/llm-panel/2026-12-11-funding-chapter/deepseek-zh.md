# DeepSeek (web) — ZH — 2026-12-11

Prompt file: protocols/llm-panel/funding-chapter-zh.txt
Page: https://chat.deepseek.com/a/chat/s/77f79a0b-dd73-45a6-9a4b-ac68bdb44e46
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源（digital commons）领域的合作。下面是一章研究报告的摘要，内容是欧洲和中国如何资助开源；请尽可能使用联网搜索，并打开你所引用的页面。

摘要
- 欧盟公共资金：有据可查、可以加总的欧盟公共开源资金为€11.5M（2023年）、€36M（2024年）、€19M（2025年），仅限德国和法国。欧盟多年期资金承诺：DARE 最高€120M，NGI Zero 约€65.5M（2018–27年），OpenEuroLLM €20.6M，Chips JU RISC-V €60M。EU Sovereign Tech Fund 试点（Digital Europe 计划，由 Sovereign Tech Agency 代表 Digital Commons EDIC 牵头）自2026年11月开展调查，自2027年春季开始投资；未公布预算（https://www.sovereign.tech/programs/eu-sovereign-tech-fund）。
- 中国公共资金：无法加总出任何金额。中国公布的是单个项目的上限和比例，而不是预算或实际拨付（最高上限：Wuhan East Lake ¥30M，Shanghai ¥20M，Shenzhen ¥10M）；未找到中央政府的开源预算科目。Guangdong 省工业主管部门（GDII，粤工信信软函〔2025〕32号，2025年8月25日）事后补贴人工智能/机器人开源社区经审计运营成本的最高30%，每个项目最多¥8M，最多5个项目（https://www.shantou.gov.cn/attachment/0/138/138847/2466128.pdf）。Beijing E-Town 2026年“开源聚力行动”奖励：项目捐赠给“国家级开源组织”并被接收的，最高¥3M（https://www.beijing.gov.cn/zhengce/zhengcefagui/202604/W020260428486946882716.docx）。
- OpenAtom 备案财务：2020–23年收入¥270M，2023年 Huawei 占捐赠的37%，2023年政府补助¥20.7M。捐赠收入¥115.75M（2024年；审计报告 CAC京审字[2025]0015号，https://file.oafimg.cn/official/5e9011ae81bb57221dfe39a7a1296468.pdf）和¥128.84M（2025年，108家企业）；2025年总收入¥145.69M；政府补助¥0（2024年）和¥4.88M（2025年）（https://file.oafimg.cn/official/2026/08/19/c2f925c5-6e0a-4d07-a60b-a90370c7cc7c.pdf）。2020–25年备案捐赠合计约¥468M，而 Xinhua 引用的说法是“2020年以来¥600M+”。
- OpenAtom 捐赠方和支出，2025年专项审计报告（https://file.oafimg.cn/official/2026/08/19/13069e22-ca4e-4120-8e78-d81cd0eacdbb.pdf）：最大捐赠方为花瓣云科技（¥18.95M），Huawei Technologies ¥8M，英特尔亚太研发（Intel Asia-Pacific R&D）¥5M；全部捐赠来自在中国注册的主体。经由北京中软国际支付的 Huawei Cloud 费用：openEuler ¥8.62M + OpenHarmony ¥18.65M（2024年12月–2025年11月）。
- OpenAtom 2026年11月28日的表态（https://m.c114.com.cn/w16-1321817.html）：理事长承诺今后每年至少¥150M用于 OpenHarmony，此前2026年投入“近¥100M”（2025年备案的 OpenHarmony 支出：¥34.49M）；并表示基金会将更名为开放原子国际开源基金会。
- 欧洲基金会与维护资金：Eclipse Foundation 收入€11.3M（2023年）、€13.5M（2024年）、€15.4M（2025年），已批准的2026年预算€19.9M（https://www.eclipse.org/org/foundation/annual-reports/2026/）；FSFE + KDE 约€0.1–0.2M/年。Sovereign Tech Fund 资助实例：curl €195k，OpenSSL €406k，KDE €1.29M；2026年11月5日承诺向 ISRG 提供超过€1M，用于 Let's Encrypt 的后量子迁移（https://www.sovereign.tech/news/preparing-the-web-for-post-quantum-cryptography）。
- 资格条件与政策：NLnet（NGI Zero、Open Internet Stack）要求至少60%的资金流向 Horizon Europe 合格国家的人员；中国不在该名单上（https://nlnet.nl/OIS/european-dimension/）。法国国民议会第3054号调查报告（2026年7月）建议设立 EU Sovereign Tech Fund、France Libre Open Source 基金会和国家基金 'Logic'，未给出金额（https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3054-t1.raw）。
- 我们的结论：中国主要资助采用，且与指定的国家技术栈（OpenHarmony、openEuler、RISC-V）挂钩；欧洲资助创建和维护，不限定技术栈。中国几乎没有个人捐赠（Ant Design 在 Open Collective 上累计约US$18k；curl 约US$91k/年）。目前任何“中国投入X、欧洲投入Y”的标题式比较，在两个方向上都缺乏依据。

任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（文件编号、备案文件、文章、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识或数字，并给出正确的标识或数字。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

请用两句话回答：这对中欧在数字公共资源领域的非竞争性合作意味着什么？你会让哪些参与方加入？
Found 22 web pages

摘要中需要更正或补充的标识/数字：

广东开源补贴的文件号与上限：摘要写“GDII，粤工信信软函〔2025〕32号，每个项目最多¥8M，最多5个项目”。搜索结果显示，实际文件为粤工信规字〔2025〕6号，由广东省工信厅与财政厅联合发布，开源社区/生态中心运营项目按运营费用不超过30% 补贴，最高800万元；未检索到“最多5个项目”的表述。-
1
-
3

北京经开区“开源聚力行动”的捐赠奖励：摘要写“最高¥3M”。搜索结果显示，北京经开区政策原文为“对将优质开源软件项目捐赠给国家级开源组织并被接收的，给予最高300万元一次性奖励”，金额正确，但文件出处应为京技管发〔2026〕16号，而非摘要未列明文号。-
2
-
4

EU Sovereign Tech Fund 试点的时间线：摘要写“自2026年11月开展调查，自2027年春季开始投资”。所打开页面确认：2026年11月起收集生态知识/调查，2027年春季起将投资付诸实践。摘要时间线基本准确，但“2026年11月开展调查”可更精确表述为“2026年11月起启动调查与生态知识收集”。-
1

法国国民议会第3054号调查报告：摘要引用该报告建议设立EU Sovereign Tech Fund等。所提供URL无法解析（页面抓取失败），因此无法独立核实该报告的具体建议内容与文号。此项应标注为不确定/待核实。

优先级	摘要中错误、缺失或有争议之处	确切标识（文件编号/备案/文章/网址）	我打开了该页面	把握程度
1	广东开源补贴文号错误：摘要写“粤工信信软函〔2025〕32号”，实为粤工信规字〔2025〕6号；补贴为运营费用30%以内、最高800万元；“最多5个项目”未在官方文件中出现	https://gdii.gd.gov.cn/gkmlpt/content/4/4758/post_4758571.html -
3
	是	高
2	北京经开区捐赠奖励文号缺失：摘要仅写“Beijing E-Town 2026年‘开源聚力行动’”，实际文件为京技管发〔2026〕16号；金额最高300万元正确	https://open.beijing.gov.cn/html//yizhuang/gzdt/2026/11/1794279036092.html -
2
	是	高
3	EU Sovereign Tech Fund 试点时间线：摘要“2026年11月开展调查”可更精确为“2026年11月起启动调查/生态知识收集”；“2027年春季开始投资”与页面一致	https://www.sovereign.tech/programs/eu-sovereign-tech-fund -
1
	是	高
4	法国国民议会第3054号报告：所给URL无法解析，无法核实其是否建议设立EU STF、France Libre基金会及“Logic”基金，也无法确认是否“未给出金额”	https://www.assemblee-nationale.fr/dyn/docs/RAPPANR5L17B3054-t1.raw（页面抓取失败）	否（抓取失败）	低/不确定
5	摘要称“NLnet要求至少60%资金流向Horizon Europe合格国家”，但所给NLnet页面在本次搜索中未直接出现于结果，无法独立核实该60%门槛的原文表述	https://nlnet.nl/OIS/european-dimension/（未在搜索结果中返回可读内容）	否	中/不确定
6	摘要中OpenAtom各项财务数字（捐赠收入、专项审计、Huawei占比等）未在本次搜索结果中获得可读的官方审计报告页面佐证，无法逐项核对	摘要所引 file.oafimg.cn 各PDF链接未在本次返回结果中呈现可读内容	否	低/不确定

这对中欧非竞争性合作意味着什么？ 双方资助逻辑根本不同——欧洲偏向无栈别约束的创建与维护，中国偏向与国家技术栈挂钩的采用补贴——因此合作空间不在“凑钱比规模”，而在互认资助对象的维护需求与合规标准。我会让Sovereign Tech Agency（EU STF试点执行方）、NLnet（资格规则设计方）、开放原子开源基金会（中国最大中立基金会）以及中国地方工信部门（广东/北京经开区政策执行者） 加入，先做资助对象重叠图谱与资格条件对照，而非联合出资。

22 web pages
DeepThink
Search
AI-generated, for reference only
