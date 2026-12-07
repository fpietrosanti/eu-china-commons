# GLM via Z.ai (web, free) — EN — 2026-12-07

Prompt file: protocols/llm-panel/pilot-gpl-case-law-en.txt
Page: https://chat.z.ai/c/08a60955-fa24-40dd-add1-e937825f5119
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
Show full message
Thought Process

I'll search for the key cases and claims in the summary to verify and supplement them.

1 Searches

I have confirmation of the two SPC cases. Let me search for the European and remaining Chinese cases in parallel.

1 Searches

Let me search for the remaining cases I haven't fully verified.

1 Searches

I have most of the picture. Let me verify the remaining European cases (German damages cases, OLG Karlsruhe, Stockfish, Hellwig/AVM).

1 Searches
Search OLG Karlsruhe 2021 GPL veroeffentlichung Urheberrecht verletzer eigener Code derivative work, Hellwig AVM Berlin Regional Court 2021 GPL FRITZ!Box Linux kernel scripts judgment, Stockfish ChessBase Hamburg Regional Court 2023 GPL injunction ruling, Welte Sitecom D-Link LG Bochum 2006 OLG Hamm 2017 GPL damages Germany, Nanjing intermediate court 2021苏01民初3229 open source GPL copyright infringement
源译识【域外案例】 德国法院:权利人不因违反GPL许可协议而丧失对其衍生程序的著作权(2021)
openatom.cn
9·30国际翻译日 · 浙江亿邦案判决翻译和案件解读
openatom.cn
4·26世界知识产权日 · 回顾开源经典司法案例
openatom.org
4·26世界知识产权日 · 回顾开源经典司法案例
openatom.cn
Developments in Open Source Law in 2021 in Germany: Higher Regional Court decides on copyleft clause
cms-lawnow.com
View all 49 sources
Thought Process

I have enough verification from primary sources to answer. Drafting the reply now.

1. Substance

Confirmed (primary sources):

Luohe v Fengling, (2021)最高法知民终2063号, decided 5 May 2023, GPLv3 (VirtualApp): verified (ipc.court.gov.cn/zh-cn/news/view-3655.html). Add the companion case (2021)最高法知民终1589号, same day, same project-manager standing issue.
Wangjing v Yibang, (2021)最高法知民终51号, 12 Oct 2023, GPLv2: verified (enipc.court.gov.cn/zh-cn/news/view-3042.html). The "two relatively independent questions" holding is verbatim.
Entr'ouvert v Orange: Cour de cassation, 1re civ., 5 Oct 2022, pourvoi n° 21-15.386, Bull. 705 FS-B; Paris Court of Appeal, Pôle 5 ch. 1, 14 Feb 2024, RG n° 22/18071. Relies on CJEU C-666/18 IT Development, 18 December 2019 — note the year is 2019, not 2018. €800,000 = €500k economic + €150k moral + €150k disgorgement; plus €60k art. 700 costs.
Jiangsu High Court (2024)苏民终581号 (DedeCMS): confirmed — judgment signed 29 December 2025, not 2024. Wuxi first instance was (2023)苏02民初482号 (19 Feb 2024), awarding only RMB 800.
OLG Karlsruhe, 6 U 60/20, 27 January 2021 (WordPress/Affiliseo): confirmed — GPL violator keeps copyright against third parties.

Wrong or imprecise:

"Wuxi court and on appeal" criticism of DedeCMS: the explicit mass-litigation criticism ("不宜提倡和鼓励") is in the Jiangsu High Court appellate ruling, not the Wuxi first instance (which simply awarded RMB 800). The bigger Chinese mass-litigation story is 长沙米拓 (MetInfo), 2022-2024, which the summary omits.
Nanjing (2021)苏01民初3229号 as the outlier: I could not verify this exact docket; OpenAtom's commentary cites a Nanjing decision requiring the plaintiff to prove its rights clean before suing downstream but does not give the number. Not sure on the number.
Steck v AVM: decided by LG Berlin in June 2024 (€7,500 costs + missing scripts supplied), not 2021/2023. The summary lumps "Hellwig" with it; I'm not sure Hellwig is a separate decided judgment rather than an SFC/Linux-kernel enforcement action.
Stockfish v ChessBase and LG Bochum 2016 / OLG Hamm 2017: I could not verify these dockets in this round. The classic German damages lineage is Welte v Sitecom (LG München I, 19 May 2004, 21 O 6123/03 — the §158(2) BGB construction the summary cites). Not sure on the others.

Missing items worth adding: Italy — Tribunale di Venezia, 13 Dec 2021, Ovation v Nerds Farm (first Italian GPL case, GPLv3 injunction). US — Artifex v Hancom (N.D. Cal. 2017), GPL as enforceable contract. Chinese non-employee-work — (2023)最高法知民终144号 (17 Dec 2024).

2. Mission

The two jurisdictions converge on three substantive points that form a strong basis for non-competitive cooperation:

GPL as a standard-form copyright licence with a condition subsequent (German §158(2) BGB since 2004; SPC 2023; Jiangsu High Court 2025). The "automatic termination on breach" framing is shared across Beijing, Karlsruhe and Paris.
Illegal-derivative-work plaintiff standing: SPC (Wangjing 2023), OLG Karlsruhe (2021) and Jiangsu High Court (2025) all hold that a GPL violator keeps copyright and can sue third parties. The Nanjing first-instance position is alone.
Infringement remedies for licence breach: France (via C-666/18) and China (via Wangjing) now both let licensors sue in tort for GPL breach — both were contested until very recently.

The differences are pragmatic, not doctrinal: damages are low everywhere except dual-licensing vendors (Entr'ouvert €800k; VirtualApp CNY 500k, large only by Chinese standards); mass-litigation by dual-licensors is criticised in both Jiangsu (DedeCMS) and Germany (Steck-style individual enforcement preferred over trolling).

Actors and instruments I would involve:

OpenAtom Foundation's Contransus (源译识) and FSFE / SFC / OSI as co-curators of a bilingual EU-China GPL case-law digest (translations already exist at atomgit.com/translation/decisions-translation — pool them).
SPDX / OpenChain / EUPL for shared compliance tooling, so commercial uptake does not become mass-litigation.
Academic-legal dialogue: a standing EU-China working group on copyleft scope ("derivative work" boundaries — the OLG Karlsruhe caveat) and damages methodology, jointly led by an SPC IP Court research arm and a European institution (Max Planck Institute Munich, or CEIPI Strasbourg).
Dual-licensing vendors (VirtualApp-style in China, Entr'ouvert-style in France) as case studies rather than as enforcement campaigns.

Cooperation should focus on the points of doctrinal agreement, not on the small set of contested outliers (Nanjing first instance; the German damages split).

Plugins
Connect IM
GLM-5.2
Max
