# Segment `cordis`: organisations in EU-funded projects with Chinese participants

Generated 2026-12-07 from CORDIS bulk open data. Nothing was sent.

## Method
1. Downloaded the CORDIS CSV bundles for FP7, Horizon 2020 and Horizon Europe (the `organization.csv` file is inside each projects zip; the separate `...organizations-csv.zip` URLs return 404). Files used: `project.csv`, `organization.csv`, `legalBasis.csv`, `topics.csv`.
2. Selected every project with at least one participant with country CN, HK or MO and at least one participant from elsewhere ("joint project"). Projects whose participants are all CN/HK/MO (44 in FP7) are excluded. CORDIS codes EL and UK were mapped to GR and GB.
3. Every participant organisation of those projects, on both sides, is one record. Identity is the CORDIS `organisationID`; records with the same normalised name and country are merged. `joint_projects` counts distinct joint projects per organisation across the three programmes.
4. `type` maps the CORDIS `activityType` (HES=university, REC=research-centre, PRC=company, PUB=public-agency, OTH=other); `cordis_type` keeps the original code. `side`: CN for CN/HK/MO (HK/MO flagged in `cn_hk_mo_flag`), EU for the 27 member states, INTL for all other countries (UK, CH, NO, US, associated countries and so on).
5. `top_projects`: the two most recent projects by start date plus the project with the largest EC contribution (third slot filled by the next most recent if it is the same). Each carries programme (legal basis) and topic codes.
6. Tracks per project are keyword flags (regular expressions) on title, keywords, topic titles and acronym, plus objective text for software, open-source, AI, cybersecurity, computing and standards, plus programme codes (H2020-EU.2.1.x, FP7-ICT, FP7-NMP, HORIZON.2.4). Organisation tracks are the union over its joint projects. This is automatic and imprecise: `standards` in particular over-matches because the objective text often mentions "standard"; treat flags as leads.
7. `known` = registrable domain of the CORDIS website already appears in collab-map, directory, eu-cn or stakeholders files (domain match only; organisations without a website are never marked known, so some known bodies remain unmarked).
8. Contacts: for the top 300 by joint projects only, the homepage was fetched once (robots.txt honoured, over 5 s between requests per host, one request at a time, no via-casa), and a link containing contact/kontakt/联系 and a generic or role address (info@, contact@, press@ and similar) on that page were recorded. `kind` = `generic` when such an address was on the page, `contact-form` when only a contact page URL was found (the page itself was not read), otherwise `none`. CORDIS's own `contactForm` field points to the EC portal and was not used. All others: contact none.

## Sources and terms
- CORDIS bulk downloads, https://cordis.europa.eu/data/cordis-h2020projects-csv.zip , cordis-HORIZONprojects-csv.zip , cordis-fp7projects-csv.zip (also on data.europa.eu). Reuse under the Commission reuse policy (Decision 2011/833/EU), effectively CC BY 4.0: attribute "European Union, CORDIS".
- Release dates: H2020 and Horizon Europe 5 Nov 2026; FP7 23 Dec 2024.
- Raw zips (33, 55 and 38 MB) exceed the 20 MB limit and were not stored. A derived extract of the joint participations is in `raw/cordis/joint-participations.csv`. Hashes: see `raw/cordis/SOURCES.txt`.

## Counts
- Joint projects: 690 (FP7 243, H2020 300, Horizon Europe 147); 294 carry at least one digital/ICT/industrial-tech flag (FP7 92, H2020 124, HE 78).
- Project flags: standards 103, digital 92, ict 81, ai 80, computing 51, industrial-tech 46, software 43, data 19, open-source 15, cybersecurity 8.
- Organisations found: 5984 (EU 3637, INTL 1810, CN side 537).
- New (website domain not in earlier files): 5827; known: 157.
- With a contact: 178 (of which with a generic address 26); the rest none.
- Organisations without a website in CORDIS: 3106.

## Totals by country (organisations / participations in joint projects)
| Country | Organisations | Participations |
|---|---|---|
| GB | 474 | 1309 |
| CN | 521 | 1249 |
| DE | 544 | 1147 |
| FR | 435 | 912 |
| IT | 416 | 908 |
| ES | 426 | 849 |
| NL | 252 | 616 |
| BE | 246 | 501 |
| GR | 143 | 339 |
| US | 154 | 303 |
| SE | 118 | 290 |
| CH | 109 | 274 |
| PT | 147 | 242 |
| DK | 92 | 225 |
| AT | 113 | 221 |
| FI | 91 | 213 |
| NO | 81 | 210 |
| PL | 107 | 169 |
| IE | 68 | 150 |
| CZ | 85 | 144 |
| HU | 69 | 112 |
| BR | 48 | 105 |
| IN | 61 | 101 |
| JP | 50 | 99 |
| CA | 51 | 97 |
| AU | 37 | 95 |
| TR | 72 | 93 |
| RU | 66 | 88 |
| SI | 43 | 81 |
| RO | 60 | 80 |
| ZA | 27 | 78 |
| IL | 50 | 78 |
| KR | 43 | 63 |
| AR | 28 | 60 |
| HK | 14 | 56 |
| BG | 33 | 52 |
| UA | 32 | 43 |
| CY | 34 | 41 |
| TH | 23 | 38 |
| RS | 30 | 38 |
| VN | 28 | 35 |
| CL | 24 | 32 |
| HR | 27 | 32 |
| SK | 23 | 31 |
| MY | 15 | 29 |
| EE | 15 | 28 |
| LT | 19 | 28 |
|  | 20 | 27 |
| NZ | 14 | 27 |
| LU | 11 | 23 |
| CO | 16 | 22 |
| TW | 13 | 22 |
| MX | 11 | 21 |
| MA | 10 | 17 |
| KE | 14 | 16 |
| LV | 11 | 15 |
| PH | 12 | 15 |
| SG | 4 | 13 |
| ID | 12 | 13 |
| IS | 8 | 12 |
| EG | 10 | 12 |
| TN | 11 | 12 |
| MT | 9 | 11 |
| SA | 4 | 8 |
| ET | 6 | 8 |
| BY | 6 | 8 |
| IR | 7 | 8 |
| PE | 6 | 8 |
| KZ | 3 | 7 |
| BD | 7 | 7 |
| EC | 7 | 7 |
| GE | 7 | 7 |
| NG | 5 | 6 |
| CU | 6 | 6 |
| KH | 6 | 6 |
| UY | 4 | 5 |
| CR | 4 | 5 |
| GH | 4 | 5 |
| BA | 5 | 5 |
| GL | 2 | 4 |
| SN | 2 | 4 |
| BO | 2 | 4 |
| MO | 2 | 4 |
| PK | 3 | 4 |
| NP | 3 | 4 |
| FO | 3 | 4 |
| CV | 2 | 3 |
| AM | 3 | 3 |
| BW | 3 | 3 |
| MK | 3 | 3 |
| DZ | 3 | 3 |
| VE | 1 | 2 |
| MZ | 1 | 2 |
| CI | 2 | 2 |
| TZ | 2 | 2 |
| ME | 2 | 2 |
| CM | 2 | 2 |
| TG | 2 | 2 |
| SR | 1 | 1 |
| MN | 1 | 1 |
| DO | 1 | 1 |
| PY | 1 | 1 |
| MG | 1 | 1 |
| GI | 1 | 1 |
| LY | 1 | 1 |
| NE | 1 | 1 |
| ML | 1 | 1 |
| PF | 1 | 1 |
| NC | 1 | 1 |
| AO | 1 | 1 |
| MW | 1 | 1 |
| UG | 1 | 1 |
| LA | 1 | 1 |
| LK | 1 | 1 |
| UZ | 1 | 1 |
| KG | 1 | 1 |
| QA | 1 | 1 |
| OM | 1 | 1 |
| MC | 1 | 1 |
| NI | 1 | 1 |
| ZM | 1 | 1 |
| LI | 1 | 1 |

## Totals by organisation type
| Side | CORDIS type | Organisations | Participations |
|---|---|---|---|
| CN | HES Higher or secondary education | 180 | 772 |
| CN | REC Research organisation | 131 | 252 |
| CN | PRC Private for-profit | 144 | 170 |
| CN | PUB Public body | 54 | 74 |
| CN | OTH Other | 19 | 27 |
| CN |  Not given | 9 | 14 |
| EU | HES Higher or secondary education | 619 | 2604 |
| EU | PRC Private for-profit | 1711 | 2118 |
| EU | REC Research organisation | 674 | 1955 |
| EU | OTH Other | 364 | 458 |
| EU | PUB Public body | 243 | 296 |
| EU |  Not given | 26 | 29 |
| INTL | HES Higher or secondary education | 637 | 2053 |
| INTL | PRC Private for-profit | 557 | 640 |
| INTL | REC Research organisation | 311 | 589 |
| INTL | PUB Public body | 140 | 213 |
| INTL | OTH Other | 153 | 172 |
| INTL |  Not given | 12 | 13 |

## Top 100 organisations by joint projects
| # | Organisation | Ctry | Type | Joint | Digital | Tracks | Latest project |
|---|---|---|---|---|---|---|---|
| 1 | CENTRE NATIONAL DE LA RECHERCHE SCIENTIFIQUE CNRS | FR | REC | 77 | 31 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | Razorege |
| 2 | TSINGHUA UNIVERSITY | CN | HES | 67 | 30 | ai,computing,cybersecurity,data,digital,ict,industrial-tech,open-source,software,standards | NEWPATHWAYS |
| 3 | AGENCIA ESTATAL CONSEJO SUPERIOR DE INVESTIGACIONES CIENTIFICAS | ES | REC | 66 | 28 | ai,computing,data,digital,ict,industrial-tech,software,standards | 3D-UPCAT |
| 4 | STICHTING WAGENINGEN RESEARCH | NL | REC | 51 | 9 | digital,ict,industrial-tech,software,standards | NEXRUR |
| 5 | WAGENINGEN UNIVERSITY | NL | HES | 49 | 14 | ai,data,digital,industrial-tech,open-source,software,standards | MARVELA |
| 6 | INSTITUT NATIONAL DE RECHERCHE POUR L'AGRICULTURE, L'ALIMENTATION ET L'ENVIRONNEMENT | FR | REC | 47 | 14 | ai,data,industrial-tech,software,standards | AGRI4POL |
| 7 | CONSIGLIO NAZIONALE DELLE RICERCHE | IT | REC | 46 | 24 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | SURE-SOIL |
| 8 | Zhejiang University | CN | HES | 43 | 20 | ai,computing,data,digital,ict,industrial-tech,software,standards | In-Stress |
| 9 | KATHOLIEKE UNIVERSITEIT LEUVEN | BE | HES | 42 | 14 | ai,computing,cybersecurity,data,digital,ict,industrial-tech,open-source,software,standards | EXPOSES |
| 10 | MAX-PLANCK-GESELLSCHAFT ZUR FORDERUNG DER WISSENSCHAFTEN EV | DE | REC | 39 | 15 | ai,computing,data,digital,ict,industrial-tech,software,standards | QNBTechPole |
| 11 | FRAUNHOFER GESELLSCHAFT ZUR FORDERUNG DER ANGEWANDTEN FORSCHUNG EV | DE | REC | 38 | 27 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | CONNECT-NM |
| 12 | UNIVERSITY OF WARWICK | GB | HES | 37 | 20 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | SMART |
| 13 | JRC -JOINT RESEARCH CENTRE- EUROPEAN COMMISSION | BE | REC | 37 | 17 | ai,data,digital,ict,industrial-tech,open-source,software,standards | BRIDGE |
| 14 | AARHUS UNIVERSITET | DK | HES | 37 | 12 | ai,computing,industrial-tech,software,standards | LEASE |
| 15 | EIDGENOESSISCHE TECHNISCHE HOCHSCHULE ZUERICH | CH | HES | 36 | 19 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | M4G |
| 16 | PEKING UNIVERSITY | CN | HES | 36 | 11 | ai,computing,data,digital,ict,software,standards | M4G |
| 17 | DANMARKS TEKNISKE UNIVERSITET | DK | HES | 36 | 9 | ai,ict,industrial-tech,standards | rePLANT |
| 18 | THE CHANCELLOR, MASTERS AND SCHOLARS OF THE UNIVERSITY OF OXFORD | GB | HES | 35 | 10 | ai,computing,data,digital,ict,industrial-tech,software,standards | M4G |
| 19 | IMPERIAL COLLEGE OF SCIENCE TECHNOLOGY AND MEDICINE | GB | HES | 33 | 9 | ai,computing,ict,industrial-tech,software,standards | IGNIDTE |
| 20 | ALMA MATER STUDIORUM - UNIVERSITA DI BOLOGNA | IT | HES | 32 | 10 | ai,computing,data,digital,ict,industrial-tech,software,standards | CONNECT-NM |
| 21 | UNIVERSITEIT GENT | BE | HES | 31 | 12 | ai,computing,data,digital,ict,industrial-tech,software,standards | C4EtOH |
| 22 | THE UNIVERSITY OF MANCHESTER | GB | HES | 29 | 16 | ai,computing,cybersecurity,data,digital,ict,industrial-tech,software,standards | C4EtOH |
| 23 | KARLSRUHER INSTITUT FUER TECHNOLOGIE | DE | HES | 28 | 16 | ai,computing,data,digital,ict,standards | LEASE |
| 24 | THE UNIVERSITY OF EDINBURGH | GB | HES | 28 | 13 | ai,computing,digital,ict,industrial-tech,software,standards | MultiOrder |
| 25 | THE CHANCELLOR MASTERS AND SCHOLARS OF THE UNIVERSITY OF CAMBRIDGE | GB | HES | 28 | 8 | ai,computing,data,digital,ict,open-source,software,standards | FLUXIONIC |
| 26 | ETHNIKO KENTRO EREVNAS KAI TECHNOLOGIKIS ANAPTYXIS | GR | REC | 27 | 19 | ai,computing,data,digital,ict,open-source,software,standards | AIOLIA |
| 27 | UNIVERSITY COLLEGE LONDON | GB | HES | 27 | 15 | ai,computing,data,digital,ict,industrial-tech,standards | SemPER |
| 28 | THE UNIVERSITY OF SHEFFIELD | GB | HES | 27 | 9 | ai,computing,data,digital,ict,industrial-tech,open-source,standards | CATALYSE |
| 29 | TECHNISCHE UNIVERSITEIT DELFT | NL | HES | 26 | 14 | ai,digital,ict,industrial-tech,software,standards | QNBTechPole |
| 30 | UNIVERSITY OF LEEDS | GB | HES | 26 | 14 | ai,computing,digital,ict,industrial-tech,open-source,software,standards | TRACER |
| 31 | COMMISSARIAT A L ENERGIE ATOMIQUE ET AUX ENERGIES ALTERNATIVES | FR | REC | 26 | 13 | ai,computing,data,digital,ict,industrial-tech,open-source,standards | AIOLIA |
| 32 | POLITECNICO DI MILANO | IT | HES | 26 | 11 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | M4G |
| 33 | ARISTOTELIO PANEPISTIMIO THESSALONIKIS | GR | HES | 25 | 13 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | IntercropValuES |
| 34 | THE UNIVERSITY OF BIRMINGHAM | GB | HES | 25 | 11 | ai,computing,digital,ict,industrial-tech,open-source,software,standards | EU-CHINA-BRIDGE |
| 35 | CHALMERS TEKNISKA HOGSKOLA AKTIEBOLAG | SE | HES | 25 | 10 | ai,data,digital,ict,standards | RESOLVE |
| 36 | THE REGENTS OF THE UNIVERSITY OF CALIFORNIA | US | HES | 24 | 14 | ai,computing,data,digital,ict,standards | M4G |
| 37 | UNIVERSIDAD POLITECNICA DE MADRID | ES | HES | 24 | 13 | computing,data,digital,ict,industrial-tech,open-source,software,standards | CONNECT-NM |
| 38 | UNIVERSITA DEGLI STUDI DI PADOVA | IT | HES | 24 | 11 | ai,computing,data,digital,ict,industrial-tech | MONUGEO |
| 39 | SHANGHAI JIAO TONG UNIVERSITY | CN | HES | 24 | 9 | ai,computing,data,digital,ict,open-source,software,standards | CORNO GRANDE |
| 40 | NEDERLANDSE ORGANISATIE VOOR TOEGEPAST NATUURWETENSCHAPPELIJK ONDERZOEK TNO | NL | REC | 24 | 8 | digital,ict,industrial-tech,open-source,software,standards | LEON-T |
| 41 | THE UNIVERSITY OF HONG KONG | HK | HES | 23 | 12 | ai,digital,ict,industrial-tech,open-source,software,standards | SAFARI |
| 42 | UNIVERSITY OF NEWCASTLE UPON TYNE | GB | HES | 23 | 10 | ai,computing,cybersecurity,digital,ict,industrial-tech,software,standards | C4EtOH |
| 43 | HELSINGIN YLIOPISTO | FI | HES | 22 | 11 | ai,computing,data,digital,ict,industrial-tech,software,standards | DP-FOBI |
| 44 | UNIVERSITY COLLEGE DUBLIN, NATIONAL UNIVERSITY OF IRELAND, DUBLIN | IE | HES | 22 | 11 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | INT2ACT |
| 45 | UNIVERSITAET FUER BODENKULTUR WIEN | AT | HES | 22 | 8 | ai,computing,open-source,software,standards | SAFARI |
| 46 | UNIVERSITEIT UTRECHT | NL | HES | 22 | 7 | ai,computing,data,digital,ict,open-source,standards | C-BLUES |
| 47 | KOBENHAVNS UNIVERSITET | DK | HES | 22 | 5 | ai,data,digital,ict,industrial-tech,software,standards | TRACER |
| 48 | SVERIGES LANTBRUKSUNIVERSITET | SE | HES | 21 | 8 | ai,industrial-tech,open-source,software,standards | DP-FOBI |
| 49 | FUDAN UNIVERSITY | CN | HES | 21 | 6 | ai,computing,digital,ict,industrial-tech,standards | Razorege |
| 50 | CHINA AGRICULTURAL UNIVERSITY | CN | HES | 21 | 3 | computing,data,digital,ict,industrial-tech,standards | MARVELA |
| 51 | RHEINISCH-WESTFAELISCHE TECHNISCHE HOCHSCHULE AACHEN | DE | HES | 20 | 13 | ai,computing,digital,ict,industrial-tech,open-source,software,standards | IGNIDTE |
| 52 | THE UNIVERSITY OF NOTTINGHAM | GB | HES | 20 | 9 | ai,computing,data,digital,software,standards | LACEGAL |
| 53 | UNIVERSITY OF SOUTHAMPTON | GB | HES | 19 | 12 | ai,computing,cybersecurity,data,digital,ict,software,standards | INT2ACT |
| 54 | DEUTSCHES ZENTRUM FUR LUFT - UND RAUMFAHRT EV | DE | REC | 19 | 7 | ai,computing,digital,ict,open-source,standards | NDC ASPECTS |
| 55 | UNIVERSITY OF SURREY | GB | HES | 18 | 13 | ai,computing,cybersecurity,digital,ict,industrial-tech,software,standards | THUNDER |
| 56 | UPPSALA UNIVERSITET | SE | HES | 18 | 12 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | ClimTip |
| 57 | INTERNATIONALES INSTITUT FUER ANGEWANDTE SYSTEMANALYSE | AT | REC | 18 | 7 | ai,computing,open-source,software,standards | BioClima |
| 58 | NORGES TEKNISK-NATURVITENSKAPELIGE UNIVERSITET NTNU | NO | HES | 18 | 6 | ai,computing,digital,industrial-tech,standards | BioClima |
| 59 | THE UNIVERSITY OF EXETER | GB | HES | 18 | 6 | ai,computing,cybersecurity,ict,software,standards | INSTANT |
| 60 | ETHNICON METSOVION POLYTECHNION | GR | HES | 17 | 9 | ai,digital,ict,industrial-tech,software,standards | C4EtOH |
| 61 | UNIVERSITEIT TWENTE | NL | HES | 17 | 8 | ai,computing,digital,ict,software,standards | SAFARI |
| 62 | UNIVERZA V LJUBLJANI | SI | HES | 17 | 6 | ai,digital,ict,industrial-tech,standards | AGRI4POL |
| 63 | THE UNIVERSITY OF LIVERPOOL | GB | HES | 17 | 5 | ai,digital,ict,industrial-tech,software,standards | SAFE-WIND |
| 64 | INRAE TRANSFERT SAS | FR | PRC | 17 | 4 | ai,data,software,standards | AGRI4POL |
| 65 | UNIVERSITEIT MAASTRICHT | NL | HES | 16 | 10 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | ENSURED |
| 66 | ECOLE POLYTECHNIQUE FEDERALE DE LAUSANNE | CH | HES | 16 | 9 | ai,computing,digital,ict,open-source,software,standards | FLUXIONIC |
| 67 | KAROLINSKA INSTITUTET | SE | HES | 16 | 7 | ai,computing,digital,ict,industrial-tech,standards | IGNIDTE |
| 68 | THE QUEEN'S UNIVERSITY OF BELFAST | GB | HES | 16 | 7 | ai,computing,data,digital,software,standards | PARADISE |
| 69 | ASTON UNIVERSITY | GB | HES | 16 | 6 | ai,computing,ict,industrial-tech | SMART |
| 70 | UNIVERSITA DEGLI STUDI DI MILANO | IT | HES | 16 | 6 | ai,digital,ict,industrial-tech,software | SemPER |
| 71 | UNIVERSITAT DE BARCELONA | ES | HES | 16 | 5 | ai,computing,digital,ict,standards | SemPER |
| 72 | CENTRE DE COOPERATION INTERNATIONALE EN RECHERCHE AGRONOMIQUE POUR LEDEVELOPPEMENT - C.I.R.A.D. EPIC | FR | REC | 16 | 3 | software,standards | ACROPICS |
| 73 | FONDAZIONE CENTRO EURO-MEDITERRANEOSUI CAMBIAMENTI CLIMATICI | IT | REC | 16 | 3 | ai,computing,standards | Razorege |
| 74 | TECHNISCHE UNIVERSITAET MUENCHEN | DE | HES | 15 | 10 | ai,computing,digital,ict,industrial-tech,open-source,standards | IGNIDTE |
| 75 | HONG KONG POLYTECHNIC UNIVERSITY | CN | HES | 15 | 9 | ai,computing,cybersecurity,data,digital,ict,industrial-tech,software,standards | OPTIMALMINE |
| 76 | KUNGLIGA TEKNISKA HOEGSKOLAN | SE | HES | 15 | 9 | ai,computing,data,digital,ict,standards | RESOLVE |
| 77 | LUDWIG-MAXIMILIANS-UNIVERSITAET MUENCHEN | DE | HES | 15 | 9 | ai,cybersecurity,ict,industrial-tech,software,standards | INT2ACT |
| 78 | POLITECNICO DI TORINO | IT | HES | 15 | 9 | ai,computing,data,digital,ict,industrial-tech,software,standards | SMART |
| 79 | UNIVERSITE D'AIX MARSEILLE | FR | HES | 15 | 9 | ai,computing,digital,ict,industrial-tech,software,standards | SemPER |
| 80 | TEKNOLOGIAN TUTKIMUSKESKUS VTT OY | FI | REC | 15 | 8 | ai,computing,data,digital,ict,industrial-tech,open-source,software,standards | CONNECT-NM |
| 81 | UNIVERSITETET I OSLO | NO | HES | 15 | 8 | ai,computing,digital,ict,industrial-tech,software,standards | CoBioPovCli |
| 82 | HUAZHONG UNIVERSITY OF SCIENCE AND TECHNOLOGY | CN | HES | 15 | 6 | ai,computing,cybersecurity,digital,ict,standards | CUPOLA |
| 83 | IDRYMA TECHNOLOGIAS KAI EREVNAS | GR | REC | 15 | 6 | ai,computing,digital,ict,standards | C-BLUES |
| 84 | Tianjin University | CN | HES | 15 | 6 | ai,computing,digital,ict,software,standards | LEASE |
| 85 | CONSIGLIO PER LA RICERCA IN AGRICOLTURA E L'ANALISI DELL'ECONOMIA AGRARIA | IT | REC | 15 | 3 | data,digital,software | GREENCOOP |
| 86 | UNIVERSITAT DE VALENCIA | ES | HES | 14 | 9 | ai,computing,digital,ict,industrial-tech,software,standards | SURE-SOIL |
| 87 | UNIVERSIDADE DE SAO PAULO | BR | HES | 14 | 6 | ai,computing,data,standards | SemPER |
| 88 | UNIVERSITAT POLITECNICA DE CATALUNYA | ES | HES | 14 | 6 | ai,computing,digital,ict,software,standards | CIRCLE |
| 89 | UNIVERSITAT POLITECNICA DE VALENCIA | ES | HES | 14 | 6 | ai,computing,data,digital,ict,industrial-tech,standards | GREENART |
| 90 | GEOPONIKO PANEPISTIMION ATHINON | GR | HES | 14 | 4 | ai,computing,digital,ict,industrial-tech,standards | TRACER |
| 91 | SOCIEDADE PORTUGUESA DE INOVACAO CONSULTADORIA EMPRESARIAL E FOMENTO DA INOVACAO SA | PT | PRC | 14 | 3 | data,digital,ict,industrial-tech,open-source,software,standards | ECONUTRI |
| 92 | UNIVERSITY OF CAPE TOWN | ZA | HES | 14 | 2 | ai,standards | Razorege |
| 93 | CONSEJO NACIONAL DE INVESTIGACIONES CIENTIFICAS Y TECNICAS (CONICET) | AR | REC | 13 | 9 | ai,computing,data,ict,industrial-tech,standards | SemPER |
| 94 | UNIVERSITA DI PISA | IT | HES | 13 | 9 | ai,data,digital,ict,standards | NEUTRAWEED |
| 95 | EREVNITIKO PANEPISTIMIAKO INSTITOUTO SYSTIMATON EPIKOINONION KAI YPOLOGISTON | GR | REC | 13 | 8 | ai,computing,data,digital,ict,open-source,software,standards | BioClima |
| 96 | TONGJI UNIVERSITY | CN | HES | 13 | 8 | ai,computing,ict,industrial-tech,software,standards | GRID |
| 97 | AALBORG UNIVERSITET | DK | HES | 13 | 7 | ai,digital,ict,software,standards | PRO-SLIDE |
| 98 | RIJKSUNIVERSITEIT GRONINGEN | NL | HES | 13 | 7 | ai,computing,data,digital,ict,industrial-tech,software,standards | STE-CA-HYDROGEN |
| 99 | XI'AN JIAOTONG UNIVERSITY | CN | HES | 13 | 7 | ai,computing,cybersecurity,digital,industrial-tech,open-source | CATALYSE |
| 100 | AALTO KORKEAKOULUSAATIO SR | FI | HES | 13 | 6 | computing,data,digital,ict,industrial-tech,standards | QNBTechPole |

## What could not be done
- No CAPTCHA, bot wall or login was met; `captcha-queue.tsv` received 0 rows from this segment.
- Contact lookup covers only the top 300 and only the homepage; sites that timed out, blocked the data-centre address or disallow robots stay `none` (lookups that failed with an error or timeout: 52).
- CORDIS lists the legal participant, which can be a university department or a subsidiary; no consolidation to parent groups was attempted beyond name and ID merging.
- Chinese names are not provided by CORDIS (English or transliterated names only); `name_original` is null unless the CORDIS name contains CJK characters.
- Third parties and linked entities of beneficiaries are not covered by these files.
- FP7 data stops at the 2024 release; Horizon Europe is incomplete because calls are still running.

## Legal remarks
- Organisation data only. CORDIS does not publish personal contact names in these files; none was collected. Sole traders or very small entities may have a personal name as organisation name; they are legal entities in the CORDIS data but should be reviewed before any contact.
- Licence: CC BY 4.0 style reuse with attribution to the EU/CORDIS.
- Contact addresses were taken only from the organisation's own homepage and are generic or role addresses.

## Files
`cordis.jsonl` (organisations), `cordis-projects.jsonl` (joint projects with flags), `cordis-totals.json`, `raw/cordis/`.
