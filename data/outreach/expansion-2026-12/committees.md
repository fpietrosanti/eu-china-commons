# Committees, working groups and institutional bodies at the EU-China x open-source intersection

Run date: 2026-12-14. Segment: `committees`. Output: `committees.jsonl` (one body per line).

## Method
- Seed list of 252 bodies compiled by hand from the structure of the official institutions (EP, Council, Commission, EEAS, EESC, CoR, national parliaments and ministries, party foundations, standards bodies, open-source foundations, academic centres, Chinese counterparts). The seed is the research frame; the facts in the file come only from what the fetch read.
- Each body's official homepage and contact page were fetched once: 5 s per host, robots.txt honoured, plain request with a declared research user agent, no CAPTCHA solving, no browser impersonation.
- **Evidence:** `A` = the official page was fetched and read (72); `D` = lead, the page could not be fetched (92), the body is listed from its known institutional role and must be re-read before use. No EU-China tie text was extracted automatically; `topic_tags` state the remit or topic as classified by the researcher, not a verified cooperation.
- **Functional email:** only addresses with a role-type local part (info, press, secretariat, ...) on the body's own domain (or europa.eu), found in the fetched homepage or contact page. No personal addresses, no social media, no bought lists.
- **Dedupe:** by registrable domain against all existing files in this folder and the five files in `data/stakeholders/`, `data/directory/` and `data/cooperation/` (3,711 domains). Bodies that share one institutional domain (europarl.europa.eu, consilium.europa.eu, bundestag.de and similar) are deduplicated by exact URL instead, otherwise the whole institution would collapse into one record. 88 bodies were already known and are not repeated in the jsonl (list below).

## Counts
- Bodies in the seed: 252; already known (dropped): 88; **new in `committees.jsonl`: 164**
- With a contact page read: 57; with a published functional mailbox: 5
- Chinese-side bodies: 17 (read: 8; the rest unreachable from the data centre, see gaps)

### By type
| Type | Count |
|---|---|
| parliament-committee | 47 |
| commission-dg | 13 |
| eu-agency | 9 |
| ministry | 8 |
| party-foundation | 8 |
| parliament-delegation | 7 |
| standards-working-group | 7 |
| council-working-party | 6 |
| regional-body | 6 |
| parliament-friendship-group | 6 |
| academic-centre | 5 |
| commission-unit | 4 |
| think-tank | 4 |
| ministry-unit | 4 |
| eu-advisory-body | 3 |
| parliament-body | 2 |
| parliament-secretariat | 2 |
| eu-china-dialogue | 2 |
| regional-network | 2 |
| open-source-foundation | 2 |
| political-body | 2 |
| community | 2 |
| parliament-intergroup | 1 |
| council-configuration | 1 |
| council-secretariat | 1 |
| eeas-unit | 1 |
| eeas-secretariat | 1 |
| think-tank-network | 1 |
| international-body | 1 |
| standards-body | 1 |
| academic-programme | 1 |
| party-body | 1 |
| diplomatic-mission | 1 |
| public-agency | 1 |
| chamber | 1 |

### By level
| Level | Count |
|---|---|
| national | 77 |
| EU | 72 |
| INTL | 8 |
| regional | 7 |

### By country (INTL = EU-wide or international)
| Country | Count |
|---|---|
| INTL | 78 |
| CN | 17 |
| DE | 16 |
| FR | 9 |
| IT | 9 |
| NL | 7 |
| ES | 4 |
| PL | 3 |
| SE | 3 |
| DK | 2 |
| BE | 2 |
| FI | 1 |
| AT | 1 |
| IE | 1 |
| PT | 1 |
| GR | 1 |
| CZ | 1 |
| HU | 1 |
| LT | 1 |
| EE | 1 |
| LU | 1 |
| HR | 1 |
| BG | 1 |
| RO | 1 |
| GB | 1 |

### Fetch outcome
| Status | Count |
|---|---|
| ok | 72 |
| http403 | 40 |
| http404 | 27 |
| err:URLError | 10 |
| http429 | 7 |
| robots | 2 |
| http302 | 2 |
| err:RemoteDisconnected | 1 |
| captcha | 1 |
| http500 | 1 |
| http525 | 1 |

## Functional mailboxes found
- European Investment Bank (digital and China): info@eib.org (source https://www.eib.org/)
- Friedrich-Ebert-Stiftung (Asia, China, digital): info@fes.de (source https://www.fes.de/en/contact)
- Friedrich-Naumann-Stiftung fuer die Freiheit: presse@freiheit.org (source https://www.freiheit.org/kontakt)
- Heinrich-Boell-Stiftung (China, digital policy): info@boell.de (source https://www.boell.de/en/contact)
- Oireachtas Joint Committee on Enterprise, Trade and Employment: info@oireachtas.ie (source https://www.oireachtas.ie/en/contact-us/)

## Gaps and what was not done
- **92 bodies at level D.** Most returned HTTP 403/429 (bot walls of europa.eu, bundestag.de, gov sites and others) or 404 (a guessed contact URL or a restructured site). The blocked ones were appended to `captcha-queue.tsv` (segment `committees`) for the other tool; none was bypassed.
- **Mailboxes are scarce by design.** EP committees, Council working parties and Commission units publish contact forms, not mailboxes; secretariat addresses of committees exist on the EP pages but sit behind scripts or are person-linked, so they were not taken.
- **Not covered in this pass:** Council working parties and EP intergroups beyond the generic page (the register of intergroups lists them only per term); Commission units below DG level (e.g. CNECT E.4 open source, GROW standardisation unit) and the China desks of DG TRADE/RTD; individual EP intergroups on open source/digital; further national parliaments (SK, SI, LV, CY, MT, RO details), national friendship groups for most countries; regional bodies beyond a sample; party political foundations of the other European party families (the EP-funded European political foundations such as WMCES, FEPS, CEPS-linked, GEF, ECPS, Transform Europe, NEOS-linked) and party think tanks in the 27 states; ISO/IEC and CEN/ETSI working-group pages are listed at committee level, not working-group level; academic centres and Jean Monnet chairs (the Jean Monnet project database should be read as open data, it holds hundreds); Chinese NPC special committees, MIIT units and CAICT sub-units: the sites mostly block or time out from the data centre. The `via-casa` tunnel was not used in this pass; second pass should use it for the `CN` rows at level D.
- The seed was hand-compiled; URLs not confirmed by the fetch should not be used as sources until re-read.

## Legal remarks
Only organisational contact pages and role addresses. No personal data was collected. Terms of the individual sites were not reviewed beyond robots.txt; EU institutional pages are generally reusable under the Commission/EP reuse decisions (to be confirmed per site before publication of the list).

## Bodies already known (dropped by the dedupe)
- Interoperable Europe (DIGIT / Joinup) (https://interoperable-europe.ec.europa.eu/)
- European Data Protection Supervisor (https://www.edps.europa.eu/)
- Bundesministerium fuer Digitales und Staatsmodernisierung (BMDS) (https://bmds.bund.de/)
- Bundesverband / Open Source Business Alliance (OSB Alliance) (https://osb-alliance.de/)
- MERICS (Mercator Institute for China Studies) (https://merics.org/en)
- German Council on Foreign Relations (DGAP) (https://dgap.org/en)
- Stiftung Wissenschaft und Politik (SWP) (https://www.swp-berlin.org/en/)
- Stiftung Neue Verantwortung / interface (https://www.interface-eu.org/)
- Chair of Chinese Politics and Economy / Institute of Chinese Studies, FU Berlin (https://www.geschkult.fu-berlin.de/en/e/sinologie/index.html)
- Direction interministerielle du numerique (DINUM) (https://www.numerique.gouv.fr/)
- Institut Montaigne (https://www.institutmontaigne.org/)
- IFRI Centre for Asian Studies (https://www.ifri.org/)
- Developers Italia (Dipartimento trasformazione digitale) (https://developers.italia.it/)
- AgID (Agenzia per l'Italia digitale) (https://www.agid.gov.it/)
- Agenzia per la cybersicurezza nazionale (ACN) (https://www.acn.gov.it/)
- Ministero degli Affari Esteri (MAECI) - China desk (https://www.esteri.it/)
- Istituto Affari Internazionali (IAI) (https://www.iai.it/)
- ISPI (Istituto per gli Studi di Politica Internazionale) (https://www.ispionline.it/)
- Fondazione Italia Cina (https://www.italychina.org/)
- Developer Overheid / Open Source Programme Office Rijk (https://developer.overheid.nl/)
- Clingendael China Centre (https://www.clingendael.org/)
- Leiden Asia Centre (https://leidenasiacentre.nl/)
- Real Instituto Elcano (Asia and China programme) (https://www.realinstitutoelcano.org/en/)
- Casa Asia (https://www.casaasia.es/)
- Polish Institute of International Affairs (PISM) (https://pism.pl/)
- Digg - Agency for Digital Government (Sweden) (https://www.digg.se/en)
- Swedish Institute of International Affairs (UI) (https://www.ui.se/english/)
- Bundeskanzleramt Oesterreich - Digitalisierung (open source) (https://www.digitalaustria.gv.at/)
- Egmont - Royal Institute for International Relations (https://www.egmontinstitute.be/)
- Bruegel (https://www.bruegel.org/)
- Centre for European Policy Studies (CEPS) (https://www.ceps.eu/)
- Egmont - Brussels Institute of Contemporary China Studies (BICCS, VUB) (https://www.vub.be/biccs)
- European Council on Foreign Relations (ECFR) (https://ecfr.eu/)
- Ministry of Industry and Trade CZ - Digital Czechia (https://www.mpo.gov.cz/en/)
- Estonian Information System Authority (RIA) (https://www.ria.ee/en)
- Services du Premier ministre Luxembourg - Digital (open source) (https://digital-luxembourg.public.lu/)
- Generalitat de Catalunya - Departament de la Vicepresidencia i de Politiques Digitals (https://politiquesdigitals.gencat.cat/)
- Land Baden-Wuerttemberg - Ministerium fuer Inneres, Digitalisierung und Kommunen (https://im.baden-wuerttemberg.de/)
- Regione Lombardia - Rapporti internazionali (https://www.regione.lombardia.it/)
- Regione Emilia-Romagna - Agenda digitale (https://digitale.regione.emilia-romagna.it/)
- Provincia autonoma di Bolzano - Open source / Informatica (https://www.provincia.bz.it/)
- Council of European Municipalities and Regions (CEMR) (https://www.ccre-cemr.org/)
- Eurocities (https://eurocities.eu/)
- Free Software Foundation Europe (FSFE) (https://fsfe.org/)
- OpenForum Europe (OFE) (https://openforumeurope.org/)
- Eclipse Foundation (Europe policy) (https://www.eclipse.org/org/foundation/)
- Linux Foundation Europe (https://linuxfoundation.eu/)
- OpenInfra Foundation (https://openinfra.org/)
- Apache Software Foundation (Press / Legal) (https://www.apache.org/foundation/)
- Open Source Initiative (policy) (https://opensource.org/)
- OW2 Association (https://www.ow2.org/)
- Open Source Observatory (OSOR) (https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor)
- OpenSSF (Open Source Security Foundation) (https://openssf.org/)
- LF AI & Data Foundation (https://lfaidata.foundation/)
- RISC-V International (https://riscv.org/)
- OpenChain Project (https://openchainproject.org/)
- CEN (European Committee for Standardization) (https://www.cencenelec.eu/)
- ETSI (European Telecommunications Standards Institute) (https://www.etsi.org/)
- ITU (International Telecommunication Union) (https://www.itu.int/)
- European Digital SME Alliance (https://www.digitalsme.eu/)
- DIGITALEUROPE (https://www.digitaleurope.org/)
- EU-China Business Association (EUCBA) (https://www.eucba.eu/)
- European Chamber of Commerce in China (https://www.europeanchamber.com.cn/)
- BusinessEurope (https://www.businesseurope.eu/)
- SOAS China Institute (https://www.soas.ac.uk/china-institute)
- Fudan University - Centre for European Studies (https://ces.fudan.edu.cn/)
- Tongji University - Sino-German College / Centre (https://www.tongji.edu.cn/)
- Tsinghua University - Institute for AI International Governance (https://aiig.tsinghua.edu.cn/en/)
- Chinese Academy of Social Sciences - Institute of European Studies (http://ies.cssn.cn/)
- China Institutes of Contemporary International Relations (CICIR) (http://www.cicir.ac.cn/)
- Chinese People's Association for Friendship with Foreign Countries (CPAFFC) (http://www.cpaffc.org.cn/)
- Ministry of Industry and Information Technology (MIIT) (https://www.miit.gov.cn/)
- Cyberspace Administration of China (CAC) (http://www.cac.gov.cn/)
- National Development and Reform Commission (NDRC) (https://www.ndrc.gov.cn/)
- China Academy of Information and Communications Technology (CAICT) (http://www.caict.ac.cn/)
- China Electronics Standardization Institute (CESI) (http://www.cesi.cn/)
- OpenAtom Foundation (https://www.openatom.org/)
- KAIYUANSHE (Open Source Society of China) (https://kaiyuanshe.cn/)
- China Council for the Promotion of International Trade (CCPIT) (http://www.ccpit.org/)
- China Association for Science and Technology (CAST) (https://www.cast.org.cn/)
- Chinese Academy of Sciences - Institute of Software (http://www.iscas.ac.cn/)
- National Natural Science Foundation of China (NSFC) - Bureau of International Cooperation (https://www.nsfc.gov.cn/)
- Open Source Industry Alliance of China (CCF Open Source Development Committee) (https://www.ccf.org.cn/)
- China Software Industry Association (CSIA) (http://www.csia.org.cn/)
- Internet Society of China (https://www.isc.org.cn/)
- China Communications Standards Association (CCSA) (https://www.ccsa.org.cn/)
- National Information Technology Standardization Technical Committee (TC28) (http://www.tc28.org.cn/)
- National Information Security Standardization Technical Committee (TC260) (https://www.tc260.org.cn/)
