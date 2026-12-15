# ChatGPT (web, temporary chat) — ZH — 2026-12-15

Prompt file: protocols/llm-panel/cn-oss-landscape-zh.txt
Page: https://chatgpt.com/c/6b2095ac-e254-83ed-a1ec-f08257738ae3
Level D: model output, not a source. Page text as captured (UI labels included).

---

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源领域的合作。下面是一份研究笔记的摘要，内容是源自中国的最重要、使用最广的开源项目，以及中国的代码托管平台（Gitee、AtomGit/GitCode、GitHub）；请尽可能使用联网搜索，并打开你所引用的页面。 摘要 - 排名来源：《2025 China Open Source Annual Report》（COSR25，KAIYUANSHE/开源社，2026年6月22日发布，https://github.com/kaiyuanshe/2025-China-Open-Source-Report）。按2025年OpenRank，OpenHarmony是全球第1的开源项目（60,089），openEuler排第10（16,258）；两者都是由Huawei发起的OpenAtom Foundation项目。Huawei是全球第2的公司（89,369），仅次于Microsoft（205,597）。 - AI模型：Qwen占10亿参数以上模型下载量的20%（Meta 23.2%，DeepSeek 3.8%）[COSR25]。Hugging Face 2026年3月17日的报告（https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）称，过去一年中国模型占下载量的41%，Qwen的衍生模型超过113,000个。Alibaba于2026年12月3日在Hugging Face以Apache-2.0发布了Qwen4-35B-A3B。 - 2026年12月4日GitHub上星标最多的源自中国的仓库：deepseek-ai/deepseek-harness 290,592（MIT，创建于2026年8月13日）、langgenius/dify 162,379、DeepSeek-V3约105k、Ant Design 100,478、RAGFlow 95,114、ECharts 67,864。 - 贡献者：2024年，中国主导项目的贡献中有79.14%来自中国境内，而美国主导项目的境内贡献为38.21% [COSR25]。第二届OpenHarmony全球技术大会于2026年10月在布拉格举行，第一届于2025年在佛罗伦萨举行。 - 平台：GitHub Octoverse 2026（2026年10月28日）统计中国有1240万个开发者账号（第3，次于美国3830万和印度3200万）；COSR25统计2025年底GitHub上中国活跃开发者超过210万。Gitee自称注册会员超过1400万、托管项目4000万（https://gitee.com/about_us）；AtomGit（2025年10月与GitCode合并）自称注册用户超过1300万（2026年11月）。 - 迁移：Gitee上的openeuler/kernel和mindspore/mindspore仓库状态为“关闭”（最后推送分别为2026年1月4日和2026年1月24日），openeuler/kernel指向atomgit.com/openeuler/kernel。AtomGit的仓库指标无法匿名读取（API返回401）。 - Gitee原生项目中星标最多的是Java后台脚手架和工具库（Sa-Token、Pig、RuoYi-Vue、Hutool、JeecgBoot）。许多源自中国的基础设施项目已捐赠给Apache软件基金会（Doris、ECharts、Dubbo、RocketMQ、APISIX、ShardingSphere）。 - 官方汇总数据（2026年11月，Guangming转载，https://m.gmw.cn/2026-11/21/content_1304587920.htm）：中国开源模型全球累计下载量超过100亿次（MIIT数据），在OpenRouter每周token用量上连续29周排名第一。 任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告、仓库、数据集、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。
Temporary chat
You said:

我们在做一个非营利、非竞争性的研究项目，关注中欧在开源软件和数字公共资源领域的合作。下面是一份研究笔记的摘要，内容是源自中国的最重要、使用最广的开源项目，以及中国的代码托管平台（Gitee、AtomGit/GitCode、GitHub）；请尽可能使用联网搜索，并打开你所引用的页面。




摘要
- 排名来源：《2025 China Open Source Annual Report》（COSR25，KAIYUANSHE/开源社，2026年6月22日发布，
https://github.com/kaiyuanshe/2025-China-Open-Source-Report）。按2025年OpenRank，OpenHarmony是全球第1的开源项目（60,089），openEuler排第10（16,258）；两者都是由Huawei发起的OpenAtom Foundation项目。Huawei是全球第2的公司（89,369），仅次于Microsoft（205,597）。
- AI模型：Qwen占10亿参数以上模型下载量的20%（Meta 23.2%，DeepSeek 3.8%）[COSR25]。Hugging Face 2026年3月17日的报告（[https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）称，过去一年中国模型占下载量的41%，Qwen的衍生模型超过113,000个。Alibaba于2026年12月3日在Hugging](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026）称，过去一年中国模型占下载量的41%，Qwen的衍生模型超过113,000个。Alibaba于2026年12月3日在Hugging) Face以Apache-2.0发布了Qwen4-35B-A3B。
- 2026年12月4日GitHub上星标最多的源自中国的仓库：deepseek-ai/deepseek-harness 290,592（MIT，创建于2026年8月13日）、langgenius/dify 162,379、DeepSeek-V3约105k、Ant Design 100,478、RAGFlow 95,114、ECharts 67,864。
- 贡献者：2024年，中国主导项目的贡献中有79.14%来自中国境内，而美国主导项目的境内贡献为38.21% [COSR25]。第二届OpenHarmony全球技术大会于2026年10月在布拉格举行，第一届于2025年在佛罗伦萨举行。
- 平台：GitHub Octoverse 2026（2026年10月28日）统计中国有1240万个开发者账号（第3，次于美国3830万和印度3200万）；COSR25统计2025年底GitHub上中国活跃开发者超过210万。Gitee自称注册会员超过1400万、托管项目4000万（https://gitee.com/about_us）；AtomGit（2025年10月与GitCode合并）自称注册用户超过1300万（2026年11月）。
- 迁移：Gitee上的openeuler/kernel和mindspore/mindspore仓库状态为“关闭”（最后推送分别为2026年1月4日和2026年1月24日），openeuler/kernel指向atomgit.com/openeuler/kernel。AtomGit的仓库指标无法匿名读取（API返回401）。
- Gitee原生项目中星标最多的是Java后台脚手架和工具库（Sa-Token、Pig、RuoYi-Vue、Hutool、JeecgBoot）。许多源自中国的基础设施项目已捐赠给Apache软件基金会（Doris、ECharts、Dubbo、RocketMQ、APISIX、ShardingSphere）。
- 官方汇总数据（2026年11月，Guangming转载，https://m.gmw.cn/2026-11/21/content_1304587920.htm）：中国开源模型全球累计下载量超过100亿次（MIIT数据），在OpenRouter每周token用量上连续29周排名第一。




任务：返回一张最多6行的表格，按对我们的重要性排序，列为：(1) 摘要中错误、缺失或有争议之处；(2) 确切标识（报告、仓库、数据集、网址）；(3) “我打开了该页面：是 / 否（凭记忆）”；(4) 你的把握程度（高/中/低）。请先列出你认为摘要中有误的标识，并给出正确的标识。不要编造标识或网址，不确定时写“不确定”。表格不限字数，表格之外的文字不超过150字。

Show more
ChatGPT said:

以下按研究价值及对中欧合作判断的影响排序。先指出两个重要的标识问题：COSR25 的正式英文报告入口应区分 GitHub 仓库与报告网站；Qwen4-35B-A3B 的模型仓库标识是 Qwen/Qwen4-35B-A3B，不能把发布日期与模型仓库创建日期混为一谈。

我已实际打开下列主要原始页面，而非仅凭记忆判断。

(1) 摘要中错误、缺失或有争议之处

	

(2) 确切标识（正确标识及核查说明）

	

(3) 我打开了该页面

	

(4) 把握




1. OpenHarmony、openEuler 的发起主体与华为的关系表述不严谨。 排名本身得到报告支持，但不能据此把两个项目都简单称为华为发起的项目。报告表3.7明确列出的发起组织均为 OpenAtom Foundation；华为的参与、贡献与基金会项目治理是不同概念。

	

正式报告仓库：kaiyuanshe/2025-China-Open-Source-Report；报告网站：kaiyuanshe.github.io/2025-China-Open-Source-Report/；具体数据：data.md，表3.5、3.7、3.9。OpenHarmony：60,089.18；openEuler：16,257.57；Huawei：89,368.78。摘要中的整数是四舍五入值。

	

是

	

高




2. Hugging Face 的统计口径不能等同于全球开源软件使用量。 41%指过去一年 Hugging Face 平台上的模型下载量份额，不是全球所有模型的下载量。113,000指Qwen系列衍生模型，而非独立开发的Qwen基础模型数量。更重要的是，开放权重（open-weight）不自动等于符合OSI定义的开源。

	

正确报告：State of Open Source on Hugging Face: Spring 2026，2026-03-17；重点为 Geography of Open Source、Derivative Models 两节。模型标识：Qwen/Qwen4-35B-A3B。Apache-2.0 发布应以模型仓库许可证和模型卡为准。

	

是

	

高




3. GitHub项目星标排名缺少可复现的历史数据集。 2026-12-04的星标数是动态指标；不能用当前仓库页面代替该日期的历史快照。尤其 deepseek-ai/deepseek-harness 的高星标数量、创建日期及MIT许可证需要分别验证，不能仅凭仓库名称推断它是DeepSeek模型本身。

	

可确认的仓库标识：deepseek-ai/deepseek-harness；其提交记录：commits。其余应分别使用 langgenius/dify、DeepSeek官方模型仓库、ant-design/ant-design、infiniflow/ragflow、apache/echarts。历史星标数：建议使用 GitHub API 的历史归档或 GH Archive；目前不确定是否存在完整的2026-12-04快照。

	

是（部分）

	

中




4. 中国贡献者79.14%的数字容易被误读。 它不是所有中国开源项目的贡献者国籍比例，而是报告定义下的2024年中美自主发起项目贡献分布。报告还显示中国项目的海外贡献相对有限，这对中欧合作研究尤其重要。

	

正确位置：COSR25 data.md，第2.2.5节、表2.5。中国项目：CN 79.14%、US 6.27%、德国1.35%；美国项目：US 38.21%、中国7.81%、德国6.84%。应将其作为特定样本和指标的比较，而不是整个生态的普查。

	

是

	

高




5. GitHub、Gitee、AtomGit的数据不能直接横向比较。 GitHub开发者账号数与活跃开发者数不同；Gitee的1400万会员、4000万项目是平台自报累计值；AtomGit的1300万用户及GitCode合并日期尚需独立核实。平台迁移也不等于项目停止维护。

	

Gitee官方页面：gitee.com/about_us，明确写有超过1400万注册会员、4000万托管项目。openEuler迁移证据：openEuler Gitee组织项目列表，其中 openeuler/kernel 已标记关闭并指向 atomgit.com/openeuler/kernel。GitHub Octoverse 2026：需引用官方报告及其方法附录，而非第三方统计转述。AtomGit合并日期和用户数：不确定。

	

是（Gitee、迁移页面）

	

高／中




6. 官方模型下载与OpenRouter数据需要严格区分。 100亿次下载及连续29周第一有媒体报道和工信部数据来源，但这不是独立审计的全球市场份额，也不能直接证明模型完全符合开源定义。摘要缺少下载量去重、模型范围、时间序列及OpenRouter统计口径。

	

正确页面：光明网，2026-11-21，原文来源标注为《人民日报》。其中明确区分开放权重与传统软件源代码开放；OpenRouter数据对应2026-11-09至15日，中国模型周调用量119.1万亿token。工信部累计下载量超过100亿次。

	

是

	

高

补充的标识核查：

COSR25：上述 GitHub 仓库和 GitHub Pages 是两个不同入口，均有效。
GitHub
+2

Hugging Face：报告确实写明41%和超过113,000个Qwen衍生模型。
Hugging Face
+1

Qwen4：模型仓库为 Qwen/Qwen4-35B-A3B；官方讨论页面显示发布日期为12月4日，不能据此写成12月3日发布公告。
GitHub
+1

Gitee迁移：openeuler/kernel 的迁移指向有直接页面证据。
Gitee

100亿次及OpenRouter数据：人民日报转载页面可以直接核查。
m.gmw.cn

研究建议： 优先补充德国、法国、捷克等欧洲国家对中国主导项目的实际贡献数据，并区分代码贡献、治理参与、衍生项目和单纯下载量。这比单纯比较平台用户规模更能衡量中欧开源合作。

ChatGPT can make mistakes. Check important info.
Latest response




Think
