# Segment `local`: territorial and civil-society layer (7 Dec 2026)

## Method
1. Looked for registers of EU-China twinnings and subnational ties (CEMR, CPAFFC, Shanghai and Beijing municipal lists, European Commission regional-policy and IUC pages).
2. Probed about 125 candidate organisations (friendship societies, Confucius Institutes, regional agencies, city portals) with one request per host, robots.txt checked, 5 s or more between requests to the same host, honest user agent. Homepage, contact link and generic addresses published on the organisation's own page were recorded; probe results in `raw/local/fetch-probe-1.json` and `-2.json`.
3. About half of the guessed domains did not resolve (national friendship societies of FR, NL, SE, FI, NO, BE, PT, IE, CZ, HU, PL, GR, ES; several Confucius sites). Those are not recorded; a second pass must find the right URLs by search.
4. Evidence is conservative: A only where the organisation's own page was read; regional agencies whose China desk was not read are D (leads).

## Sources and terms
| Source | URL | Terms |
|---|---|---|
| Shanghai friendship cities list (31 European entries read, 25 recorded; Russia/Belarus left out) | https://english.shanghai.gov.cn/en-ListofFriendshipCities/20241018/b25e55eac87e46d3bc637953bb7a569d.html | Government site, no licence stated; facts only reused, no text copied |
| EC regional policy, EU-China cooperation (MoU 2006, CETREGIO, World Cities, IUC, IURC) | https://ec.europa.eu/regional_policy/policy/cooperation/international/china_en | EC reuse policy (CC BY 4.0 in general) |
| Thuringia China-Kompetenz-Platform bibliography on twinnings (leads only) | https://uni-jena.de/unijenamedia/370667/06-staedtepartnerschaften-mit-china-chinakoop-stand-2024-11-07.pdf | Bibliography, not a register; useful for SKEW study, MERICS 2021 "Big fish in small ponds", Heberer/Shpakovskaya 2022 |
| Mendeley dataset "EU cities relations with China" (745 EU cities over 50,000 inhabitants) | https://data.mendeley.com/datasets/2z2n2d3zfp/1 | Page is JavaScript-only; file and licence not retrieved. Best bulk candidate for a second pass |
| Organisation homepages and contact pages | see `tie_source` | Public pages, only generic or role addresses kept |

## Counts
Found 80 organisation records (25 Shanghai twin cities and regions, 17 societies, institutes and cultural bodies, programme and network bodies, 29 regional agencies and city administrations). New (domain not in the existing files) 77, known 3. With a contact (page, form or generic address) 26. Evidence: B 28, A 15, C 4, D 33.

## Not done
- No Chinese-side register read: CPAFFC blocked the datacentre (HTTP 418). Beijing, Guangdong, Zhejiang, Jiangsu and other provincial foreign-affairs offices and their Brussels or European offices not covered. Queued, see `captcha-queue.tsv` (10 entries from this segment).
- CEMR twinning database not located; IUC/IURC city pairings blocked (403).
- No complete twinning register compiled: only Shanghai's. Beijing, Chongqing, Guangzhou, Chengdu lists are the obvious next ones; Wikipedia list pages (CC BY-SA) are usable as leads (C).
- Friendship societies of most member states not found at guessed URLs; Comité France-Chine not found (a body of that name could not be confirmed).
- Confucius Institutes: only five read plus CLEC; status of closures (Sweden, Netherlands, Belgium, France, Denmark partial) not verified here. The In the Name of Confucius "Cutting Ties" list is the reference to check.
- Regional China desks (Lombardy, Bavaria, Catalonia, Flanders) not read beyond homepage.

## Legal remarks
- Only organisations recorded. One address on romania-china.ro was a private-looking yahoo address and was dropped. Pages read also showed staff names (for example the Asienhaus China programme leadership change); not recorded.
- Shanghai list has no stated licence; only the facts (pairing, year) are used.
- Chinese diaspora association (Lithuania) and Chinese state cultural centres are listed neutrally as organisations; inclusion is not an endorsement.
