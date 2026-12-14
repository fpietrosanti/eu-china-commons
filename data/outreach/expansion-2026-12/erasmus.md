# Segment `erasmus`: organisations in Erasmus+ projects with a Chinese participant

Generated 2026-12-14. Nothing was sent. Evidence level B (official Commission lists, not read page by page).

## Verdict: partly usable
- **Yes** as a lawful, bulk, official list of organisation names, countries, roles and (for about 23%) websites of Erasmus+ projects with a Chinese partner: 161 projects, 715 organisations.
- **No** as a contact source: the lists contain no e-mail addresses and no contact pages, only names, type, postal address, region, country and (often empty) website. The project cards carry optional contact persons, but those are personal data published on an opt-in basis for the platform's purpose; we did not collect them and should not.
- **No** for International Credit Mobility (ICM): neither list names the Chinese partner universities (see below).
- Small: 470 organisations new against CORDIS and the collab map, 80 of them with a website. It is a modest addition (higher education, Jean Monnet, capacity building), not a route to thousands.

## Method
1. EU Open Data Portal (data.europa.eu search API, 14 Dec 2026): the only Erasmus+ dataset published by the Commission is "Erasmus+ Mobility Raw Data" (id `erasmus-mobility-raw-data`, DG EAC, KA1 2014-2022 and KA2, xlsx). No project/partner dataset for 2014-2020 or 2021-2027 is on the portal; the rest of the "Erasmus" hits are national or university datasets. The mobility data dictionary itself points to the project lists below.
2. Project Results Platform, page "Projects lists" (https://erasmus-plus.ec.europa.eu/projects/projects-lists): 17 CSV files (also .xls), generated 14 Dec 2026, one coordinator plus up to 100 partner columns per project, each with name, organisation type, address, region, country, website. Files: KA1 mobility per call year 2014-2025 (12), KA2 2014-2020 (cooperation for innovation and good practice, which includes Capacity Building in Higher Education and Strategic Partnerships), KA2 2021-2027 (partnerships for cooperation), KA3 2014-2020, Sports, Jean Monnet. Downloaded one at a time, 5 s apart, standard user agent with a contact address, robots.txt of both hosts checked (the `/programmes/` file path and `/projects/projects-lists` are not disallowed; `/search` is, and we did not use the search UI).
3. Selected every project with at least one participant (coordinator or partner) in CN, HK or MO (HK and MO kept in `country`, counted on the CN side as in the CORDIS segment). Every participant organisation of those projects, both sides, is one record per project (role coordinator or partner). Informal groups of young people would have been dropped; none occurred in these 161 projects. Everything else in the lists is typed as an organisation.
4. Mobility raw data (KA1 2014-2022, KA2): downloaded 10 files (about 600 MB, 5 s apart), filtered for sending or receiving country CN, HK, MO: 5,385 aggregated participants in 1,910 rows. Result: organisation names are blank in all of them (anonymisation), only city and country. Nothing usable as organisation records; kept only as a count (163 Chinese city spellings, about 300 European cities, led by Beijing, Shanghai, Hangzhou, Guangzhou).
5. Dedupe: registrable domain of the website against the 1,051 domains in collab-map, directory, eu-cn and stakeholders files and against the CORDIS segment's domains; plus normalised name plus country against CORDIS. Fields `known_in_map` and `in_cordis` in each record.

## Counts
| | Rows (org x project) | Organisations |
|---|---|---|
| Projects with a Chinese participant | 161 | |
| Records in `erasmus.jsonl` | 1,089 (161 coordinator, 928 partner) | 715 |
| CN side (CN 244 rows, HK 26, MO 7) | 277 | 138 |
| EU 27 | 406 | |
| Other countries (RU, IN, UK, others) | 406 | |
| With a website in the source | | 162 |
| Already in the collab map (by domain) | | 25 |
| Already in CORDIS (domain or name+country) | | 244 |
| **New against both** | | **470** (396 non-Chinese, 79 with a website; 80 new against CORDIS with a website) |
| New against the map only | | 690 (137 with a website) |

By action (projects with a Chinese participant): Capacity Building in Higher Education 47 (43 in 2014-2020, 4 in 2021-2027), Jean Monnet 80 (Chairs 31, Modules 18, Projects 12, Networks 9, Centres of Excellence 8, Policy Debates 2), Capacity Building for youth (ACP, Latin America, Asia) 15, Erasmus Mundus Joint Master Degrees 11, others 8. Only 9 projects from the KA2 2021-2027 list and 9 from the 14 KA1 lists. Jean Monnet: 99 distinct organisations, almost all are the Chinese universities hosting a chair or module, which fits the programme.

Top non-Chinese countries by organisation: RU 43, IT 34, ES 32, DE 31, UK 24, FR 23, IN 21, BE 20.

## Limits of the source
- The lists are project-level. ICM (KA107/KA171) is a bundle of bilateral agreements run by each European university; the Chinese partner universities are not listed in the project lists (only 9 KA1 project entries in 2014-2020 have a Chinese participant, all consortium-type such as Erasmus Mundus) and not named in the mobility data. The 5,385 China-linked mobilities show how large ICM is, but cannot be turned into organisation records. The only routes would be each European university's own list of partner institutions, or national agency lists (not tested).
- Capacity Building 2021-2027 and Erasmus Mundus 2021-2027 are in the EACEA lists that the Funding and Tenders Portal carries, not in these files (only 4 CBHE projects appear, listed under partnerships); Horizon-type CORDIS data already covers the research side.
- Website coverage is 23%; website values are as entered by the beneficiary (may be a project site, not the organisation's).
- Chinese names are in Latin transliteration only.
- Dates: files generated 14 Dec 2026; the list says it is updated regularly. Maximum 38 partners per project is stated on the page (we read up to 100 columns).

## Licence and GDPR
- **Reuse:** the Commission legal notice states EU-owned content is CC BY 4.0, under Decision 2011/833/EU. Attribution used: "Erasmus+ Project Results Platform, European Union, 2026". Logos and third-party rights are excluded. The projects-lists page states no other licence. This allows reuse of the organisation data in our map; confirm with a lawyer that the lists have no specific dataset licence (decision D2).
- **GDPR:** only organisation records are in `erasmus.jsonl`. The platform privacy statement (DG EAC, found by search: https://erasmus-plus.ec.europa.eu/en/erasmus-and-data-protection/project-results-platform) says contact persons' name, phone and e-mail are published only with the opt-in of each person, and kept ten years. That opt-in is for the platform's purpose, so those contacts are not available for our mailing; a legal entity's name can include a person's name (a few small businesses), so the suppression list and a check before any send remain necessary. Postal addresses were deliberately not copied.
- Mobility raw data is aggregated and anonymised by the Commission; we used it only for counts.
- No CAPTCHA was met. The search UI (`/projects/search`) refused an automated request (HTTP 403) and was not pursued; logged in `captcha-queue.tsv` (segment `erasmus`) in case a human wants to read the 161 project cards.

## Caveats
- Chinese-side organisations (138) are partners in EU-funded projects, evidence B for the tie "participated in project X"; whether the cooperation continues is unknown.
- "New" is by domain and by name+country; organisations without a website cannot be matched by domain, so some of the 470 may already be in the map under a different spelling.
- Row-level duplicates: an organisation appears once per project; use `name_en`+`country` to group.

## Files
- `erasmus.jsonl` (1,089 rows); `raw/erasmus/projects-with-cn-participant.csv` (161 projects, derived); `raw/erasmus/SOURCES.txt` (URLs, sha256, sizes; the raw files, 13-148 MB, were not stored). Mobility files: sha256 in the session log only, URLs at https://ec.europa.eu/assets/eac/erasmus-plus/statistics/mobility/ (`Erasmus-KA1-Mobility-Data-<year>.xlsx`, `Erasmus-KA2-Mobility-Data.xlsx`).
