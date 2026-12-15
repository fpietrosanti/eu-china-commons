---
id: 08-risc-v-and-the-open-bridge
outlet: Hacker Noon
outlet_status: open (anyone can submit through an account at app.hackernoon.com/new; an editor reviews; median review 3-5 business days; writing is free)
language: en
words: 808
ai_rule_of_outlet: "unknown": outlets.json records ai_policy "unknown" for Hacker Noon; the writer guide and /p/write are disallowed by robots.txt and were not read. Help-page quote: "Absolutely! Publishing on HackerNoon is free and will always be for writers." and "not all submitted stories are published - an editor will look".
ai_compliance: No AI rule was read. Before submitting, open the writer guide yourself in a browser, check its AI and self-promotion rules, and declare AI-assisted research and figure drawing if it asks. Rewrite every sentence by hand in your own words; this draft is a structure and fact base only.
state: draft-for-rewrite
alternative_outlets: Opensource.com (opensource.com/participate; may be dormant: newest articles on its home page are from May 2023 and the writer-process page returned 404; confirm it is live before using it; it is the better topical fit if live)
---

# RISC-V and the open bridge: where European and Chinese engineers already meet, and where they do not

*One operating system has a European project built on a Chinese code base. Two RISC-V processor projects, one in Barcelona and one in Beijing, have no documented link. An inventory.*

The DARE project is coordinated by the Barcelona Supercomputing Center. It has 38 partners in 13 countries and, according to EuroHPC, up to EUR 120 million from the EU, matched by co-funding from participating states. It starts with one processor and two accelerators based on RISC-V, plus a RISC-V software stack for high-performance computing and AI.

In China, XiangShan is an open-source high-performance RISC-V processor written in Chisel and licensed under Mulan PSL v2. Its copyright holders are the Institute of Computing Technology of the Chinese Academy of Sciences, the non-profit BOSC and Peng Cheng Laboratory.

Our catalogue lists no Chinese partner in DARE and no foreign contributor to XiangShan. That is not the same as none. It means nobody has published a list we could read. Both teams implement the same open instruction set, and the closest thing to a shared institution is its steward, RISC-V International, which moved its incorporation to Switzerland in March 2020 and counts Chinese and non-Chinese companies among its members. We found no breakdown of members by region.

"Open hardware and open operating systems are where engineers meet" is easy to say. Here is what the record shows.

## One bridge with a name

It is Eclipse Oniro. The Eclipse Foundation, headquartered in Brussels, runs Oniro as a working group under a charter. The project was established through collaboration between Eclipse and China's OpenAtom Foundation, and it builds on and extends OpenHarmony, the operating system OpenAtom hosts. Eclipse describes the aim as a route for Western device makers to adopt OpenHarmony.

The base is large. In the China Open Source Annual Report 2025, which we read at source, OpenHarmony has an OpenRank of 60,089, the highest of any project worldwide in 2025, about 1.5 times the score of Azure. OpenAtom's other flagship, openEuler, ranks tenth.

The people have met in person. In May 2026 an OpenHarmony Tech Forum took place in Paris alongside GOSIM 2026, with speakers from Huawei, the OpenAtom OpenHarmony technical steering committee, the Eclipse Oniro project and Shanghai Jiao Tong University. That is a European venue for a Chinese-hosted project, with European and Chinese speakers on one programme.

## What the numbers do not show

The same report holds the limit. In 2024, 79.14% of contributions to China-led projects came from inside China, against 38.21% domestic contributions for US-led ones. That is an inference from one report, not a law, but it suggests Europeans have few working ties to these code bases, and the reverse likely holds too. Oniro's scale is not quantified anywhere we found. We do not know how many European contributors work on OpenHarmony, or how much of Oniro's code goes back upstream.

Other things stand in the way. OpenHarmony was seeded by Huawei, and Huawei's role in Oniro is not stated on the project page. Hardware and operating systems face different review questions about funding, members and who may see which code. Any joint work needs due diligence on both sides, and it needs to be public.

The RISE project, a Linux Foundation effort on the RISC-V software stack, would be a natural third bridge. We cannot say so. Its public page does not name members or confirm a European host, so it stays out of the diagram.

## What exists and what is missing

Exists, with a source: a European-hosted project on a Chinese-hosted operating system (Oniro); a conference format, the Paris forum, where both ecosystems share a stage; a neutral steward for the instruction set in Switzerland; and two open RISC-V efforts whose documentation is open to read.

Missing, or not documented:

- Any joint project, shared repository or named contributor between DARE and XiangShan, or between their ecosystems.
- Contributor counts by country for XiangShan and for DARE's open outputs. DARE's licence terms for its outputs are also not stated on the pages we read.
- A hardware track in the places where software engineers already meet. The Paris forum was about OpenHarmony.
- Public figures for Oniro: contributors, downstream products, upstreamed patches.

## A cheap next step

Our proposal is small. First, ask both teams to publish contributor statistics by country of employer, which costs an afternoon with the git history and would replace "not documented" with a number. Second, ask the GOSIM organisers, or any open-source conference with European and Chinese audiences, to host a RISC-V hardware track in 2027 with DARE, XiangShan and RISC-V International on one agenda, and to publish the programme and attendee affiliations. If neither team answers, the inventory above is the baseline to check against next year.

## Figure

- File: `08-risc-v-and-the-open-bridge.svg` (PNG: `08-risc-v-and-the-open-bridge.png`)
- Alt text: A diagram in two rows with Europe on the left, shared bodies in the middle and China on the right. Top row, hardware: DARE (EuroHPC, BSC; 38 partners, 13 countries), RISC-V International (Swiss association since March 2020) and XiangShan (ICT-CAS, BOSC) are joined by thin grey lines labelled "same open ISA"; a dashed orange arc between DARE and XiangShan says "no joint project or contributor link documented". Bottom row, operating system: the Eclipse Foundation, Eclipse Oniro and OpenAtom / OpenHarmony are joined by thick blue lines labelled "hosts" and "co-established". A note lists what is not shown because it is not verified.
- Caption: Documented and undocumented links between European and Chinese open RISC-V and OpenHarmony work. Entries come from the verified catalogue only; dashed means no link found, not that none exists. Sources: data/catalogue-verified.json, docs/CN-OSS-LANDSCAPE.md, Eclipse Foundation blog.

## Bio line

Fabio Pietrosanti is with Associazione Hermes, which publishes the Europe-China Digital Commons Observatory. (To be confirmed by Fabio.)

## Fact sheet

| claim | value | source URL | level | file in repo |
|---|---|---|---|---|
| DARE: coordination, scale, funding | coordinated by BSC; 38 partners, 13 countries; up to EUR 120 million from EuroHPC JU (Horizon Europe) matched by co-funding from participating states; one processor and two accelerators on RISC-V plus a RISC-V HPC and AI software stack (archived page read) | https://eurohpc-ju.europa.eu/advancing-european-sovereignty-hpc-risc-v-2025-03-06_en | A | data/catalogue-verified.json (eu-dare-riscv); sources/archive/eurohpc-ju.europa.eu-d213c4a7c4.html |
| DARE Chinese participants / output licence | none documented / not stated | https://bsc.es/research-and-development/projects/dare-fpa-digital-autonomy-risc-v-europe | A (absence) | data/catalogue-verified.json |
| XiangShan: licence, holders | Chisel; Mulan PSL v2 (docs CC-BY-4.0); copyright ICT-CAS 2020-2026, BOSC 2021-2026, Peng Cheng Laboratory 2020-2022 | https://github.com/OpenXiangShan/XiangShan | A | data/catalogue-verified.json (cn-xiangshan) |
| XiangShan foreign contributors | not documented | same | A (absence) | data/catalogue-verified.json |
| RISC-V International in Switzerland | incorporation moved March 2020 per official FAQ; members include Chinese (e.g. Alibaba DAMO) and non-Chinese firms; no regional breakdown | https://riscv.org/about/faq/ | A | data/catalogue-verified.json (xx-riscv-international-swiss) |
| Eclipse Oniro | Eclipse Foundation project under a member working group; established through collaboration with OpenAtom; builds on and extends OpenHarmony; Huawei role not stated | https://oniroproject.org/ | A | data/catalogue-verified.json (eu-eclipse-oniro) |
| Eclipse HQ in Brussels | Eclipse Foundation, Brussels | https://22.merics.org/sites/default/files/2021-05/MERICS%20Primer%20Open%20Source%202021_0.pdf | B (2021 primer, not re-verified) | data/catalogue-verified.json (xx-merics-eu-cn-links) |
| OpenHarmony OpenRank | 60,089, #1 worldwide 2025, about 1.5x Azure; openEuler #10 | https://raw.githubusercontent.com/kaiyuanshe/2025-China-Open-Source-Report/main/data.md | A | docs/CN-OSS-LANDSCAPE.md |
| Domestic share of contributions | 79.14% for China-led, 38.21% for US-led projects, 2024 (checked in archived data.md) | same | A | docs/CN-OSS-LANDSCAPE.md |
| OpenHarmony Tech Forum, Paris | May 2026, alongside GOSIM 2026; speakers from Huawei, OpenAtom OpenHarmony TSC, Eclipse Oniro, Shanghai Jiao Tong University; Eclipse presents Oniro as the route for Western device makers (archived page read) | https://blogs.eclipse.org/node/9093 | A | docs/EU-CN-COOPERATION-MAP.md; sources/archive/blogs.eclipse.org-1bdd1d7b6f.agent.html |
| OpenAtom hosts OpenHarmony | OpenAtom Foundation operates OpenHarmony | https://github.com/openharmony | A | data/catalogue-verified.json (cn-openharmony, cn-openatom) |
| RISE project | Linux Foundation project on RISC-V software; members not named; European link not established | https://riseproject.dev/ | B | data/catalogue-verified.json (eu-rise-riscv) |
| Proposals: contributor statistics by country; RISC-V hardware track at a 2027 conference | our proposal | n/a | proposal | n/a |

## Pitch e-mail

Not needed: Hacker Noon takes stories through an account at app.hackernoon.com/new and an editor reviews them. If Opensource.com is used instead and is live, send a short proposal to open@opensource.com (60-120 words) after confirming that the site accepts articles. Nothing has been sent.

## Open points for Fabio

- Outlet choice: I picked Hacker Noon because it is open and free for writers; its reach is not evidenced (fit 2) and its writer guide was not readable by our tools. Opensource.com fits the topic better but may be dormant. Decide, and read the writer guide for AI and self-promotion rules before anything is sent.
- Rewrite by hand; no AI rule was read.
- I wrote "In China" for XiangShan; the catalogue does not give a city, so I did not name one.
- "Eclipse describes the aim as a route for Western device makers" paraphrases the Eclipse blog on the Paris forum; the quote is not marked as a quotation.
- "Highest of any project worldwide" and "1.5x Azure" come from the KAIYUANSHE report as summarised in docs/CN-OSS-LANDSCAPE.md (level A, original read). The 1.5x figure was not re-derived here.
- Dropped as unverified or not allowed: the XiangShan "within 8% of Arm Neoverse N2" claim (press, unverified); RISE as a node in the diagram (level B, no European link); DARE total budget of EUR 240 million (secondary press only); the Prague OpenHarmony conference of October 2026 (level C); the "100 million Huawei devices" figure (company self-report, level C); GOSIM Hangzhou and other GOSIM events (organiser and China links not verified beyond the Eclipse blog); the 4 June 2025 US congressional letter about Oniro (outside the brief's scope, and a political topic you may prefer to handle yourself); the reported reason for RISC-V International's move to Switzerland.
- I did not find any DARE-XiangShan link; if you know of one, the diagram's dashed arc must change.
- Nothing has been sent.
