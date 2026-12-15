---
id: 02-open-weights
outlet: Hacker Noon
outlet_status: open (account at app.hackernoon.com/new; editor review, median 3-5 business days; writer guide not read because robots.txt blocks it)
language: en
words: 833
ai_rule_of_outlet: unknown (not found in outlets.json; the writer guide was not readable). Treat as "human-written only" until checked.
ai_compliance: Fabio must rewrite every sentence by hand; do not declare AI use unless the Hacker Noon writer guide requires a declaration, in which case declare honestly that research and drafting support was AI-assisted. Read the guide at app.hackernoon.com before submitting.
state: draft-for-rewrite
alternative_outlets: Opensource.com (Red Hat; possibly dormant, newest articles May 2023, confirm it is live); a LinkedIn article on the Observatory page
---

# Two open licences, one shared test set: a cheap way for European and Chinese models to start cooperating

*EuroLLM and Qwen are both Apache-2.0. DeepSeek-R1 is MIT. A public multilingual benchmark in Chinese and EU languages would cost little and give both sides a common yardstick.*

On 5 December 2025 a model called EuroLLM-22B-Instruct appeared on Hugging Face. Its [model card](https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512) lists 35 languages, including the 24 official languages of the EU and Chinese, and an Apache-2.0 licence. Two days short of a year later, on 3 December 2026, Alibaba's Qwen team published [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), also Apache-2.0. I read both licence fields from the Hugging Face API on 15 December 2026.

The licences match. The question I want to raise is what that match makes possible.

*Disclosure: I write for Associazione Hermes, which publishes the Europe-China Digital Commons Observatory, a research project on cooperation between the two on open digital infrastructure. We are not affiliated with any model developer named here.*

## What the licences say, and what they do not

Here is what I checked, model by model, because a licence is a property of a release and not of a family:

- [EuroLLM-22B-Instruct-2512](https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512): Apache-2.0, created 5 December 2025. The card names a consortium of universities and companies from Portugal, the UK, France, the Netherlands and elsewhere, with EU funding.
- [Qwen3-235B-A22B](https://huggingface.co/Qwen/Qwen3-235B-A22B): Apache-2.0, created 27 April 2025.
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B): Apache-2.0, created 3 December 2026. The Observatory's notes record 214,555 downloads by 10 December.
- [DeepSeek-R1](https://huggingface.co/deepseek-ai/DeepSeek-R1): MIT, created 20 January 2025. Its distilled variants inherit the licences of their base models, which include Qwen's Apache-2.0 and the Llama licences.

That last point is why I do not write "all Chinese models are Apache or MIT". They are not, and the Qwen3 code repository on GitHub, at our last check on 4 December, showed no detected licence. Read each card.

I also leave one project out of the comparison. [OpenEuroLLM](https://openeurollm.eu/), the EU-funded effort to build open European models, has a €20.6 million envelope for February 2025 to January 2028, according to the [Commission](https://digital-strategy.ec.europa.eu/de/news/pioneering-ai-project-awarded-opening-large-language-models-european-languages). The project page I read states no licence, so I will not claim one for it.

An open-weight release also is not open data. The DeepSeek-R1 card gives the weights and the code, not the training corpus, and the same holds for most models in this table. You can run, inspect, fine-tune and redistribute the weights. You cannot reproduce how they were made.

## Why the licence match matters

Open weights under a permissive licence mean that anyone can adapt the model without asking. That is the working meaning of sovereignty in our manifesto: understand, maintain, adapt, fork. It is already happening at scale. Hugging Face's [State of Open Source report](https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026) (17 March 2026) says Chinese models took 41 percent of downloads over the past year and that Qwen has more than 113,000 derivative models. The KAIYUANSHE [China Open Source Report](https://github.com/kaiyuanshe/2025-China-Open-Source-Report) puts Qwen at 20 percent of downloads of models above one billion parameters, behind Meta at 23.2 percent and ahead of Mistral at 6.8 and DeepSeek at 3.8.

I found no count of how many of those derivatives are European. That is a gap, and a modest one to fill.

## The objection

A shared licence is not shared interest. These models are built by companies and consortia that compete, under governance their users do not control, and each side has reasons to be careful about the other's technology. A European public body will not adopt a model because its licence is permissive. Evaluation is not neutral either: benchmark sets leak into training data, and a test built by one team tends to flatter models trained like its builder's.

Those are arguments for doing the evaluation openly, not against doing it.

## A small first step

Our proposal is a shared, public evaluation: a test set in Chinese and the EU languages, a published protocol, and results released as open data for any model whose weights can be downloaded. Nobody has to merge teams, share a training run or sign a treaty. A university group in Lisbon and one in Hangzhou can each run the same protocol on their own hardware and compare the logs.

It is cheap for a reason. The expensive parts, training the models, have already been paid for, on both sides, and released. What is missing is a common yardstick that covers a language pair no current leaderboard treats as the main case. EuroLLM lists Chinese as a supported language; whether it and Qwen perform well in each other's languages is exactly what such a test would show. This is a proposal of ours; no one has agreed to it.

Compete above, cooperate below: the models stay competitors. The measuring stick belongs to everyone.

If you run evaluations for a research group or a model team, tell us which protocols you already trust and where a Chinese-language and EU-language test set would not be fair. We will publish the first draft protocol, with the corrections, at the Observatory's repository.

## Figure

- File: `02-open-weights.svg` (PNG: `02-open-weights.png`)
- Alt text: Timeline of four open-weight model releases by Hugging Face creation date. DeepSeek-R1, MIT, 20 January 2025. Qwen3-235B-A22B, Apache-2.0, 27 April 2025. EuroLLM-22B-Instruct, Apache-2.0, 5 December 2025. Qwen4-35B-A3B, Apache-2.0, 3 December 2026. A grey box notes that OpenEuroLLM states no licence on its project page.
- Caption: Licence and creation date of four open-weight releases, read from the Hugging Face API on 15 December 2026. Other variants of each family may differ.

## Bio line

Fabio Pietrosanti is with Associazione Hermes, which publishes the Europe-China Digital Commons Observatory. (To be confirmed by Fabio.)

## Fact sheet

| claim | value | source URL | level | file in repo |
|---|---|---|---|---|
| EuroLLM-22B-Instruct-2512 licence, languages | Apache-2.0; 35 languages incl. 24 official EU and Chinese; created 2025-12-05 (API re-read 15 Dec 2026) | https://huggingface.co/utter-project/EuroLLM-22B-Instruct-2512 | A | data/catalogue-verified.json (eu-eurollm) |
| Qwen3-235B-A22B licence | Apache-2.0; created 2025-04-27; "licence verified for this model only" | https://huggingface.co/Qwen/Qwen3-235B-A22B | A | data/catalogue-verified.json (cn-qwen) |
| Qwen4-35B-A3B | Apache-2.0; created 2026-12-03; 214,555 downloads by 10 Dec 2026 | https://huggingface.co/Qwen/Qwen4-35B-A3B | A | docs/CN-OSS-LANDSCAPE.md |
| DeepSeek-R1 licence | MIT; created 2025-01-20; distilled variants inherit base licences; open weights, not open data | https://huggingface.co/deepseek-ai/DeepSeek-R1 | A | data/catalogue-verified.json (cn-deepseek) |
| QwenLM/Qwen3 GitHub repo: no licence detected (4 Dec 2026) | no licence detected | https://api.github.com/orgs/QwenLM/repos?sort=pushed&per_page=15 | A | docs/CN-OSS-LANDSCAPE.md |
| OpenEuroLLM envelope | EUR 20.6M, 2025-02 to 2028-01 (committed envelope); licence not stated on project page | https://digital-strategy.ec.europa.eu/de/news/pioneering-ai-project-awarded-opening-large-language-models-european-languages ; https://openeurollm.eu/ | A | docs/FUNDING-COMPARISON.md; data/catalogue-verified.json (eu-openeurollm) |
| Download shares of models above 1B parameters | Meta 23.2%, Qwen 20%, Mistral 6.8%, DeepSeek 3.8% | https://github.com/kaiyuanshe/2025-China-Open-Source-Report | A (original read, per landscape note) | docs/CN-OSS-LANDSCAPE.md |
| Chinese models 41% of downloads; Qwen over 113,000 derivatives | Hugging Face, 17 Mar 2026 | https://huggingface.co/blog/huggingface/state-of-os-hf-spring-2026 | A | docs/CN-OSS-LANDSCAPE.md |
| No data found on European derivatives of Chinese models | search result: nothing | n/a | n/a | docs/CONTRIBUTION-FLOWS.md (Not found) |
| Shared multilingual evaluation | our proposal; nobody has agreed | n/a | proposal | docs/LINKEDIN-EDITORIAL-PLAN.md (weeks 8, 10) |

## Pitch e-mail

Not needed: Hacker Noon takes submissions through an account (app.hackernoon.com/new) and an editor reviews them. Nothing has been submitted.

## Open points for Fabio

- Rewrite by hand; read the Hacker Noon writer guide (blocked to our crawler) for AI rules, length, and any limit on self-promotion before submitting.
- Dropped: any licence claim for OpenEuroLLM (not stated on the page checked; catalogue says so too) and any claim that Qwen covers EU languages (no source in the repository).
- The licence and creation dates were re-read live from the Hugging Face API; the Hugging Face "created" date is the repository creation date, not necessarily the release announcement.
- Check the Llama-licence remark: the catalogue says distilled R1 variants inherit "Llama 3.1/3.3" licences; I did not read those licence texts and do not characterise them.
- Decide whether the "cheap" claim needs any cost figure; none is in the repository, so it is stated as our judgement.
- Fit is rated 2 of 5 for Hacker Noon (vendor-heavy audience, reach unevidenced); Opensource.com is the alternative if confirmed live.
