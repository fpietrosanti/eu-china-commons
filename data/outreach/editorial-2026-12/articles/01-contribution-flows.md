---
id: 01-contribution-flows
outlet: Tech Policy Press
outlet_status: open (accepts completed drafts only; exclusive; unpaid)
language: en
words: 962
ai_rule_of_outlet: "We do not accept contributions that are substantially or completely composed by generative AI tools and ask that contributors disclose their use in generating any material." (https://techpolicy.press/contributor-guidelines/)
ai_compliance: Fabio must rewrite every sentence by hand in his own words; this draft is a structure and fact base only and must not be submitted as written. Disclose any AI use in generating material as the outlet asks (research, data sums and figure drawing were AI-assisted); do not submit AI-composed prose. Disclose affiliation (Associazione Hermes) and any relevant funding in the draft itself.
state: draft-for-rewrite
alternative_outlets: Opensource.com (check it is live first), Hacker Noon (low fit), a Linux Foundation Europe or OpenForum Europe blog if listed in outlets.json
---

# Counting the code that crosses between Europe and China

*In 2025 EU developers sent 21,241 contributions to China-owned repositories and 8,146,063 to US-owned ones. The EU open source strategy could track that gap in both directions.*

In 2025, developers located in the European Union sent 21,241 git pushes and pull requests to open-source repositories owned in China. In the same year they sent 8,146,063 to repositories owned in the United States. That is a ratio of about one to 383. The figures come from [GitHub's Innovation Graph](https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv) (release of 28 October 2026); the annual sums are my own addition of four quarterly rows.

Two cautions before anything else. The Innovation Graph places developers by IP address and repositories by the location of their maintainers, and [its datasheet](https://raw.githubusercontent.com/github/innovationgraph/main/docs/datasheet.md) says VPNs distort the numbers and that cross-economy counts are a lower bound. And a push is not a measure of importance: one patch to a kernel can matter more than a thousand commits to a hobby project. The numbers show where activity goes. They do not show what it is worth.

*Disclosure: I write for Associazione Hermes, which publishes the Europe-China Digital Commons Observatory where these figures were compiled.*

## A second dataset says the same

A different measurement, with a different method, points the same way. The China Open Source Annual Report 2025, published by the volunteer community [KAIYUANSHE](https://github.com/kaiyuanshe/2025-China-Open-Source-Report) with data work by X-lab, weights contributions by OpenRank and locates developers by the country on their profile. KAIYUANSHE reports that 79.1 percent of the contribution to China-led projects comes from developers in China, and describes the pattern as "build it yourself, use it yourself". From the report's table, EU countries among the top ten sources supply at least 3.2 percent of contributions to China-led projects and at least 14.6 percent to US-led ones. Our calculation on that table: Europe puts about 45 times more weighted work into US-led projects than into Chinese ones.

Two datasets, two ways of locating people, one conclusion: Europeans are close to absent from projects led from China. I rate the KAIYUANSHE figures one level below the GitHub ones, because they come from a single report that I have not been able to reproduce. Our [chapter on the flows](https://github.com/fpietrosanti/eu-china-commons/blob/main/docs/CONTRIBUTION-FLOWS.md) lists the sources and the arithmetic.

## It is not a shortage of developers

Europe does not lack people who write code. The WIPO Global Innovation Index team, with GitHub, [reports](https://www.wipo.int/en/web/global-innovation-index/w/blogs/2026/software-collaboration-hits-5-billion-github-commits) that Europe and Northern America together accounted for close to 80 percent of global GitHub commits in 2019 and about 60 percent in 2025. A peer-reviewed [CIKM 2025 study](https://hehao98.github.io/files/2025-github-graph.pdf) of Innovation Graph data places the Netherlands, Germany and France in the core of the global collaboration network. European developers already work with everyone. They mostly do not work in China-led projects.

## The reasonable objection

The gap has ordinary explanations, and some are good ones. Many Chinese projects are written, documented and discussed in Chinese, on platforms such as Gitee and AtomGit that few Europeans use. Developers go where their employers' users are. China-led projects may simply not need outside help in the way a global infrastructure project does. And the traffic is not one-way blindness: KAIYUANSHE reports that China is the largest foreign contributor to US-led projects, at 7.8 percent. Chinese developers do contribute to the shared layers of the world's software.

The reverse flow is thin too. Developers in China sent 11,760 pushes and pull requests to EU-owned repositories in 2025, 0.26 percent of all foreign collaboration into them. The EU sent China about 1.8 times what it received. Germany and China were close to balanced, with 6,058 against 5,602. The trend is not kind: EU-to-China activity peaked at 47,164 in 2021, and China-to-EU activity fell 70 percent between 2020 and 2025. The second quarter of 2026 shows a jump of 64 percent and 115 percent respectively, but GitHub also reports a general acceleration in cross-border work, and one quarter is not a trend.

![Two-panel bar chart](01-contribution-flows.svg)

## What stands in the way, and what could change

The obstacles are real: language, platform access, differing legal and security-review regimes on both sides, and the plain fact that no one is paid to build these bridges. Nothing here suggests that contributions should flow regardless of review. Code that enters a project should be checked under the project's own rules, whoever sends it.

But a baseline is a starting point, not a verdict. The European Commission's [Communication on tech sovereignty, with the EU Open Source Strategy](https://ec.europa.eu/newsroom/dae/redirection/document/129100) (COM(2026) 503, 3 June 2026) notes that open-source building blocks are mostly maintained through foundations, with US and Chinese big tech providing a massive share of the funding and contributions. Its [Annex I](https://ec.europa.eu/newsroom/dae/redirection/document/129101) sets out a monitoring framework of 14 indicators, on calls, maintenance, procurement, stewards, standardisation, reuse in partner countries, skills and downloads. On my reading, none of them measures cross-border contribution flows or EU participation in projects led from outside the EU.

Our proposal is to add three. First, the share of EU developers' contribution that goes to projects led from outside the EU, by country of the project's lead. Second, EU-to-China and China-to-EU collaboration, in both directions, using the Innovation Graph's quarterly figures, which are free and need no new data collection. Third, the flow inside named shared layers, starting with the Linux kernel, where changesets by employer are already published for each release. The Commission says it will review progress annually with Member States; that review is where such indicators would be useful.

We are now recomputing the full country-by-project-origin matrix from OpenDigger event data, including EU-led projects, which no published dataset yet covers. Code and data will be public so anyone can correct them. The next Innovation Graph release will show whether the 2026 rise holds.

## Figure

- File: `01-contribution-flows.svg` (PNG: `01-contribution-flows.png`)
- Alt text: Two bar charts. Panel A: EU developers sent 8,146,063 pushes and pull requests to US-owned repositories in 2025 and 21,241 to China-owned ones, a ratio of about 1 to 383. Panel B: between the EU and China, 21,241 went from the EU to China-owned repositories and 11,760 from China to EU-owned ones.
- Caption: Cross-border git pushes and pull requests, 2025. Source: GitHub Innovation Graph, economy_collaborators.csv, release of 28 October 2026; annual sums are the author's calculation. IP-based location is a lower bound.

## Bio line

Fabio Pietrosanti is with Associazione Hermes, which publishes the Europe-China Digital Commons Observatory. (To be confirmed by Fabio.)

## Fact sheet

| claim | value | source URL | level | file in repo |
|---|---|---|---|---|
| EU to China-owned repos, 2025 | 21,241 pushes and PRs (re-summed from the CSV on 15 Dec 2026) | https://raw.githubusercontent.com/github/innovationgraph/main/data/economy_collaborators.csv | A (sums ours) | docs/CONTRIBUTION-FLOWS.md |
| EU to US-owned repos, 2025 | 8,146,063; ratio about 1:383 | same | A (sums ours) | docs/CONTRIBUTION-FLOWS.md |
| China to EU-owned repos, 2025 | 11,760; 0.26% of foreign collaboration into EU-owned repos; EU sent 1.8x | same | A (sums ours) | docs/CONTRIBUTION-FLOWS.md |
| DE to CN / CN to DE, 2025 | 6,058 / 5,602 | same | A (sums ours) | docs/CONTRIBUTION-FLOWS.md |
| EU to CN peak 2021; CN to EU 2020 to 2025 | 47,164 in 2021; 39,181 to 11,760 (-70%) | same | A (sums ours) | docs/CONTRIBUTION-FLOWS.md |
| Q2 2026 vs Q2 2025 | EU to CN +64% (9,140 vs 5,566); CN to EU +115% (6,249 vs 2,903) | same | A (ours) | docs/CONTRIBUTION-FLOWS.md |
| General cross-border acceleration | outbound collaboration +16% Q4 2025 to Q1 2026 | https://github.blog/news-insights/policy-news-and-insights/q1-2026-innovation-graph-update-open-source-collaboration-is-accelerating-worldwide/ | A | docs/CONTRIBUTION-FLOWS.md |
| IP location caveats, lower bound | VPNs distort; lower bound | https://raw.githubusercontent.com/github/innovationgraph/main/docs/datasheet.md | A | docs/CONTRIBUTION-FLOWS.md |
| China-led projects: share from China | 79.1%; "build it yourself, use it yourself" | https://github.com/kaiyuanshe/2025-China-Open-Source-Report | C | docs/CONTRIBUTION-FLOWS.md; docs/KAIYUANSHE-CORPUS.md |
| EU27 top-10 share, China-led / US-led | at least 3.2% / at least 14.6% | same | C | data/external/kaiyuanshe/derived/contribution-flows-2025.tsv |
| Europe to US-led vs China-led | about 45x (45,891 vs 1,022) | same, our arithmetic | C (ours) | docs/CONTRIBUTION-FLOWS.md |
| China share of contribution to US-led projects | 7.8%, largest foreign contributor | same | C | docs/CONTRIBUTION-FLOWS.md |
| Europe + N. America share of GitHub commits | close to 80% (2019), about 60% (2025) | https://www.wipo.int/en/web/global-innovation-index/w/blogs/2026/software-collaboration-hits-5-billion-github-commits | A | docs/CONTRIBUTION-FLOWS.md |
| Core of collaboration network: NL, DE, FR | Xu et al., CIKM 2025 | https://hehao98.github.io/files/2025-github-graph.pdf | B | docs/CONTRIBUTION-FLOWS.md |
| COM(2026) 503, 3 Jun 2026: big tech "massive share" of funding and contributions | quote checked in archived PDF | https://ec.europa.eu/newsroom/dae/redirection/document/129100 | A | docs/CONTRIBUTION-FLOWS.md |
| Annex I: 14 KPIs, none on cross-border flows | our reading | https://ec.europa.eu/newsroom/dae/redirection/document/129101 | A (reading ours) | docs/CONTRIBUTION-FLOWS.md |
| Kernel changesets by employer published each release | LWN tables | see docs/CONTRIBUTION-FLOWS.md I6 | B | docs/CONTRIBUTION-FLOWS.md |

## Pitch e-mail

Not needed: Tech Policy Press states "we only consider completed drafts for submission; we are generally unable to respond to pitches". Send the finished draft (Google Doc with edit access) to contributions@techpolicy.press, with a cover e-mail confirming the piece is exclusive to Tech Policy Press. Nothing has been sent.

## Open points for Fabio

- Rewrite by hand; the outlet bars substantially AI-composed text and asks for disclosure of AI use in generating material.
- Confirm the disclosure line, the bio and whether any funding needs declaring; I could not verify either.
- The "Europe has the developers" paragraph uses Europe plus Northern America combined (WIPO), not Europe alone; I did not find a Europe-only figure and dropped a "large share of the world's code" claim.
- The KAIYUANSHE figures are level C and I did not re-open the report; consider checking Table 2-5 yourself.
- The third proposed indicator (kernel) rests on LWN tables (level B); decide whether to keep it.
- Check the Innovation Graph for a release after 28 Oct 2026 before submitting.
- US-centric audience: decide if the opening should mention the US comparison less.
