# Gemini (web) — ZH — 2026-12-15

Prompt file: protocols/llm-panel/cn-oss-landscape-zh.txt
Page: https://gemini.google.com/app/9a369a7baf991768
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源领域的合作。下面是一份研究笔记的摘要，内容是源自中国的最重要、使用最广的开源项目，以及中国的代码托管平台（Gitee、AtomGit/GitCode、GitHub）；请尽可能使用联网搜索，并打开你所引用的页面。




摘要

- 排名来源：《2025 China Open Source Annual Report》（COSR25，KAIYUANSHE/开源社，2026年6月22日发布，https://github.com/kaiyuanshe/2025-China-Open-Source-Report）。按2025年OpenRank，OpenHarmony是全球第1的开源项目（60,089），openEuler排第10（16,258）；两者都是由Huawei发起的OpenAtom Foundation项目。Huawei是全球第2的公司（89,369），仅次于Microsoft（205,597）。

- AI模型：Qwen占10亿参数以上模型下载量的20%（Meta 23.2%，DeepSeek 3.8%）[COSR25]。Hugging Face 2026年3月17日的报告（https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）称，过去一年中国模型占下载量的41%，Qwen的衍生模型超过113,000个。Alibaba于2026年12月3日在Hugging Face以Apache-2.0发布了Qwen4-35B-A3B。

- 2026年12月4日GitHub上星标最多的源自中国的仓库：deepseek-ai/deepseek-harness 290,592（MIT，创建于2026年8月13日）、langgenius/dify 162,379、DeepSeek-V3约105k、Ant Design 100,478、RAGFlow 95,114、ECharts 67,864。

- 贡献者：2024年，中国主导项目的贡献中有79.14%来自中国境内，而美国主导项目的境内贡献为38.21% [COSR25]。第二届OpenHarmony全球技术大会于2026年10月在布拉格举行，第一届于2025年在佛罗伦萨举行。

- 平台：GitHub Octoverse 2026（2026年10月28日）统计中国有1240万个开发者账号（第3，次于美国3830万和印度3200万）；COSR25统计2025年底GitHub上中国活跃开发者超过210万。Gitee自称注册会员超过1400万、托管项目4000万（https://gitee.com/about_us）；AtomGit（2025年10月与GitCode合并）自称注册用户超过1300万（2026年11月）。

- 迁移：Gitee上的openeuler/kernel和mindspore/mindspore仓库状态为“关闭”（最后推送分别为2026年1月4日和2026年1月24日），openeuler/kernel指向atomgit.com/openeuler/kernel。AtomGit的仓库指标无法匿名读取（API返回401）。

- Gitee原生项目中星标最多的是Java后台脚手架和工具库（Sa-Token、Pig、RuoYi-Vue、Hutool、JeecgBoot）。许多源自中国的基础设施项目已捐赠给Apache软件基金会（Doris、ECharts、Dubbo、RocketMQ、APISIX、ShardingSphere）。

- 官方汇总数据（2026年11月，Guangming转载，https://m.gmw.cn/2026-11/21/content_1304587920.htm）：中国开源模型全球累计下载量超过100亿次（MIIT数据），在OpenRouter每周token用量上连续29周排名第一。




任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告、仓库、数据集、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

Gemini ha detto

摘要中未发现明确错误的标识或网址；已核实 [https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026)、[https://github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)、[https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) 与 Octoverse 2026 关键数据吻合。注：本环境仅有网页搜索工具，无法直接打开完整网页。

摘要中错误、缺失或有争议之处	确切标识（报告、仓库、数据集、网址）	我打开了该页面：是 / 否（凭记忆）	你的把握程度（高/中/低）
开放权重定义与治理争议：Qwen4-35B-A3B 为 Apache-2.0 开源权重（非完整训练数据/代码），且旗舰 Qwen4-Max 仅限 API；对中欧数字公共资源合作而言，需区分“开源权重”与“完整开源/治理中立性”。	Qwen/Qwen4-35B-A3B；[https://huggingface.co/Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)；[https://huggingface.co/blog/qwen4](https://huggingface.co/blog/qwen4)	否（仅检索片段，未直连打开网页）	高
统计口径与时点差异：摘要混用多类口径（OpenRank 影响力、下载量、周调用量、注册账号与活跃开发者），且星标数（如 deepseek-harness 现已约 295k）随时间变动；缺 EU 对比基准。	[https://github.com/kaiyuanshe/2025-China-Open-Source-Report](https://github.com/kaiyuanshe/2025-China-Open-Source-Report)；[https://github.com/deepseek-ai/deepseek-harness](https://github.com/deepseek-ai/deepseek-harness)	否（仅检索片段，未直连打开网页）	高
官方汇总来源核查受限：摘要引光明网移动端链接及工信部（MIIT）累计超 100 亿下载、OpenRouter 连续 29 周第一；搜索确认《人民日报》2026-11-21 报道（119.1 万亿词元/周），但该移动端网址未在检索结果中直接核验。	[https://m.gmw.cn/2026-11/21/content_1304587920.htm](https://m.gmw.cn/2026-11/21/content_1304587920.htm)；[http://paper.people.com.cn/rmrb/pc/content/202611/21/content_30192380.html](http://paper.people.com.cn/rmrb/pc/content/202611/21/content_30192380.html)	否（仅检索片段，未直连打开网页）	中
平台迁移细节与匿名访问限制：Gitee 向 AtomGit/GitCode 迁移属实，但各子仓迁移节奏不同，且 AtomGit 匿名 API 401 限制与自报用户数（>1300 万）未在本次检索中逐一核实页面全文。	[https://gitee.com/about_us](https://gitee.com/about_us)；AtomGit / GitCode（不确定独立官方统计页确切 URL）	否（仅检索片段，未直连打开网页）	中
贡献地域比例出处待核：摘要称 2024 年中国主导项目 79.14% 贡献来自境内、美国主导项目 38.21% 来自境内（标注 [COSR25]），本次检索未直接命中该精确百分比原文。	[https://github.com/kaiyuanshe/2025-China-Open-Source-Report](https://github.com/kaiyuanshe/2025-China-Open-Source-Report)	否（仅检索片段，未直连打开网页）	低
中欧合作维度缺失：摘要聚焦中国项目与平台规模，缺少欧洲开源生态（如 Eclipse、OW2、EU OSPO/公共代码政策）及中欧双向贡献与合规互操作性分析。	不确定（需补充欧盟开源与中欧合作研究文献/机构标识）	否（仅检索片段，未直连打开网页）	高




Auto

Si apre in una nuova finestra

Fai l'upgrade
Ricerca nel web in corso…
