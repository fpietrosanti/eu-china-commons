---
id: "03-public-money-public-code"
outlet: "Social Europe"
outlet_status: "open (accepts unsolicited; submission portal only, no e-mail; reply within 10 days, otherwise free to place elsewhere)"
language: "en"
words: 965
ai_rule_of_outlet: "\"We use AI tools to support tasks such as copy editing... we are happy for authors to use them for things like research support, language polishing or translation. We do expect, however, that the intellectual substance of a submission is the author's own work: the argument, the analysis, the judgement and the voice.\" (https://www.socialeurope.eu/article-submission)"
ai_compliance: "AI use for language and research support is allowed. This draft was assembled with AI help from the repository files, so Fabio must restate the argument in his own words, change the examples he does not stand behind, and keep the voice his. Do not submit this text as it stands. Say plainly in the submission note which support was used (research and language only). The outlet also requires affiliations, funding and other relevant interests to be stated: see the disclosure line at the end of the article."
other_outlet_rules: "Unpaid. Author keeps copyright; non-exclusive worldwide licence; first-publication exclusivity (not on own site, not under consideration elsewhere). No promotional content and no text that reads like an internal policy briefing; digital pieces must be framed structurally. Typical length 800-1,200 words."
state: "draft-for-rewrite"
alternative_outlets: "Interoperable Europe Portal / OSOR (ask), Internet Policy Review (open, forbids AI-authored articles), Netzpolitik.org (open, German), LWN.net (open, no LLM text). Do not offer the same text to two outlets: Social Europe wants first-publication exclusivity."
author: "Fabio Pietrosanti, Associazione Hermes"
licence: "CC BY 4.0 (check against Social Europe's non-exclusive licence terms before submitting)"
date: "2026-12-15"
ticket: "#4"
---

# Public money, public code

*Standfirst:* A German state, a Chinese province and city, and the French government run open code in administration. Scales differ; what a taxpayer can inspect, choose and share does not.

Buried in the 2024 accounts of the Jinan Big Data Bureau, a 165-page PDF posted online in January 2026, is the price list of the city's government cloud. Item 44: Windows Server, 60.56 yuan per set-month. Item 45: an open-source operating system, "Ubuntu, openEuler, Anolis and others", 28.26. The unit, 套*月, reads as one set, meaning one system, per month, and the line describes activation and installation service for the 64-bit version. By our calculation the open line costs 47 per cent of the Windows line.

That is all the number says. It is the price of one line in a catalogue set by a municipal bureau. It does not include migration, training or support, and it does not tell us how many departments pick the cheaper line. Still, a taxpayer can read it, and that is the point of this article.

## Three places, one habit

In Fujian, the provincial e-government cloud publishes a registration form for departments that want server space. The version dated 9 May 2025 lists openEuler 20.03 as the default operating system, next to two other Chinese server systems, NeoKylin and Kylin. How many departments run each of the three is not published.

In Schleswig-Holstein, the cabinet decided in April 2024 to move the state administration from Microsoft Office to LibreOffice. By December 2025 the state reported that almost 80 per cent of workplaces, tax administration excluded, worked on it as the binding standard, and in October it announced that about 44,000 mailboxes had moved to Open-Xchange and Thunderbird. The state also says it already saves more than 15 million euros in licence costs, against a one-off investment of 9 million in 2026. Those are the state's own figures. We have not audited them. Trade press reports that around a fifth of workplaces still need Microsoft licences.

In France, the interministerial digital directorate (DINUM) runs La Suite numérique, a set of collaboration tools for civil servants whose code is on GitHub under MIT and AGPL licences. Its secure messenger, Tchap, is built on the Matrix protocol; a DINUM presentation of March 2026 cites about 400,000 monthly active users, though DINUM's own pages give different counts. The document editor, Docs, is reported to be co-developed with Germany's ZenDiS.

A province-wide cloud, a city price list, a state with 44,000 mailboxes, a national suite. Nobody should expect these to match. I also cannot claim that the administrations act from one motive: the Fujian and Jinan documents record a choice, not a reason. Schleswig-Holstein states its own, digital independence, and says it is already economical. What can be said is what the choice makes possible.

## Inspect, choose, share

*Inspect.* Jinan's number is on the web because the bureau publishes its accounts; the code behind the line can be read by anyone with the skills. A price a citizen can check and a program an auditor can read are two halves of the same accountability.

*Choose.* The Fujian form shows an administration with options: a default, and alternatives from other suppliers on the same platform. Schleswig-Holstein moved office software first, then mail, with Linux on a later and still unannounced timetable. Open licences let an administration buy a service or leave one without rewriting its past.

*Share.* This is where the scales differ most. France publishes the code of tools it pays for, and a second government, Germany's, is reported to contribute to one of them. We found no documented case of an administration on one side reusing code paid for by the other. Within each country, though, a province-wide platform that offers one open system to every department is already a form of paying once and reusing everywhere.

What does a worker gain? Not much on the first morning. Staff carry the cost of any migration, and France's Cour des comptes criticised low adoption of the state's own open tools in 2024. A tool nobody uses saves nobody anything. The gain comes later and is modest: a clerk's tool that a colleague in another office can fix, adapt and reuse, and a system whose workings the staff who use it can ask about and read. For the taxpayer the gain is closer: a price that can be compared and, if the Schleswig-Holstein figures hold, licence savings larger than the one-off cost.

## What stands in the way

The obstacles are plain. Migration takes years and a fifth of Schleswig-Holstein's workplaces still depend on proprietary licences. Open governance is not the same everywhere: we found no documentation of European contributors to openEuler, and the one open-source bridge we can document, the Oniro project of the Eclipse Foundation in Brussels, which builds on China's OpenHarmony, drew a letter of concern from a committee of the US House of Representatives in June 2025. Security screening matters on both sides. None of this makes the pattern disappear. It does mean the pattern should be tested before it is celebrated.

## A test anyone can run

Administrations that publish a price list or a cloud form could add one column: which line is open source, and where the code lives. Jinan and Fujian already print the first half. A comparison of ten administrations in Europe and China, built from documents of this kind, would show whether four cases are a pattern or a coincidence. The Observatory's catalogue, which holds the sources behind every number here, is open on GitHub, and corrections are welcome.

*Disclosure: the author is with Associazione Hermes and writes the Europe-China Digital Commons Observatory, an independent open research project that favours EU-China cooperation on open source. [Fabio to add any funding or other interest relevant to the topic.]*

## Figure

- File: `03-public-money-public-code.svg` (PNG: `03-public-money-public-code.png`)
- Alt text: Two vertical timelines side by side, Europe on the left and China on the right, running from 2019 to 2026 on an axis that is not to scale. Europe: Tchap beta announced in April 2019; Schleswig-Holstein cabinet decision in April 2024; 44,000 mailboxes moved in October 2025 and about 80 per cent of workplaces on LibreOffice in December 2025; DINUM cites about 400,000 monthly Tchap users in March 2026. China: Jinan e-government cloud price list for 2024 with two bars, Windows Server at 60.56 yuan and open-source operating systems at 28.26 yuan per set-month; Fujian e-government cloud form of May 2025 listing openEuler 20.03 as default; the Jinan price list posted online in January 2026.
- Caption: Dated cases of open code in public administration, Europe and China. Jinan prices are one line of a municipal cloud catalogue, not a total cost. Schleswig-Holstein figures are the state's own. Source: Europe-China Digital Commons Observatory catalogue (evidence levels A and A-v).

## Bio line

Fabio Pietrosanti is with Associazione Hermes and writes the Europe-China Digital Commons Observatory, an open research project on EU-China cooperation on digital commons. *(To be confirmed by Fabio.)*

## Fact sheet

| claim | value | source URL | level | file in repo |
|---|---|---|---|---|
| Jinan e-government cloud price list: Windows Server per set-month | 60.56 yuan (item 44, table 8-1, "商业操作系统 WindowsServer, 套*月", 64-bit, 2012 standard or above, activation and installation service) | https://jndsj.jinan.gov.cn/cms_files/complat3/48720/attach/20261/4fb4517a1db8410d90a79f53248d7e1a.pdf | A (PDF downloaded and read by us on 15 Dec 2026; unit column is "单价(元)") | data/catalogue-verified.json (cn-jinan-egov-cloud-openeuler) |
| Same list: open-source OS (Ubuntu/openEuler/Anolis) per set-month | 28.26 yuan (item 45, "开源操作系统 Ubuntu/open欧拉/龙蜥等, 套*月", 64-bit, activation and installation service) | same | A | same |
| Open line as share of Windows line | 28.26 / 60.56 = 0.467, about 47 per cent | our calculation | calculation | n/a |
| "Set-month" meaning | 套 = set (one licence set), 月 = month; the service line describes activation and installation service, not hardware | same PDF | A (our reading of the table; Fabio or a Chinese reader to confirm) | n/a |
| Accounts PDF is 165 pages, uploaded Jan 2026, 2024 accounts year | as stated | same; catalogue summary | A | data/catalogue-verified.json |
| Fujian e-government cloud form lists openEuler-20.03 (64-bit) as default OS, beside NeoKylin V7.0 and Kylin Advanced Server V10 | form dated 9 May 2025; line "openEuler-20.03 (64 位)(默认)" | https://xxzx.fujian.gov.cn/bsfw/yjspt/202311/P020250509556759188404.pdf | A (PDF downloaded and read by us) | data/catalogue-verified.json (cn-fujian-egov-cloud-openeuler) |
| Number of Fujian VMs running openEuler | not published | same | what the source does not show | same |
| Schleswig-Holstein cabinet decision | April 2024 | https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/Presse/PI/2024/CdS/240403_cds_it-arbeitsplatz | A | data/catalogue-verified.json (eu-schleswig-holstein) |
| Nearly 80% of workplaces (excl. tax administration) on LibreOffice, Dec 2025 | state press release 4 Dec 2025 ("auf nahezu 80 Prozent aller Arbeitsplaetze"), archived copy read by us | https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/Presse/PI/2025/cds/251204_cds_open-source | A (state's own statement) | sources/archive/www.schleswig-holstein.de-*.html |
| Licence savings over EUR 15m; EUR 9m one-off investment in 2026 | state's own figures ("mehr als 15 Millionen Euro an Lizenzkosten"; "neun Millionen Euro an einmaligen Investitionen" in 2026); the release says "already saves", period not specified in our note, so the article does not say "a year" (see open points) | same | A (state's own, not audited) | same |
| About 44,000 mailboxes on Open-Xchange/Thunderbird, completed 2 Oct 2025 | state press release | https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/Presse/PI/2025/cds/251006_cds_ox | A | data/catalogue-verified.json |
| About 20% of workplaces still need Microsoft licences | reported by trade press | catalogue summary (trade press, not the state) | "reports" | data/catalogue-verified.json |
| La Suite numerique: code on GitHub under MIT/AGPL; Docs reported co-developed with ZenDiS | DINUM / La Suite pages; co-development is "reported" | https://lasuite.numerique.gouv.fr/produits/tchap | A-v (co-development: reported) | data/catalogue-verified.json (eu-lasuite) |
| Tchap on Matrix; beta announced 19 Apr 2019 | official DINSIC press page | https://archive.numerique.gouv.fr/espace-presse/lancement-de-tchap-la-messagerie-instantanee-des-agents-de-letat/ | A | data/catalogue-verified.json (eu-tchap) |
| Tchap about 400,000 monthly active users (DINUM, March 2026); other DINUM pages give different counts | 400K MAU | https://indico.math.cnrs.fr/event/15889/contributions/15215/attachments/6380/11212/2026-03-11-journees-mathrice-la-suite-DINUM.pdf | A-v, with the conflict stated | data/catalogue-verified.json (eu-lasuite, eu-tchap) |
| Cour des comptes criticised low adoption (2024) | stated in the catalogue entry; Cour des comptes report itself not opened by us | catalogue entry eu-lasuite | A-v (secondary to the catalogue) | data/catalogue-verified.json |
| US House Select Committee letter to Eclipse Foundation | dated 4 June 2025; expresses concern about the OpenAtom collaboration | https://democrats-selectcommitteeontheccp.house.gov/sites/evo-subsites/democrats-selectcommitteeontheccp.house.gov/files/evo-media-document/20250604-sccletter-eclipsefoundation-harmonyos_0.pdf | A (letter read by us) | data/catalogue-verified.json (xx-eclipse-oniro-openharmony) |
| Eclipse Oniro built on OpenHarmony, established with OpenAtom | project page | https://oniroproject.org/ | A (page read by us) | data/catalogue-verified.json (eu-eclipse-oniro) |
| No documentation of European contributors to openEuler found | catalogue note: "Overseas contributors: not stated on the page" | https://www.openeuler.org/en/ | absence of evidence, not proof | data/catalogue-verified.json (cn-openeuler) |

## Pitch e-mail

Not needed: Social Europe takes articles only through its submission portal (submissions.socialeurope.eu). Use the portal note instead: "Short note: a 1,000-word article on why public administrations in Europe and China are choosing open code for the same practical reasons, with four documented cases. First publication; not offered elsewhere. I am with Associazione Hermes and write an independent open research project on EU-China cooperation on open source; affiliations are stated at the end of the text. AI was used for language and research support only. -- Fabio Pietrosanti, Associazione Hermes"

## Open points for Fabio

1. Rewrite in your own voice. The argument (inspect, choose, share) is yours to confirm or change; AI-assisted drafting is accepted only if the substance is yours.
2. Check the Schleswig-Holstein savings wording. The press release says the state "already saves more than EUR 15 million in licence costs" against EUR 9m one-off investment in 2026; the catalogue and this draft do not claim "per year". Read the release again before keeping any period.
3. "Set-month" (套*月) is read by us as one licence set per month. Ask a Chinese reader to confirm, and whether "Ubuntu/open欧拉/龙蜥" also covers support.
4. Cour des comptes 2024 criticism is taken from the catalogue entry, not from the report. Open the report or drop the sentence.
5. Disclosure: state funding and any other interest (the outlet requires it). Confirm the wording of your affiliation with Associazione Hermes and the Observatory.
6. The "worker" paragraph (staff can ask about and read the system) is our argument, not sourced. Keep only if you stand behind it.
7. Dropped for evidence reasons: Danish ministry LibreOffice move (level C, partly verified), openDesk "100,000 workstations" (press claim only), OpenHarmony and openEuler installed-base figures (company or press claims), Guangzhou/Guangdong HarmonyOS apps (HarmonyOS, not stated as OpenHarmony).
8. Submit to Social Europe only: they require first-publication exclusivity. Do not publish on the Observatory site first.
