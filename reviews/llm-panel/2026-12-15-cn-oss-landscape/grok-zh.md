# Grok (web) — ZH — 2026-12-15

Prompt file: protocols/llm-panel/cn-oss-landscape-zh.txt
Page: https://grok.com/c/d38e3404-e7f4-4020-bfb2-3c9a16971bb1
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源领域的合作。下面是一份研究笔记的摘要，内容是源自中国的最重要、使用最广的开源项目，以及中国的代码托管平台（Gitee、AtomGit/GitCode、GitHub）；请尽可能使用联网搜索，并打开你所引用的页面。

摘要

排名来源：《2025 China Open Source Annual Report》（COSR25，KAIYUANSHE/开源社，2026年6月22日发布，https://github.com/kaiyuanshe/2025-China-Open-Source-Report）。按2025年OpenRank，OpenHarmony是全球第1的开源项目（60,089），openEuler排第10（16,258）；两者都是由Huawei发起的OpenAtom Foundation项目。Huawei是全球第2的公司（89,369），仅次于Microsoft（205,597）。
AI模型：Qwen占10亿参数以上模型下载量的20%（Meta 23.2%，DeepSeek 3.8%）[COSR25]。Hugging Face 2026年3月17日的报告（https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）称，过去一年中国模型占下载量的41%，Qwen的衍生模型超过113,000个。Alibaba于2026年12月3日在Hugging Face以Apache-2.0发布了Qwen4-35B-A3B。
2026年12月4日GitHub上星标最多的源自中国的仓库：deepseek-ai/deepseek-harness 290,592（MIT，创建于2026年8月13日）、langgenius/dify 162,379、DeepSeek-V3约105k、Ant Design 100,478、RAGFlow 95,114、ECharts 67,864。
贡献者：2024年，中国主导项目的贡献中有79.14%来自中国境内，而美国主导项目的境内贡献为38.21% [COSR25]。第二届OpenHarmony全球技术大会于2026年10月在布拉格举行，第一届于2025年在佛罗伦萨举行。
平台：GitHub Octoverse 2026（2026年10月28日）统计中国有1240万个开发者账号（第3，次于美国3830万和印度3200万）；COSR25统计2025年底GitHub上中国活跃开发者超过210万。Gitee自称注册会员超过1400万、托管项目4000万（https://gitee.com/about_us）；AtomGit（2025年10月与GitCode合并）自称注册用户超过1300万（2026年11月）。
迁移：Gitee上的openeuler/kernel和mindspore/mindspore仓库状态为“关闭”（最后推送分别为2026年1月4日和2026年1月24日），openeuler/kernel指向atomgit.com/openeuler/kernel。AtomGit的仓库指标无法匿名读取（API返回401）。
Gitee原生项目中星标最多的是Java后台脚手架和工具库（Sa-Token、Pig、RuoYi-Vue、Hutool、JeecgBoot）。许多源自中国的基础设施项目已捐赠给Apache软件基金会（Doris、ECharts、Dubbo、RocketMQ、APISIX、ShardingSphere）。
官方汇总数据（2026年11月，Guangming转载，https://m.gmw.cn/2026-11/21/content_1304587920.htm）：中国开源模型全球累计下载量超过100亿次（MIIT数据），在OpenRouter每周token用量上连续29周排名第一。

任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告、仓库、数据集、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

Show more
Grok
Thought for 30s

摘要中标识基本可核，主要问题集中在日期精度、星标快照与部分平台自述数据。

摘要中错误、缺失或有争议之处	确切标识（报告、仓库、数据集、网址）	我打开了该页面：是 / 否（凭记忆）	把握程度
Qwen4-35B-A3B发布日期写为2026-12-03，实际HF官方博客与模型页为2026-12-04	
huggingface.co/blog/qwen4 ；
huggingface.co/Qwen/Qwen4-35B-A3B	是	高
deepseek-ai/deepseek-harness在2026-12-04的星标290,592为快照值，当前约295k（持续增长），创建日期2026-08-13准确	
github.com/deepseek-ai/deepseek-harness	是	高
COSR25发布日期写“2026年6月22日”与IT之家等报道一致，但报告页本身未显式标注精确发布日	
github.com/kaiyuanshe/2025-China-Open-Source-Report ；
kaiyuanshe.github.io/2025-China-Open-Source-Report/en ；
ithome.com/0/968/251.htm	是	中
HF Spring 2026报告中“Qwen衍生模型超过113,000”准确（后续夏季报告已升至约151k）	
huggingface.co/blog/huggingface/state-of-os-hf-spring-2026	是	高
OpenHarmony全球技术大会：第二届2026-10布拉格、第一届2025佛罗伦萨（实际9月）基本准确	Eventbrite布拉格活动页；Eclipse Foundation Florence博文	是	高
Gitee“注册会员超过1400万、托管项目4000万”为平台自述，口径随时间略有浮动（有源写1350万/3600万）	
gitee.com/about_us	是	中
83 sources
Explore Apache Software Foundation donations
Investigate OpenAtom Foundation governance
Verify Qwen4 release date accuracy




Fast
Grok finished responding
