# Editorial outlets in Europe: contributions on EU-China / digital commons (ticket #4)

Retrieved 2026-12-15. Data: `europe.jsonl` (46 records). Nothing sent, nothing committed. Method: official submission page read (curl with identifying UA, robots.txt honoured, 5 s per host) or WebFetch; level A only where the rule text was read on the outlet's own page. Fit scores (1-5) are the analyst's estimate, not evidence.

## Counts
- 46 records: level A 26 (of which 4 are "page read, no rule"), B 1, D 19 (leads, page blocked or not found).
- accepts_unsolicited: yes 14, no 2 (ECFR; MERICS has no inbound route, recorded as no), by-invitation-only 1 (EUIdeas), unclear 29.
- Paid: no 2 stated (Social Europe, t3n); all others unknown. No outlet read states a fee.
- Audience/reach: no figure read for any outlet; all "unknown".
- 9 hosts returned HTTP 403 and are logged in `data/outreach/expansion-2026-12/captcha-queue.tsv` (segment editorial-eu); no CAPTCHA seen, nothing bypassed.

## Ranked top 25 (fit x confirmed route)
1. netzpolitik.org (DE): pitch to cr@netzpolitik.org, digital policy core, A.
2. Social Europe: portal, 800-1,200 words, unpaid, non-exclusive licence, A.
3. LSE EUROPP: 800-1,200 words, 2-week reply, A.
4. IPS Journal (FES): editor@ips-journal.eu, 800-1,200 words, exclusive, A.
5. EUalive: opinion@eualive.net, max 1,000 words, A.
6. RUSI Commentary: pitch to editor, max 1,500 words, event-hooked, A.
7. The Conversation UK: academics only, needs a university co-author, A.
8. Verfassungsblog: open to submissions, legal angle on digital sovereignty/CRA, A.
9. t3n (DE): gastartikel@t3n.de, unpaid, dated page, A.
10. derStandard.at (AT): debatten@derStandard.at, A.
11. Green European Journal: pitch form, long reads 1,800-2,500 words, A.
12. Europe's Futures (Edinburgh): europeanfutures@ed.ac.uk, A, weak topical fit.
13. Heinrich-Böll-Stiftung EU: pitch to programme head, A.
14. EUobserver opinion: editor's essay only (B), 800 words.
15. MERICS: best topic fit, but only own experts; approach for co-publication/quote (A, no inbound route).
16. OpenForum Europe: open-source policy; partnership route, no rule read.
17. HIIG Digital Society Blog: accepts "guests" per page, no rule.
18. Euractiv: fit 4, page blocked (D).
19. Science|Business: fit 4, no rule read (D).
20. Le Grand Continent: "Soumettre un papier" link reported (D).
21. Clingendael Spectator: guidelines blocked (D).
22. CEPS: blocked (D).
23. Carnegie Europe Strategic Europe: no pitch page found (D).
24. Chatham House: blocked (D).
25. Politico Europe / Table.Media / Heise (tie): rules unread (D).

Not worth pursuing: ECFR (explicitly closed), SWP, EPC, Bruegel (no route found), openDemocracy (geographic scope), ELN (arms control).

## Gaps
- No country-specific outlets read for PL, SE, ES (only Elcano), PT, GR, CZ, HU, IE, BE (Egmont, ELIAMEP: no rule found via search), NL, CH, NO, FR/IT media. A native-language pass is needed (e.g. Kultura Liberalna, UI Brief, AMO, IIEA, NZZ, Aftenposten, Les Echos, Il Sole 24 Ore, Wired Italia status).
- Blocked or not found: Euractiv, Politico Europe, Table.Media, Tagesspiegel Background, heise, Euronews, CEPS, Chatham House, IFRI, Clingendael, Internet Policy Review, IAI.
- Search tool cannot access euractiv.com and politico.eu at all.
- Payment, licence and reach are unknown for most; none verified. Some page details (Conversation paid/licence, derStandard) came via search summaries and are marked unknown.
- Out-of-region pages also read and dropped: East Asia Forum (accepts unsolicited, ~800 words), outside the Europe scope.
- Two pages (t3n 2018, EUobserver essay) may be outdated.
