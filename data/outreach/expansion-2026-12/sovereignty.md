# Segment `sovereignty` (7 Dec 2026)

## Method
1. Candidate list of 352 organisations written by the analyst from prior knowledge (not from a scraped list), covering all EU member states plus NO, CH, UK, EU-level bodies, and on the Chinese side open-source alliances and communities, standards bodies, software associations, 21 provincial/municipal industry and IT bureaus, HK and MO bodies. No third-party list or database was copied, so no list licence applies.
2. Each candidate's homepage was fetched once with `curl` (identifying user agent, 1.2 s pause between requests, requests to different hosts, no repeat to the same host except the via-casa retry after at least 5 s). Chinese sites that refused the data centre were retried once via `via-casa` (tunnel was up). Robots.txt was not fetched separately; only the public homepage was requested. No CAPTCHA was attempted.
3. From the homepage were taken: page title, a link to a contact page (link text or URL containing contact/kontakt/contatti/联系 etc.), and `mailto:` addresses whose local part is generic or role (info, contact, press, office...). Named-person addresses were discarded by the filter.
4. Dedupe: registrable domain against the five existing files (993 domains). `known=true` when present.
5. Homepages read are stored (first 12 kB, with URL, date and SHA-256 in a comment) in `raw/sovereignty/NNN.html` (3.6 MB).

## Counts
- Candidates 352; homepage read 302 (evidence A); not read 50.
- Known (already in the map or directory): 183. New: 119 (EU/INTL 112, CN 7).
- With a contact page or generic address: 234 overall; 94 of the 119 new ones.
- Added to `captcha-queue.tsv`: 25 rows (this segment's own additions: bot walls, 403, 412, 418), see below.

## Important limits
- `eu_cn_tie` is deliberately weak: for every record it says that no EU-China tie was read. Records are listed for their sovereignty/open-source/standards remit. A tie, where one exists, has to be found in a second pass; do not read these records as bridge bodies.
- Evidence A means the homepage was read and loaded, not that the remit text was verified in detail; a few titles are empty or generic ("首页") because the page is script-rendered.
- Names that are just acronyms in the list are not errors.
- The candidate list was not exhaustive: Chinese provincial bureaus and city open-source programmes are the weakest part (only 7 new CN records: most refused the data centre or were already known). The map has no province field, so "thin province" could not be measured; provinces were chosen by judgement.
- Some homepage URLs guessed from memory failed (DNS or timeout, code 0), including COPU, CCID, ZSA, Shenzhen/Shanghai open-source associations, Software Heritage, FRS, UNINFO, Swiss Digital Initiative, Open Knowledge Finland and Austria, SUTN, HrOpen. They are not in the output; a second pass should look the right URL up.

## Not read (50): 
403/bot walls: UNE, Clingendael, HCSS, Alan Turing Institute, Sikt, VTT, CEPS, Centre for Cybersecurity Belgium, Ministry of Digital Governance (GR), LSD (LT), NKSC, ASRO, DNSC, BAIT, MDIA, MITA, Anhui, Henan, Tianjin, Cyberport, HKITF, Macao Computer Society; Ifri (503); CAICT (412); Yunnan (418); CYENS (520); CNCS (307 loop). No-answer: the others listed above. Those with a block are in the queue.

## Legal remarks
- Only organisations are recorded. Emails kept are role/generic addresses published on the organisation's own homepage; no personal data was knowingly collected. Raw HTML snippets may contain staff names in page text; they are kept only as evidence copies and must not be mined.
- Contact use for the invitation programme is subject to GDPR/ePrivacy and to the OUTREACH-PLAN rules; Chinese addresses fall under PIPL if personal.
- Site terms were not individually reviewed; only single homepage requests were made.
