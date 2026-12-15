---
id: 05-courts-agree-on-copyleft
outlet: "Opensource.com (Red Hat)"
outlet_status: open
language: en
words: 1084
ai_rule_of_outlet: "unknown (outlets.json: ai_policy = unknown; the participate page, https://opensource.com/participate, states no AI rule; the writer-process pages return 404)"
ai_compliance: "The outlet states no AI rule, so the safe course is the strict one: rewrite every sentence by hand in your own voice, check each case name against the court text, and do not submit machine-written prose. If the editors ask, say that AI tools were used for research support and that you verified and rewrote everything."
state: draft-for-rewrite
alternative_outlets: "LWN.net (human-written text only; about 1,500 words, so this piece would need to grow), Open Source Initiative blog, FSFE"
---

# Where Chinese and European courts agree on the GPL, and where they do not

*Three holdings now match across China's Supreme People's Court and courts in Germany and France. Here is what each means for a maintainer, and what no court has decided.*

On 5 May 2023 the Supreme People's Court of China upheld an award of RMB 500,000 against a software company that had built on GPLv3 code and not released its source. The plaintiff was Luohe, maintainer of the VirtualApp project. The case is *Luohe v Fengling*, appeal no. 2063 of 2021 before the court's IP Tribunal.

If you maintain GPL code, the interesting part is not the amount. The reasoning would be familiar in a Munich or Paris courtroom. We read 10 Chinese and 11 European decisions for the Observatory's comparative note, and on three questions the results line up. A Guangzhou court said it studied how US and German courts characterise open-source licences, so part of the match is borrowed.

## Three holdings that match

**1. A breach ends the licence by itself.** In *Luohe v Fengling* the Supreme People's Court held that the GPL is a contract with a condition subsequent: whoever fails to release source loses the licence. German courts had said the same in 2004. The Munich Regional Court (LG München I, 19 May 2004, 21 O 6123/04, *Welte v Sitecom*) treated section 4 of the GPLv2 as a condition subsequent under section 158(2) of the German Civil Code, and rejected the argument that it improperly splits rights of use. We read the Munich judgment in an English translation by ifrOSS.

*For a maintainer:* you do not need to wait for a violator to agree that its licence is gone. After the breach, further distribution is use without a licence.

**2. The claim can be copyright infringement, not only breach of contract.** In the same Chinese case the court held that no notice-and-cure step was needed before suing, although GPLv3 section 8 provides one. In France the road was longer. A Paris court first found the infringement claim inadmissible because contract and tort do not mix. The Cour de cassation overturned that on 5 October 2022 (no. 21-15.386), applying the Court of Justice's ruling in *IT Development v Free Mobile* (C-666/18): a licensor who would lose the guarantees of the Enforcement Directive 2004/48 by suing in contract may sue for infringement. On remand the Paris Court of Appeal (14 February 2024, RG 22/18071) awarded Entr'ouvert EUR 800,000 in damages plus EUR 60,000 in costs, against Orange. We read the Court of Justice holding only through quotations in the French judgments.

*For a maintainer:* plead infringement, and plead the contract alongside it. Remedies follow the infringement route in both systems.

**3. A violator keeps the copyright in its own work, against third parties.** In *Wangjing v Yibang* (appeal no. 51 of 2021, 12 October 2023) the defendants copied a gateway program built on OpenWRT and argued that the plaintiff itself had broken the GPLv2, so its code was free. The Supreme People's Court answered that whether a developer broke the GPL and whether it holds copyright are "two relatively independent legal questions". It gave the plaintiff its award of RMB 500,000, and it discounted the sum because of the open-source base. In Germany the Higher Regional Court of Karlsruhe (OLG Karlsruhe, 27 January 2021, 6 U 60/20) upheld an injunction for the seller of a proprietary WordPress theme against a third party who threatened to publish its code on GitHub. A breach of copyleft costs the modifier its rights in the original program, the court said, and no outsider acquires a right to publish.

*For a maintainer:* copying a violator's code is not an enforcement method. Both courts left enforcement to upstream authors. The Chinese court added that its ruling does not clear the plaintiff of liability towards upstream authors.

## What is not settled

Start with the question maintainers ask most: where does copyleft stop? Chinese courts decide it case by case. The Beijing High Court (6 November 2019, *Digital Heaven v YouZi*, read through a database relay) held that three plug-ins were independent works, because no GPL file sat in their folders. In the DedeCMS dispute, a Wuxi court held that a program linking to a GPL library had to be GPL as a whole. The appeal is known only from press reports. No European court has ruled squarely on linking. The Karlsruhe court left open whether the theme was a derivative work.

Damages do not converge either. Chinese awards cluster at RMB 500,000, which was the statutory ceiling under the 2010 Copyright Law; the DedeCMS appeal let RMB 800 stand. In Germany, the Higher Regional Court of Hamm (13 June 2017, 4 U 72/16) put the value of using free GPL software at zero and allowed only warning costs of EUR 1,384.34, where the Bochum Regional Court below it had allowed licence-analogy damages. France gave EUR 800,000 to a licensor that also sold the software.

Further gaps: we found no German Federal Court of Justice ruling on the GPL, no European ruling on a cure period before suit, and no decision on the AGPL, the Mulan licences or the EUPL in either system. One Nanjing court refused to protect a program it found GPL-tainted; Hankun reports this and we have not read the original.

One obstacle is practical. Upstream authors are usually the only people who can enforce copyleft, and across the border that means litigating in a foreign court. In the Wangjing case the OpenWRT authors were absent, so the court did not examine the plaintiff's compliance. A European author can sue in China in principle, but no reported case shows one doing so.

## What to do with this

Keep authorship records. In *Luohe v Fengling* the project manager's GitHub merge history carried the claim, and the court held that he needed no consent from contributors. In Europe, SFC reports that Christoph Hellwig's case against VMware ended on appeal in 2019 because he had not identified his code in the product.

Lawyers can treat "breach, then infringement" as the working assumption in both markets, and scope and damages as open.

Our proposal is modest. The foundations that translated *Wangjing v Yibang* into English, OpenAtom and ifrOSS, could keep one annotated table of GPL holdings in Chinese, German and French courts, with the original citations. We will publish ours with its evidence levels and invite corrections from lawyers who have read the originals.

## Figure

**File:** `05-courts-agree-on-copyleft.svg` (PNG render: `05-courts-agree-on-copyleft.png`)

**Alt text:** A table with four columns. Row 1: a breach ends the licence; China, Supreme People's Court, Luohe v Fengling, 5 May 2023; Europe, LG München I, Welte v Sitecom, 19 May 2004. Row 2: an infringement claim is open; China, same ruling, no notice-and-cure step; Europe, Cour de cassation 5 October 2022 and Paris Court of Appeal 14 February 2024, EUR 800,000. Row 3: a violator keeps its copyright; China, Wangjing v Yibang, 12 October 2023; Europe, OLG Karlsruhe, 27 January 2021. The last column gives the consequence for a maintainer.

**Caption:** Three holdings that match in Chinese and European courts. Verified texts only. Source: EU-China Digital Commons Observatory, GPL case-law note (27 November 2026).

## Bio line

Fabio Pietrosanti is president of Associazione Hermes and works with the EU-China Digital Commons Observatory. *(To be confirmed by Fabio.)*

## Fact sheet

| Claim | Value | Source URL | Level | File in repo |
|---|---|---|---|---|
| Luohe v Fengling: GPLv3 is a contract with a condition subsequent; failing to release source terminates the licence; no notice-and-cure needed; project manager may sue without contributors' consent; RMB 500,000 upheld | SPC IP Tribunal, 5 May 2023, (2021) appeal no. 2063. I re-read the Chinese judgment text in the archive: condition-subsequent reasoning and the no-consent holding confirmed; RMB 500,000 figure is in the note's table and in the appellant's grounds in the archived text | https://ipc.court.gov.cn/zh-cn/news/view-3655.html | A | docs/GPL-CASE-LAW.md (C3); sources/archive/ipc.court.gov.cn-ecb4c34ba7.agent.html |
| Welte v Sitecom: section 4 GPL is a condition subsequent under s.158(2) BGB; not a circumvention of s.31 UrhG | LG München I, 19 May 2004, 21 O 6123/04. Confirmed in the archived ifrOSS translation (translator's note on s.158 BGB) | https://www.ifross.org/Fremdartikel/judgment_dc_munich_gpl.pdf | A-v | docs/GPL-CASE-LAW.md (E1) |
| Entr'ouvert v Orange: Cass. civ. 1re 5 Oct 2022 n° 21-15.386; CA Paris 14 Feb 2024, RG 22/18071; EUR 800,000 (500,000 + 150,000 + 150,000) plus EUR 60,000 costs; first-instance claim inadmissible on non-cumul | Taken from the note; the note corrects an earlier EUR 650,000 figure. Not re-opened by me (PDFs not re-read) | https://interoperable-europe.ec.europa.eu/sites/default/files/news/2024-03/2024%20Entre-Ouvert%20vs%20ORANGE.pdf | A | docs/GPL-CASE-LAW.md (E9, key finding 4) |
| CJEU C-666/18 holding, read via French judgments | "regardless of the liability regime applicable under national law" (note's quotation) | https://curia.europa.eu/juris/liste.jsf?num=C-666/18 | A-v | docs/GPL-CASE-LAW.md (E10, §5 item 12) |
| Wangjing v Yibang: breach of GPLv2 and copyright are "two relatively independent legal questions"; RMB 500,000 upheld, open-source base taken into account; reservation on liability to upstream | SPC IP Tribunal, 12 Oct 2023, (2021) appeal no. 51. I re-read the Chinese text: 相对独立 sentence and the reservation confirmed; 50万 damages and OpenWRT consideration confirmed in the first-instance section | https://ipc.court.gov.cn/zh-cn/news/view-3017.html | A | docs/GPL-CASE-LAW.md (C6); sources/archive/ipc.court.gov.cn-8bd3340d8a.agent.html |
| OLG Karlsruhe: injunction upheld; modifier's copyleft breach costs it only its rights in the original; no third party may publish; derivative question left open | OLG Karlsruhe, 27 Jan 2021, 6 U 60/20. Confirmed in the archived CMS summary; not re-read in K&R | https://cms.law/en/deu/legal-updates/developments-in-open-source-law-in-2021-in-germany-higher-regional-court-decides-on-copyleft-clause | A (K&R text per note) / B (CMS) | docs/GPL-CASE-LAW.md (E11) |
| Beijing High Court, 6 Nov 2019, (2018) 471: three plug-ins independent works, no GPL file in their folders | Via database relay of the judgment | iphouse relay, per note | A-v | docs/GPL-CASE-LAW.md (C2) |
| DedeCMS: Wuxi court held program linking to GPL library must be GPL as a whole; RMB 800 total; appeal upheld RMB 800 | Wuxi (2023) 482, first instance from OCR; appeal from press report | http://www.ccct.net.cn/html/bqzx/2026/0814/6930.html | A-v (first instance); B (appeal) | docs/GPL-CASE-LAW.md (C7) |
| OLG Hamm: value of use "zero"; warning costs EUR 1,384.34; LG Bochum had allowed licence-analogy damages | 13 Jun 2017, 4 U 72/16 | https://nrwe.justiz.nrw.de/olgs/hamm/j2017/4_U_72_16_Urteil_20170613.html | A | docs/GPL-CASE-LAW.md (E4) |
| Chinese awards cluster at RMB 500,000, the cap under the 2010 Copyright Law | Cases C3, C4, C6 | ipc.court.gov.cn, court.gov.cn | A | docs/GPL-CASE-LAW.md (§3.2) |
| Guangzhou IP Court said it studied US and German characterisations; our reading is that the match is partly a deliberate transplant | Note's inference | see note §1.3 | A (court statement); inference (ours) | docs/GPL-CASE-LAW.md (§3.2) |
| Hellwig v VMware ended on appeal (OLG Hamburg, 28 Feb 2019) because he did not identify his code; no merits | "decided on procedure and standing, not on substance" (SFC) | https://sfconservancy.org | B | docs/GPL-CASE-LAW.md (E5) |
| Nanjing court refused to protect GPL-tainted main program | (2021) Su 01 Min Chu 3229; primary text not read | hankunlaw.com | B | docs/GPL-CASE-LAW.md (C5) |
| No BGH GPL ruling; no European cure-period ruling; no AGPL, Mulan or EUPL decision found | Negative results, not exhaustive (juris not searched) | n/a | negative result | docs/GPL-CASE-LAW.md (§2.1, §5) |
| Count: 10 Chinese and 11 European cases | From the note's opening paragraph | n/a | A | docs/GPL-CASE-LAW.md |

## Pitch e-mail

Subject: Proposal: where Chinese and European courts agree on the GPL

Dear Opensource.com editors,

Chinese and European courts have reached three matching results on GPL enforcement: a breach ends the licence, infringement is available, and a violator keeps its own copyright. I would like to propose a 1,000-word article for maintainers and lawyers, with a one-page table of the cases and a plain list of what no court has decided. It draws on 21 decisions, including two from China's Supreme People's Court, all cited with court and file number. Opensource.com has long covered licence practice for working maintainers, which is the audience I have in mind. The text would be CC BY 4.0.

Fabio Pietrosanti, Associazione Hermes

## Open points for Fabio

1. Opensource.com may be dormant: the newest articles on its home page date from May 2023 and its writer-process pages return 404. Check that it is live, and ask the editors, before spending time on it. If it is not, LWN.net is the best fit (human-written only, 1,500 words).
2. Word count is about 1,084 (headline to the end of "What to do with this"). Opensource.com states no length; the brief default is 800-1,100.
3. Not re-opened by me: the French judgments (Entr'ouvert), the Beijing High Court text, and the K&R text of OLG Karlsruhe. I relied on the note for them (level A there). The EUR 800,000 total is the note's sum of three heads.
4. Confirm the bio line, and that "works with the Observatory" is accurate.
5. Chinese case numbers are given as "appeal no. 2063 of 2021" because the style brief excludes CJK in figures; the full numbers are in the fact sheet source note (最高法知民终2063号 and 最高法知民终51号). Decide whether to print them in the article.
6. The "partly borrowed" sentence rests on the note's inference from the Guangzhou court's own statement. Rephrase or drop if you prefer a harder source.
7. No legal advice is given; a lawyer should read the "what it means" lines before publication.
