# 代码与数据存放在哪里：GitHub、Gitee 和 AtomGit

中欧数字公地观察站在三个代码平台上公开开发，让各地的贡献者可以在自己熟悉的环境里参与。内容相同、许可相同、历史相同。

| 平台 | 地址 | 适合谁 |
|---|---|---|
| **GitHub**（主仓库） | https://github.com/fpietrosanti/eu-china-commons | 欧洲及其他地区的贡献者；保存完整的来源档案 |
| **Gitee（码云）** | https://gitee.com/fpietrosanti/eu-china-commons | 中国大陆的贡献者 |
| **AtomGit** | https://atomgit.com/fpietrosanti/eu-china-commons | 中国开源社区（开放原子）的贡献者 |

## 三个仓库如何保持同步
- **GitHub 是主仓库。** 所有改动先到 GitHub，或最终被复制回 GitHub。
- **GitHub 到 Gitee 和 AtomGit：** 自动、定期。GitHub 上每个新提交都会复制到另外两个平台。
- **Gitee 和 AtomGit 到 GitHub：** 请在您使用的平台上提交合并请求（PR）。维护者在该平台审核；通过后，改动会以您的名字作为作者复制回 GitHub，再由 GitHub 同步给另一个平台。审核始终由人完成。
- **冲突：** 如果同一处在两个平台上都被修改，由维护者决定。
- **许可：** 文本和数据采用 CC BY 4.0，代码采用仓库中注明的许可。

## 不同步的内容
- 议题（Issue）、PR 讨论、评论、星标和关注者只保留在产生它们的平台。
- 个别超大文件可能只在 GitHub 上完整保存。在 Gitee 和 AtomGit 上，该文件只是一段简短说明和指向完整文件的链接。目前涉及 `sources/archive/sfj.beijing.gov.cn-bdd1976851.agent.pdf`（110 MB，超过中国平台的单文件限制）：请到 GitHub 的同一路径打开。

## 如何参与
1. 选择您能访问的平台，阅读仓库中的贡献指南。
2. 修正或补充来源、更正数字、翻译或审阅章节：每个论断都需要来源（见[研究方法](../../research/methodology/)）。
3. 提交 PR（或 Issue），也可以发邮件到 contact@eu-china-commons.eu。

## 如果某个平台无法访问
每个仓库都包含相同的章节、数据和工具。如果在您所在的地方无法打开其中一个，请使用另一个。网站 https://eu-china-commons.eu 始终是最新发布版本。
