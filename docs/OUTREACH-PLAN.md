# Report, invitation to contribute and e-mail programme: plan

Roadmap item set by Fabio on 7 Dec 2026. Status: **planned; nothing has been sent and no mail account or list has been created.** Sending needs Fabio's explicit go on each of the decisions in §7.

## 1. Goal
1. A **report** that states what the Observatory has found and what it proposes, in a form that policy people can read in ten minutes.
2. An **invitation to contribute and collaborate**: to correct and extend the data, to review the chapters, and to study the subject as a direction for guidelines (*linee di indirizzo*) on EU–China cooperation around open source and the digital commons.
3. **At least 20,000 e-mails** delivering that invitation, a few hundred a day, over about two months.

The aim is contributors and cooperation, not audience numbers. The success measures are in §6.

## 2. The report
- **Content:** only what the chapters hold at level A or B: the key findings per chapter, a one-page map of who does what on each side, the open questions and the proposals. Model answers (level D) are never in it.
- **Form:**
  - a web page `/report` on the site, EN and ZH, with an Italian version if the recipient list is Italian;
  - a PDF of the same text, with a stable DOI-style URL and a version date;
  - a one-page summary for the e-mail.
- **Authorship:** the narrative and the proposals are Fabio's; Claude prepares the evidence base, the figures, the tables and a draft outline, and checks every number against the chapters. The European Guanxi rule applies: no AI-written text where Fabio writes in his own name.
- **Timing:** after the panel has passed the key chapters (contribution flows, funding, KAIYUANSHE, ASEAN/Russia, GPL, CRA × SBOM), because the report should carry corrected numbers.

## 3. The invitation
- **Landing page `/join`:** what we ask (corrections with a source; chapter review; data; a short statement from your organisation; a call), how (GitHub issue, contact@eu-china-commons.eu), what we do with what you send, and who we are. No forms, no accounts, no tracking.
- **The letter:** at most 150 words, one ask, the link to the report and to `/join`, who sends it and why you received it, and a one-click way to stop. Drafts in EN, IT and ZH are written after Fabio chooses the segments (§4), then approved by him word for word.
- **Honesty rules:** the sender's real name and role; no invented personal connection; no claim of endorsement we do not have; replies go to a person.

## 4. Who gets it: segments and sources
**What already exists (found 7 Dec 2026).** The outreach groundwork of November: the collaboration map of 969 organisations (`data/stakeholders/collab-map.json`, [COLLAB-MAP](COLLAB-MAP.md)), the directories (442 EU, 259 China), the map of 226 EU–China bridge bodies and 133 prioritised stakeholders ([STAKEHOLDERS](STAKEHOLDERS.md)). They hold official websites and contact pages, almost no e-mail addresses, and are not yet human-validated. Roadmap G3 says: *"tailored, human-sent outreach per segment, never mass email; track responses."* The 20,000-message programme departs from that: it can be reconciled only if every segment gets its own letter, each message is individually addressed and sent at a human pace, and replies are tracked. Fabio to confirm (D1).

**Expansion round (started 7 Dec 2026).** To reach large numbers without buying lists, the map is widened to anyone who cooperates EU–China at any level, from official open data: [EXPANSION-BRIEF](outreach/EXPANSION-BRIEF.md); results in `data/outreach/expansion-2026-12/` (CORDIS joint-project participants, universities and Sino-foreign programmes, chambers and industry, cities and regions and friendship bodies, sovereignty and open-source bodies on both sides).

20,000 is only reachable with public institutional addresses. We use no addresses taken from commit logs, GitHub profiles or social media (their terms and GDPR forbid it) and no bought lists.

| Segment | Source | Order of size | Channel notes |
|---|---|---|---|
| ~~A. Italian public administrations~~ (excluded by D1, 7 Dec 2026) (the *linee di indirizzo* audience) | IndicePA open data of official institutional addresses; enriched data already held by the visibilita-pa project | about 20,000+ bodies | institutional or PEC addresses only; Italian letter; reuse licence of the IPA data to be checked |
| B. EU institutions, national and regional OSPOs, ministries, agencies, standards bodies, funders, foundations, universities and research centres, companies in open-source associations | our directory (DIRECTORY-EU: about 400 organisations) plus organisations' own public contact pages | a few thousand after expansion | role addresses (info@, press@, OSPO contact); EN |
| C. Chinese counterparts (KAIYUANSHE, OpenAtom, universities, local industry bodies) | their public contact pages | hundreds | mainland mail delivery is unreliable and PIPL applies; WeChat or a personal introduction works better; ZH |

Whether the 20,000 means segment A, A + B, or something else is decision D1.

**Results of the expansion round (7 Dec 2026, first pass; academia still running).** Counted by registrable domain against the 716 domains already in the map files:

| Segment | Organisations found | New to the map | With a contact page or address |
|---|---|---|---|
| CORDIS (EU-funded projects with a Chinese participant, 690 joint projects: FP7, H2020, Horizon Europe) | 5,984 | about 5,200 | 178 (top 300 only) |
| Academia (universities, research, Sino-foreign programmes) | 560 | about 400 | in progress |
| Sovereignty and open source (both sides) | 302 | about 100 | 234 (94 new) |
| Business (chambers, industry, companies) | 112 | about 53 | 69 (13 with a generic address) |
| Local (cities, regions, friendship bodies) | 80 | about 68 | 26 |
| **Total new, deduplicated** | | **about 5,800** | about 250, 61 with a generic address |

Together with the 969 already mapped, the map now holds about **6,800 organisations**, of which only about 2,500 of the new ones have a website in our data. 53 sources behind bot walls or CAPTCHAs went to `data/outreach/expansion-2026-12/captcha-queue.tsv` for the other research tool.

**Honest estimate against 20,000.** Organisations that cooperate EU–China, found from official open data, come to roughly 7,000 today. A contact-enrichment pass (reading each organisation's own contact page for a generic or role address, politely, 5 s per host) could bring most of the ~2,500 with websites to a usable address; the CORDIS organisations without a website need a search. A second pass (Erasmus+ participants with China, the Chinese Ministry of Education's list of Sino-foreign programmes, CEMR and national twinning registers, chamber member directories) might double the number. **20,000 is therefore reachable only if segment A, the Italian public administrations (about 20,000 bodies, IndicePA), is included**, which is a different audience from the bridge organisations Fabio described. Decision D1 becomes: bridge organisations only (about 7,000–15,000 after more passes, tailored letters) or bridge organisations plus the Italian administrations.

## 5. Legal and technical conditions
**Legal (to be confirmed by an Italian data-protection lawyer before the first send, decision D2).** These are our working assumptions, not advice.
- **GDPR.** Institutional and role addresses carry little personal data, but named addresses do. Basis: legitimate interest (Art. 6(1)(f)) with a written balancing note. Information per Art. 14 in every letter (who we are, source of the address, purpose, how to object). Right to object honoured at once.
- **E-privacy rules on unsolicited e-mail** (Directive 2002/58, Art. 13, and in Italy Art. 130 of the Codice privacy) turn on whether the message is marketing and on whether the recipient is a natural or a legal person. An invitation to a non-commercial study is probably outside "direct marketing", but this is exactly what the lawyer has to confirm for Italy and for any other country we write to.
- **Public bodies:** writing to a public body's official institutional address on a matter in its field is ordinary; the data-reuse licence of the address list still has to be checked.
- **China:** PIPL applies to individuals; write only to institutional addresses and keep volumes small.
- **Records:** a short record of processing, the balancing note and a suppression list (people who objected or bounced), kept hashed.

**Technical.**
- **Never send from the main domain.** `eu-china-commons.eu` mail runs on Google Workspace (SPF `include:_spf.google.com`), which also holds `contact@` and Fabio's account. A bulk campaign there risks suspension of the whole domain. Use a **separate sending subdomain** (for example `mail.eu-china-commons.eu`) with its own SPF, DKIM, DMARC and reverse DNS.
- **Sending service (D3):** an EU-hosted provider whose terms allow this kind of message (candidates: Brevo, Mailjet, Scaleway Transactional Email; terms to be read), or our own server (outbound port 25 is blocked at our host by default and a new IP has no reputation). Provider choice is Fabio's.
- **Rules of the big mailbox providers** (Gmail, Yahoo, Microsoft, in force for bulk senders): SPF + DKIM + DMARC aligned, one-click unsubscribe (RFC 8058 header), complaint rate below 0.3%, no deceptive subject lines.
- **Warm-up ramp:** week 1: 50 a day; week 2: 100; week 3: 200; week 4: 300; then 400–500 a day. Twenty thousand take about 8–9 weeks. Weekdays only, business hours of the recipient's country, spread over the day.
- **Stop rules:** pause automatically if the hard-bounce rate exceeds 2% in a day, a complaint arrives, or a provider warns us.
- **Queue and reporting:** an SQLite queue (recipient, segment, language, state, sent time, result), a daily batch started by a systemd timer, a suppression check before every send, and a daily line in a log. **No tracking pixels and no per-recipient link tracking.** Effects are read from aggregate landing-page counts per segment (GoatCounter, cookieless) and from replies.
- **Replies:** to a monitored address, triaged by Fabio; a short answer template for each type (question, correction, offer to cooperate, objection, bounce).

## 6. Measures of success
- Replies with a correction or a source (count and share).
- Pull requests and issues from outside the team.
- Organisations that name a contact person or agree to a call.
- Mentions of the report in guidelines, procurement notes or policy papers.
- Complaints and objections (target: below 0.1%) and unsubscribes (reported, not hidden).
- Visits to `/report` and `/join` by segment and country.

## 7. Decisions needed from Fabio
| # | Decision | Recommendation |
|---|---|---|
| D1 | **Decided 7 Dec 2026 by Fabio: bridge organisations only (B, C and the expansion segments); the Italian public administrations (A) are out.** Languages still open. | Pilot with B in EN (a few hundred), then widen |
| D2 | Legal check by an Italian lawyer or DPO before any send; who pays and who is named as controller | Yes, before the pilot |
| D3 | **Partly decided 14 Dec 2026: send from a project address.** To protect Workspace, the From address is a project mailbox on a separate sending subdomain (e.g. fabio.pietrosanti@mail.eu-china-commons.eu), Reply-To contact@eu-china-commons.eu. Provider and subdomain name still open. | EU-hosted provider on a separate subdomain |
| D4 | **Decided 14 Dec 2026: Fabio Pietrosanti signs, in his own name.** | done |
| D5 | Start date and daily cap | After the report is published; cap 500 a day |
| D6 | Whether to attach the report or only link it | Link only |

## 8. Work plan
1. **Now (Claude):** the panel keeps checking and correcting the chapters ([LLM-PANEL-REVIEW](LLM-PANEL-REVIEW.md)); this plan is on the roadmap.
2. **After D1–D3:** the landing page `/join` and the report page, the letter drafts, the segment lists with their licence and source recorded, DNS records for the sending subdomain (SPF, DKIM, DMARC), and the queue tool with a dry-run mode that sends nothing.
3. **Pilot:** 50 messages to segment B, read every reply, adjust the letter.
4. **Ramp** as in §5, with a weekly note in this file: sent, delivered, bounced, replies by type, complaints, new contributors.

## Changelog
- 2026-12-14: D4 decided (Fabio Pietrosanti signs). D3 partly: project address as sender. New priority segment added by Fabio: committees, working groups, institutional, political, party and academic bodies at the EU-China and open-source industrial-software intersection (`data/outreach/expansion-2026-12/committees.*`). Erasmus+ evaluated as a contact source (`erasmus.md`).
- 2026-12-07: D1 decided: bridge organisations only, no Italian public administrations. The 20,000 target now depends on more expansion passes and contact enrichment; if the real count is lower, we send fewer, not widen the audience.
- 2026-12-07: first version.
