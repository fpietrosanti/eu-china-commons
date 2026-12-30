# Method: Italy-China bilateral mapping (ticket #8), for reuse in other member states

Result: 30 rows, 18 with a published mailbox (11 university centres/Confucius, 2 Chinese state offices, 2 associations, 1 chamber, 1 think tank, 1 diaspora, 1 more via China Center). Target of 50 not reached: most Italian Italy-China associations have no readable own site.

## Steps that worked
1. Dedupe first: grep registrable domains and emails in expansion-2026-12/*.jsonl and mailing/queue.tsv. University domains already present (generic rows with no email) were NOT treated as duplicates for Confucius Institutes/centres, which are separate orgs with their own mailbox.
2. Best yield: search "Istituto Confucio <city> contatti" (one search returned 7 institutes), then WebFetch each /contatti page (A evidence in one call).
3. Chinese state bodies: embassy/consulate homepages give the link "Chi siamo & Contattaci" (/lxwm/); the consulate page listed per-office mailboxes (consular, MOFCOM commercial office). Embassy site publishes none.
4. Chamber/foundation: fetch the homepage footer; one page often lists info@ plus the contact URL.
5. Think tanks/centres: guess "/contatti" or "/contacts" on the org's domain; search snippets with "Contatti" in the title are usually the right URL.
6. Searches by generic type ("associazione italo-cinese", "gemellaggio", "China desk") mostly returned PDFs and news, little signal; use them only to harvest names, then fetch the org site.
7. Weak spots: Chinese diaspora associations and twinning committees rarely have own sites; Sant'Anna/IAI/ISPI sites block automated fetches (403/Anubis); WebFetch cannot read JS-protected emails. Evidence D rows keep email empty even when a snippet suggests an address.
8. Suggested next passes: Chinese-language search (e.g. 意大利华人社团), regional registries of associations, Assocamerestero list, Camera di commercio China desks.

## Rules (inclusion template for other member states)
- Confucius Institutes/Classrooms in the country: IN (all found).
- Public administrations (ministries, regions, municipalities, agencies): IN only with a specific China function, project or named China referent; add field "china_function": "<what, source URL>". Otherwise leave out.
- Media/journalists: IN only if specifically at the country-China intersection (outlets or sections covering China from that country, diaspora media); add "media": true and "it_cn_specific": "<why>" (use the country code in the field name per country, e.g. fr_cn_specific). Generic outlets out.
- Chinese state bodies in the country (embassy, consulates, commercial/education/culture offices): side 'CN', country = host country.
- Record only a published mailbox on the org's own domain; named-person address only if the org publishes it as the contact point (flag in note). Never invent; unread = evidence D, empty email.
- Skipped on dedupe in this pass: IAI, ISPI (domains already in with no email; iai.it publishes segreteria@iai.it).

## Second pass (bilateral-IT2.jsonl, 50 rows, all with a mailbox seen on the org's own page)
- WebSearch finds almost no small associations. What worked: DuckDuckGo HTML in the shared Chrome (scratch script, same CDP port: duckduckgo.com/html/?q=...), one query per city and type ("associazione Italia Cina <city> contatti", "scuola lingua cultura cinese <city>"), then cdp_contacts.js on each org's own contact page. About 1 in 2 candidates yielded a mailbox.
- Chinese-language queries (意大利 华人 媒体 联系我们) give Chinese-media and diaspora sites; many are JS-only or show a Cloudflare check (huarenwang.com recorded as challenge, skipped; aaccci.it challenge, skipped).
- 11 rows carry only a free-mail/PEC address published on the org's own site (no own domain); 17 rows have evidence B (China tie from name/listing not checked in depth).
- Weak: Napoli, Bari, Palermo, Genova (few own sites); Prato diaspora associations have no readable sites; Confucio Roma (istitutoconfucio.it) shows an anti-robot check.
- Dedupe note: Confucius Institute Milano (unimi) was already in queue; unive/unior/unicatt departments and centres were kept as separate units.
