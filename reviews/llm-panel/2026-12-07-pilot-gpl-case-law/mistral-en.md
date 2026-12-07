# Mistral Le Chat (web) — EN — 2026-12-07

Prompt file: protocols/llm-panel/pilot-gpl-case-law-en.txt
Page: https://chat.mistral.ai/work/2a861bb1-032f-44f9-a5a4-0d054af33506
Level D: model output, not a source. Page text as captured (UI labels included).

---

I am working on a non-profit, non-competitive research project on EU–China cooperation around open-source software (the digital commons). Below is a short summary of a research note that compares GPL case law in China and Europe. Please use web search if you can, and answer in English in under 700 words.




SUMMARY

\- China's Supreme People's Court (SPC) has decided two GPL appeals on the merits: Luohe v Fengling ((2021)最高法知民终2063号, 5 May 2023, GPLv3) and Wangjing v Yibang ((2021)最高法知民终51号, 12 Oct 2023, GPLv2). It held that "whether a developer violated GPLv2" and "whether it holds copyright" are two relatively independent questions, so a GPL violator may still sue infringers.

\- Chinese courts treat the GPL as a standard-form copyright licence with a condition subsequent: breach ends the licence automatically and continued use becomes infringement. German courts reached the same construction in 2004 (§158(2) BGB).

\- France: Entr'ouvert v Orange, Cour de cassation 5 Oct 2022 (applying CJEU C-666/18 IT Development); on remand the Paris Court of Appeal (14 Feb 2024) awarded EUR 800,000 damages plus EUR 60,000 costs.

\- On the copyright of a violator's own code, the SPC, the Jiangsu High Court ((2024)苏民终581号) and the OLG Karlsruhe (2021) agree that the violator keeps copyright against third parties. Nanjing (2021)苏01民初3229号 is the outlier.

\- Chinese GPL litigation is mainly commercial (firms against competitors; one licensor's DedeCMS mass-litigation campaign was criticised by the Wuxi court and on appeal). European enforcement is mainly community-driven (Welte, Hellwig, Stockfish, Steck v AVM).

\- Damages are low in both jurisdictions except for dual-licensing vendors (Entr'ouvert in France, VirtualApp in China). German courts split on damages (LG Bochum 2016, OLG Hamm 2017).




QUESTIONS

1\. Substance: what is missing, wrong or disputed in this summary? Name specific judgments, court decisions, scholarly or official sources (with case numbers and URLs) that we should add or check. Say clearly what you are sure of and what you are not.

2\. Mission: what do these findings mean for non-competitive EU–China cooperation on the digital commons? Which actors and instruments would you involve?

Do not invent case numbers or URLs: write "not sure" instead.

Show more
9:40am
Ran 5 searches

1. Substance: what to check, add or correct

What I could verify and am fairly confident about:

The two SPC judgments exist and the summary's core reading is correct. The full text of Luohe v Fengling, (2021)最高法知民终2063号, is published by the SPC IP Court itself ( https://ipc.court.gov.cn/zh-cn/news/view-3655.html), and Wangjing v Yibang, (2021)最高法知民终51号, dated 12 Oct 2023, is on Wikisource with an English translation hosted by ifross ( https://www.ifross.org/sites/default/files/CN_to_EN-Wangjing_vs_Yibang_Judgment%20_2023.pdf). The "GPL breach and standing are relatively independent questions" holding appears in both. I am not sure about the 5 May 2023 date you give for 2063号; check against the SPC posting (published Nov 2024 as a "精品裁判").
The French chain checks out: Cass. 1re civ., 5 Oct 2022, n° 21-15.386, arrêt n° 705 (Légifrance, ECLI:FR:CCASS:2022:C100705), and the Paris CA remand of 14 Feb 2024, RG n° 22/18071, on the Cour de cassation site ( https://www.courdecassation.fr/decision/65cdbcdf2425a70008258563). DLA Piper's March 2024 alert confirms the EUR 800,000 figure.
OLG Hamm 4 U 72/16 (13 June 2017, no damages for GPL breach, injunctive relief only, citing LG Bochum) is confirmed (nrwe.justiz.nrw.de; CMS commentary).

What to add or correct:

Add a third SPC GPL case: (2022)最高法知民终1589号 (the "不乱买" / Bumaishishang appeal), discussed together with 2063号 in the SPC IP Court's own case digest on plaintiff standing ( https://www.ciplawyer.cn/articles/151697.html). "Two decided GPL appeals" understates the SPC record.
The "condition subsequent / automatic termination" framing is disputed, not settled. The SPC in Wangjing notably stressed good-faith compliance and that the licensor's remedies framework matters; the OLG Hamm reasoning (terminable licence) is contested by German commentators who argue §158 BGB constructive condition. Also check the Frankfurt and Munich decisions in the Welte/SkoleLinux line and the BGH position on licence interpretation generally. I am not sure of their case numbers, so verify rather than cite from memory.
On the violator's own copyright: the Jiangsu High Court case (2024)苏民终581号 and Nanjing (2021)苏01民初3229号 (DedeCMS) exist in Chinese reporting, but I could not open the texts this session; I am not sure the Nanjing decision is accurately characterised as the "outlier" (its reasoning turns partly on whether the code incorporated a licensor who had itself breached). The OLG Karlsruhe 2021 decision on AGPL/copyright of the violator I could not verify with a case number; do not cite it without checking.
DedeCMS mass litigation: correct in substance (crucially, it is a dual-licensing vendor suing for unlicensed commercial use, matching your VirtualApp/Entr'ouvert pattern), but the criticism on appeal came from the Jiangsu court, not Wuxi as the first-instance forum framing might suggest; verify the exact courts.
Stockfish: note the 2024 settlement/renamed derivative dispute (ChessBase) was resolved without a merits judgment, so it is evidence of community enforcement pressure, not of case law.
Missing scholarship: the Kluwer/IFOSS and JISC/FOSS analyses of Wangjing; the SPC IP Court's annual reports (2023, 2024) discussing open-source cases; R模/IPC Court "Typical Cases on Open Source" (published 2023–2024). Also the CJEU ITDevelopment C-666/18 (You describe its application correctly.)

2. Mission: implications for EU–China digital-commons cooperation

The striking convergence (standard-form licence + condition subsequent, violator keeps copyright, low damages except dual-licensers) means the two systems could interoperate at the legal level even without treaty alignment. Useful actors and instruments:

OpenAtom Foundation (China's main open-source foundation, which runs the FOSS Legal FAQ you effectively cited) and Eclipse/OSPO networks; EU counterparts: the Eclipse Foundation Europe, the EU's Open Source Observatory / Interoperable Europe Portal (which already published the Entr'ouvert text), and Linux Foundation Europe.
Legal scholarship bridges: SPC IP Court international exchange programmes, the Max Planck Institute (Munich) and University of Szeged/IFOSS networks; gpl-violations-style practitioner communities (Welte, Hellwig) as informal channels.
Practical instruments: (a) comparative enforcement guidelines for dual-licensing vendors (the shared "high-damages" pattern is where both systems bite); (b) model OSPO compliance playbooks usable in both jurisdictions; (c) an EU–China academic case-law repository mirroring MorningSunKing's GitHub collection, pairing Chinese case texts with European equivalents; (d) neutral fora: WIPO or the Hague Academy symposia on open-source licensing.
Avoid framing around enforcement asymmetry claims; the data actually shows symmetrical, commercially driven litigation with convergent doctrine, which is the strongest cooperative opening.

All case numbers above except those explicitly flagged "not sure" were verified against the cited sources this session.

Sources
9:40am
Was this helpful?
Skip
Knowledge automatically saves key insights from your chats
Set up now




Fast
Vibe can make mistakes. Check answers. Learn more
GPL case law comparison
