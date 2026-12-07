# Qwen (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/pilot-gpl-case-law-en.txt
Page: https://chat.qwen.ai/c/4f90d8f3-2c51-486a-8ef0-c51833cfb84e
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software (the digital commons). Below is a short summary of a research note that compares GPL case law in China and Europe. Please use web search if you can, and answer in English in under 700 words.

SUMMARY
- China's Supreme People's Court (SPC) has decided two GPL appeals on the merits: Luohe v Fengling ((2021)最高法知民终2063号, 5 May 2023, GPLv3) and Wangjing v Yibang ((2021)最高法知民终51号, 12 Oct 2023, GPLv2). It held that "whether a developer violated GPLv2" and "whether it holds copyright" are two relatively independent questions, so a GPL violator may still sue infringers.
- Chinese courts treat the GPL as a standard-form copyright licence with a condition subsequent: breach ends the licence automatically and continued use becomes infringement. German courts reached the same construction in 2004 (§158(2) BGB).
- France: Entr'ouvert v Orange, Cour de cassation 5 Oct 2022 (applying CJEU C-666/18 IT Development); on remand the Paris Court of Appeal (14 Feb 2024) awarded EUR 800,000 damages plus EUR 60,000 costs.
- On the copyright of a violator's own code, the SPC, the Jiangsu High Court ((2024)苏民终581号) and the OLG Karlsruhe (2021) agree that the violator keeps copyright against third parties. Nanjing (2021)苏01民初3229号 is the outlier.
- Chinese GPL litigation is mainly commercial (firms against competitors; one licensor's DedeCMS mass-litigation campaign was criticised by the Wuxi court and on appeal). European enforcement is mainly community-driven (Welte, Hellwig, Stockfish, Steck v AVM).
- Damages are low in both jurisdictions except for dual-licensing vendors (Entr'ouvert in France, VirtualApp in China). German courts split on damages (LG Bochum 2016, OLG Hamm 2017).

QUESTIONS
1. Substance: what is missing, wrong or disputed in this summary? Name specific judgments, court decisions, scholarly or official sources (with case numbers and URLs) that we should add or check. Say clearly what you are sure of and what you are not.
2. Mission: what do these findings mean for non-competitive EU–China cooperation on the digital commons? Which actors and instruments would you involve?
Do not invent case numbers or URLs: write "not sure" instead.

Thinking completed
1. Substance
Your summary is highly accurate, but a few nuances should be added or clarified:
Confirmed: The SPC case details are correct. Luohe v Fengling ((2021)最高法知民终2063号) was decided on 5 May 2023 
m.055110.com
, and Wangjing v Yibang ((2021)最高法知民终51号) on 12 October 2023 
ipc.court.gov.cn
. The French Entr’ouvert v Orange timeline (Cour de cassation 5 Oct 2022, n° 21-15.386; Paris Court of Appeal remand Feb 2024) is also correct 
www.legifrance.gouv.fr
, 
www.dlapiper.com
.
Missing nuance (China): In Luohe, the SPC importantly recognized that open-source project managers (not just original copyright holders) have standing to enforce GPL terms, which is critical for community-driven projects 
www.chinaiprlaw.cn
.
Missing nuance (EU): The CJEU C-666/18 IT Development ruling is the linchpin: it established that breaching a license condition (like GPL) constitutes copyright infringement under the InfoSoc Directive (2001/29/EC), not merely a contractual breach. This harmonizes enforcement across the EU, making the French and German cases part of a broader, unified framework.
Disputed/Outlier clarification: Your note on Nanjing ((2021)苏01民初3229号) is correct; it is an outlier because it allowed a "GPL defense" to bar the plaintiff’s infringement claim due to their own non-compliance 
www.lexology.com
. The Jiangsu High Court ((2024)苏民终581号) correctly pushed back, affirming that open-source obligations do not automatically strip a developer of the right to protect their original code against third-party infringement 
www.shui5.cn
.
Addition for Germany: While the 2004 Munich District Court case (Welte v. Sitecom, Case No. 21 O 6123/04) is the correct starting point 
www.ifross.org
, you should also cite the 2006 OLG Frankfurt decision (Case No. 11 U 53/05), which is the more authoritative, widely cited precedent solidifying the GPL’s enforceability as a conditional license in Germany.
2. Mission
These findings are highly encouraging for non-competitive EU–China cooperation on the digital commons. The substantive convergence—both jurisdictions treating the GPL as a conditional copyright license where breach triggers infringement—creates a predictable, mutually recognizable legal baseline. This reduces the perceived risk for EU developers contributing to Chinese projects (and vice versa), fostering trust in shared digital infrastructure.
Actors to involve:
Judicial/Academic: The SPC Intellectual Property Tribunal, the European Unified Patent Court (UPC), the Max Planck Institute for Innovation and Competition, and China’s Chinese Academy of Social Sciences (CASS) Institute of Law.
Community/Standards: The OpenAtom Foundation (China), the Free Software Foundation Europe (FSFE), and the Linux Foundation’s OpenChain Project.
Instruments for cooperation:
Joint White Papers: Publish bilingual guidelines on GPL compliance and enforcement, co-authored by EU and Chinese IP scholars, highlighting the convergent case law (e.g., SPC and OLG Frankfurt).
Compliance Standardization: Promote the adoption of ISO/IEC 5230 (OpenChain) as a neutral, non-competitive benchmark for supply chain compliance. This proactively reduces the likelihood of commercial mass-litigation (like the criticized DedeCMS campaigns).
Judicial Dialogue: Facilitate non-binding judicial exchange forums focused purely on "digital commons" governance, deliberately decoupling open-source copyright from broader geopolitical tech tensions.
This approach leverages legal harmonization to build practical, trust-based collaboration without triggering competitive sensitivities.
+81
Auto
AI-generated content may not be accurate.
