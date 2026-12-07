# Grok (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/pilot-gpl-case-law-en.txt
Page: https://grok.com/c/ac1d2531-f89c-4e1c-b7e3-6043c13f6e67
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software (the digital commons). Below is a short summary of a research note that compares GPL case law in China and Europe. Please use web search if you can, and answer in English in under 700 words.

SUMMARY

China's Supreme People's Court (SPC) has decided two GPL appeals on the merits: Luohe v Fengling ((2021)最高法知民终2063号, 5 May 2023, GPLv3) and Wangjing v Yibang ((2021)最高法知民终51号, 12 Oct 2023, GPLv2). It held that "whether a developer violated GPLv2" and "whether it holds copyright" are two relatively independent questions, so a GPL violator may still sue infringers.
Chinese courts treat the GPL as a standard-form copyright licence with a condition subsequent: breach ends the licence automatically and continued use becomes infringement. German courts reached the same construction in 2004 (§158(2) BGB).
France: Entr'ouvert v Orange, Cour de cassation 5 Oct 2022 (applying CJEU C-666/18 IT Development); on remand the Paris Court of Appeal (14 Feb 2024) awarded EUR 800,000 damages plus EUR 60,000 costs.
On the copyright of a violator's own code, the SPC, the Jiangsu High Court ((2024)苏民终581号) and the OLG Karlsruhe (2021) agree that the violator keeps copyright against third parties. Nanjing (2021)苏01民初3229号 is the outlier.
Chinese GPL litigation is mainly commercial (firms against competitors; one licensor's DedeCMS mass-litigation campaign was criticised by the Wuxi court and on appeal). European enforcement is mainly community-driven (Welte, Hellwig, Stockfish, Steck v AVM).
Damages are low in both jurisdictions except for dual-licensing vendors (Entr'ouvert in France, VirtualApp in China). German courts split on damages (LG Bochum 2016, OLG Hamm 2017).

QUESTIONS

Substance: what is missing, wrong or disputed in this summary? Name specific judgments, court decisions, scholarly or official sources (with case numbers and URLs) that we should add or check. Say clearly what you are sure of and what you are not.
Mission: what do these findings mean for non-competitive EU–China cooperation on the digital commons? Which actors and instruments would you involve?
Do not invent case numbers or URLs: write "not sure" instead.
Show more
Grok
Thought for 10s

1. Substance: accuracy, gaps, and points to check

Your summary is largely accurate on the core points that have public confirmation. I am confident of the following:

Wangjing v Yibang ((2021)最高法知民终51号, judgment 12 Oct 2023, GPLv2) is correctly cited. The SPC treated the questions “whether the developer violated GPLv2” and “whether it holds copyright” as relatively independent; a GPL-related compliance issue does not automatically bar the secondary developer from suing third-party infringers. An English translation and commentary are available via the OpenAtom Foundation / ifrOSS materials.

Entr’ouvert v Orange: Cour de cassation, 5 Oct 2022 (pourvoi n° 21-15.386), applying the CJEU line from IT Development (C-666/18), held that breach of a free/open-source licence can ground a copyright-infringement action. On remand the Paris Court of Appeal (14 Feb 2024, RG 22/18071) awarded EUR 800,000 damages plus costs. This is solidly documented on the Cour de cassation site and secondary sources.

Nanjing Intermediate Court ((2021)苏01民初3229号, the “Future / Yunqingting” or similar case) is correctly identified as the outlier that treated the plaintiff’s own non-compliance with GPLv2 as defeating (or heavily limiting) its ability to enforce copyright against a downstream user for the affected portions. The SPC approach in Wangjing is understood as a corrective.

OLG Karlsruhe (27 Jan 2021, 6 U 60/20) is correctly noted for the proposition that a GPL violator does not lose copyright in its own modifications as against third parties; breach terminates the licence for the violator but does not authorise third parties to treat the modified code as freely publishable.

German construction of the GPL as a licence that ends automatically on breach (condition subsequent, § 158(2) BGB) is long-standing case law (early 2000s Munich/Hamburg line); the 2004 reference is directionally correct even if the exact first citation is not always pinned to a single reported judgment.

Damages pattern and enforcement styles (Chinese commercial / competitor suits, including the criticised DedeCMS mass-litigation campaign; European community-driven enforcement by Welte, Hellwig, Stockfish, etc.) match the public record. German courts did split on damages: LG Bochum (2016) allowed a licence-fee analogy; OLG Hamm (2017, 4 U 72/16) was far more restrictive where no dual-licensing model existed.

Points that are weaker or need checking (I am not sure):

Luohe v Fengling ((2021)最高法知民终2063号, 5 May 2023, GPLv3). I could not locate a publicly available judgment or reliable secondary report confirming the exact case number, date, parties, or holding in the open web results. Treat the citation as needing primary verification (China Judgments Online or official SPC materials). Do not rely on it until the text is obtained.

Jiangsu High Court ((2024)苏民终581号). The number and the claimed holding (violator retains copyright against third parties) appear plausible given the post-Wangjing trajectory and DedeCMS-related appellate activity, but I did not retrieve the judgment text. Verify.

Exact characterisation of the DedeCMS / Wuxi litigation as “criticised” is supported by the low damages and the appellate clarification that the licensor’s own GPL non-compliance does not automatically immunise every downstream commercial user, but the precise judicial language should be quoted from the judgments rather than summarised as “criticised.”

No invented case numbers or URLs appear above; where confirmation failed I have marked “not sure.”

2. Mission: implications for non-competitive EU–China cooperation on the digital commons

The emerging convergence—both jurisdictions treat the GPL as a copyright licence whose breach ends the licence and converts continued use into infringement, yet both (SPC, Karlsruhe, and the dominant Chinese line) refuse to strip a violator of copyright in its own original contributions against third parties—creates a workable common legal baseline. That baseline reduces legal uncertainty for joint development, dual-licensed components, and shared infrastructure projects. Low damages outside dual-licensing models further signal that the primary value of enforcement is compliance and source availability rather than rent extraction.

For non-competitive cooperation the practical implications are:

Focus cooperation on shared technical and legal tooling (compliance scanners, SBOM practices, licence-compatibility matrices, dual-licensing playbooks) rather than on litigation strategy.
Involve OpenAtom Foundation (China) and European counterparts (FSFE, Eclipse Foundation Europe, Open Source Initiative Europe, national FOSS centres) together with the EU’s Interoperable Europe / Joinup ecosystem and China’s open-source industrial alliances.
Useful instruments: joint working groups under existing EU–China digital dialogues or research frameworks; mutual recognition of compliance best-practice guidelines; co-funded reference implementations of critical digital-commons components (identity, networking, data-exchange layers) released under reciprocal licences; academic–judicial exchanges that keep the case-law conversation open without competitive framing.
Avoid over-reliance on private mass-enforcement campaigns (the DedeCMS experience shows Chinese courts will police excess) and instead favour community or foundation-led compliance programmes of the Welte/Hellwig type, which both systems already recognise as legitimate.

In short, the case law supplies a sufficient overlapping consensus for practical, non-adversarial collaboration on the digital commons; the main missing pieces are institutional coordination and shared compliance infrastructure rather than further doctrinal alignment.

56 sources
Explore CJEU IT Development impact
Investigate Apache 2.0 enforcement




Fast
Grok finished responding
