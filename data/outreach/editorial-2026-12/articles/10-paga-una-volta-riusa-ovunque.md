---
id: 10-paga-una-volta-riusa-ovunque
outlet: Fondazione Astrid
outlet_status: open
language: it
words: 1165
ai_rule_of_outlet: "none found. outlets.json: ai_policy 'unknown'; rule_quote: \"Per sottoporre o segnalare articoli alla Fondazione scrivere a redazione@astrid.eu\"; accepts_unsolicited 'yes (to submit or flag articles; scope narrow)'; length, licence, exclusivity and pay all 'unknown'"
ai_compliance: "No AI rule published and no guidelines at all: the only rule is to write to redazione@astrid.eu to submit or flag an article. Send the cover e-mail first (below), ask about length, licence (CC BY 4.0 proposed), exclusivity and AI-assisted drafting. Rewrite every sentence by hand; declare AI-assisted drafting if the foundation asks or has a rule."
state: draft-for-rewrite
alternative_outlets: "MediaLaws Blog (Law and Policy of the Media), status open, up to 2,000 words, needs a regulatory angle (art. 69 CAD fits), submission medialaws(at)outlook.com, original contribution with ownership with the authors, disclose prior publication; do NOT use Agenda Digitale or K4Bits (kept by Fabio for other projects)"
---

# Paga una volta, riusa ovunque: il principio che il Codice dell'amministrazione digitale ha già scritto

Nel comma 2 dell'articolo 69 del CAD sta il principio degli acquisti pubblici di software. L'Italia ha legge e strumenti. Servono tre numeri per sapere se funziona, e un confronto con la Cina.

Nel comma 2 dell'articolo 69 del Codice dell'amministrazione digitale c'è una riga che riassume il principio. Nei capitolati o nelle specifiche di progetto si prevede che l'amministrazione committente sia sempre titolare di tutti i diritti sui programmi sviluppati appositamente per essa, salvo che ciò risulti eccessivamente oneroso per comprovate ragioni tecnico-economiche. Il comma 1, subito sopra, dice che chi è titolare di soluzioni informatiche realizzate su specifiche indicazioni del committente pubblico ha l'obbligo di rendere disponibile il codice sorgente, con la documentazione, in un repertorio pubblico sotto licenza aperta, in uso gratuito ad altre pubbliche amministrazioni o ai soggetti che vogliano adattarlo. Le eccezioni sono tre: ordine e sicurezza pubblica, difesa nazionale, consultazioni elettorali.

Pagare una volta e riusare ovunque, in sostanza. È lo stesso principio che il nostro Osservatorio ha messo nel proprio manifesto (il punto 4: il software pagato da una pubblica amministrazione dovrebbe poter essere usato da altre, in patria e all'estero), con una differenza: in Italia è già diritto vigente. Ho riletto il testo su Normattiva il 15 dicembre 2026, perché in giro se ne trovano parafrasi che aggiungono cose che l'articolo non dice. La licenza «aperta» non è definita nell'articolo come licenza approvata OSI, e il file `publiccode.yml` non c'è nel testo di legge: viene dopo, dalle linee guida.

## Come la norma è diventata strumenti

Il comma 2-bis rimanda ad AgID, che con le proprie linee guida individua le piattaforme di pubblicazione. Il risultato è Developers Italia, dove la pagina sulla pubblicazione del software elenca i passi: scegliere la licenza (si preferiscono licenze open source riconosciute OSI e, per la pubblica amministrazione, si raccomanda la EUPL), preparare i metadati con licenza aperta, organizzare il repository con un file LICENSE e un README. Le informazioni che il file `publiccode.yml` deve contenere sono il titolo, la descrizione funzionale, il collegamento al repository, la licenza, il contatto dell'amministrazione titolare, la categoria e lo stato di manutenzione. Un crawler costruisce da lì il catalogo nazionale.

Altri paesi europei hanno costruito la stessa cosa in modi diversi. Nei Paesi Bassi il 27 aprile 2026 è partita in versione soft launch code.overheid.nl, la piattaforma di codice di tutto il governo, ospitata su Forgejo e interamente gestita in proprio dall'ufficio per l'open source del ministero dell'Interno. È un progetto pilota: non tutte le amministrazioni possono ancora usarla, e l'obiettivo dichiarato è farne un Git condiviso per gli enti pubblici. In Francia la Suite numérique della DINUM, la suite di strumenti per gli agenti dello Stato, pubblica il proprio codice su GitHub; Docs, l'editor collaborativo, ha per licenza la MIT, e il suo README lo descrive come il risultato di un'iniziativa congiunta del governo francese (DINUM) e di quello tedesco (ZenDiS). Un software pagato in due paesi, usato in due paesi.

## Pubblicare non è riusare

Qui metto il limite, che è serio. La stessa Suite numérique è stata criticata dalla Corte dei conti francese nel 2024 per la scarsa adozione, e le cifre sugli utenti che la DINUM pubblica sulle sue pagine non coincidono tra loro: gli agenti di Tchap sono più di 800.000 su una pagina e 600.000 su un'altra. Un repertorio pieno di codice non misura niente se nessun altro ente lo installa. Per l'Italia, poi, non siamo riusciti a ricavare quanti programmi contenga il catalogo di Developers Italia, né quanti siano stati riusati da una seconda amministrazione. Il comma 2 stesso ammette l'eccezione dell'eccessiva onerosità, e dai testi non si vede quante volte sia stata invocata.

La norma prevede anche la documentazione completa insieme al codice, ed è un buon segno. Ma scrivere «pagare una volta» è la parte facile; verificare che il codice consegnato sia davvero installabile da altri è un lavoro che nessun testo di legge può fare al posto nostro.

## Dall'altra parte

Per la Cina, il quadro è meno simmetrico e va detto con cautela. Nelle ricerche che abbiamo fatto non risulta una piattaforma nazionale o provinciale per lo scambio di codice tra amministrazioni, analoga a Developers Italia o a code.overheid.nl. Un rapporto commissionato dall'Unione europea, con dati a luglio 2023, scriveva che non esistevano politiche formali di acquisto o riuso del software open source nelle amministrazioni cinesi. È un quadro datato, e «non trovato» non vuol dire «assente».

Dal 2024 le città si muovono. Shenzhen (marzo 2024), Wuhan (gennaio 2026) e Chongqing (aprile 2026) hanno pubblicato piani che incoraggiano versioni OpenHarmony delle applicazioni di governo; Wuhan promette fondi garantiti e almeno 30 scenari entro il 2027. Sono obiettivi, e non risultati. Riguardano la scelta di uno stack, non la condivisione di codice tra uffici. Il riuso, lì, passa per un altro canale: fondazioni come OpenAtom, nata nel giugno 2020 e depositaria di openEuler e OpenHarmony, e prodotti costruiti sullo stesso codice a monte che le amministrazioni acquistano. Un esempio documentato: il modulo di registrazione del cloud di governo provinciale del Fujian, in un PDF del 9 maggio 2025, indica openEuler come sistema operativo predefinito. Quanto sia usato davvero, quel modulo non lo dice. Gitee, scelta dal ministero dell'Industria nell'agosto 2020 come piattaforma indipendente per l'open source, secondo MERICS, ospita progetti ma non è una piattaforma di riuso per le amministrazioni.

Due modelli, quindi: in Europa il riuso nasce dalla legge e dal capitolato; in Cina da una politica industriale che sceglie il software di base e lo fa maturare nelle fondazioni. Non sono confrontabili punto per punto e un confronto che finga il contrario sbaglia. Si possono invece fare le stesse domande a entrambi.

C'è un dato sul flusso del lavoro che aiuta a misurare quanto i due mondi si parlino, con la cautela del livello C (stime di KAIYUANSHE/X-lab sul 2025). Gli sviluppatori dei paesi UE, nella parte della classifica che si vede, hanno fornito almeno il 3,2% dei contributi ai progetti guidati dalla Cina e almeno il 14,6% a quelli guidati dagli Stati Uniti. Non misura il codice pubblico né il riuso nella pubblica amministrazione, e il limite inferiore esclude i paesi fuori dalla classifica, Italia compresa. Dice solo che la collaborazione europea con i progetti cinesi, oggi, è poca cosa.

## Tre numeri da chiedere

La proposta è piccola. L'Italia ha già la norma, l'indice e il formato: manca la misura. Proponiamo che ogni anno si pubblichino tre cifre per il catalogo di Developers Italia: quanti programmi sono pubblicati, quanti sono usati da almeno una seconda amministrazione, quanti contributi sono tornati da soggetti esterni a chi li ha pagati. Se i dati del crawler sono pubblici, possiamo calcolarle noi, come Osservatorio, e metterle a disposizione. Le stesse tre domande vanno poste a OpenAtom e alle amministrazioni cinesi che usano openEuler e OpenHarmony: se rispondono, il confronto diventa concreto, e il «paga una volta» smette di essere una frase e diventa un conto.

## Figure

File: `10-paga-una-volta-riusa-ovunque.svg` (PNG: `10-paga-una-volta-riusa-ovunque.png`)

Alt text: Diagramma di flusso in cinque passi, da sinistra a destra, con freccia di ritorno: 1 Commissione (l'amministrazione paga e conserva i diritti; art. 69 CAD comma 2), 2 Pubblicazione (art. 69 comma 1; code.overheid.nl nei Paesi Bassi), 3 Descrizione (publiccode.yml e catalogo Developers Italia), 4 Riuso (La Suite Docs, iniziativa congiunta DINUM e ZenDiS), 5 Ritorno dei miglioramenti, con la nota che per il catalogo italiano non risultano conteggi pubblicati. Sotto, un riquadro tratteggiato sul settore pubblico cinese: nessuna piattaforma di condivisione trovata, piani cittadini OpenHarmony come obiettivi, riuso tramite fondazioni (OpenAtom) e cloud provinciale del Fujian con openEuler predefinito.

Caption: Il ciclo del riuso con i casi reali del catalogo dell'Osservatorio. La figura è in inglese, come previsto dal brief. Fonti: Normattiva, Developers Italia, Digital Government NL, GitHub suitenumerique/docs, catalogo dell'Osservatorio.

## Bio line

Fabio Pietrosanti lavora in sicurezza informatica e software aperto ed è dell'Associazione Hermes; coordina l'Osservatorio sui beni comuni digitali Europa-Cina. (da confermare da Fabio)

## Fact sheet

| Claim | Value | Source URL | Level | File in repo |
|---|---|---|---|---|
| Art. 69 CAD c.1: duty to make source, documentation available in public repository under open licence, free use by other PA or entities, exceptions for public order and security, national defence, elections | text in force, read 15 Dec 2026 | https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-03-07;82~art69 | A (upgraded from B: statute text now read) | data/catalogue-verified.json (eu-developers-italia) |
| Art. 69 c.2: tender documents provide that the commissioning body holds all rights, unless excessively onerous for proven technical-economic reasons; c. 2-bis: publication via platforms identified by AgID guidelines | same | same | A | same |
| Developers Italia publication steps: licence (OSI/free software preferred, EUPL recommended for PA), metadata under open licence, LICENSE and README; publiccode.yml fields | page read 15 Dec 2026 | https://developers.italia.it/en/reuse/publication | A | data/catalogue-verified.json |
| Catalogue size and reuse counts for Developers Italia | not retrieved | n/a | not found | data/catalogue-verified.json |
| code.overheid.nl soft launch 27 Apr 2026, Forgejo, self-hosted, pilot, not all organisations can use it, BZK OSPO with SSC-ICT DAWO | 27 Apr 2026 | https://www.nldigitalgovernment.nl/news/soft-launch-for-government-open-source-code-platform/ | A | data/catalogue-verified.json (eu-nl-code-overheid) |
| La Suite Docs: MIT licence; README: joint initiative of French government (DINUM) and German government (ZenDiS) | GitHub API licence and README read 15 Dec 2026 | https://github.com/suitenumerique/docs | A | data/catalogue-verified.json (eu-lasuite) |
| Cour des comptes criticised low adoption in 2024 | 2024 (reported in catalogue) | via DINUM entry | B (reported; original report not read by us) | data/catalogue-verified.json (eu-lasuite) |
| DINUM pages disagree on Tchap users: more than 800,000 agents per month (Tchap page), 600,000 (home page) | read 15 Dec 2026 | https://lasuite.numerique.gouv.fr/produits/tchap ; https://lasuite.numerique.gouv.fr/ | A (inconsistency observed) | data/catalogue-verified.json (eu-tchap) |
| No Chinese government code-sharing platform found | searched, not found | n/a | not found | data/catalogue-verified.json (cn-gov-code-sharing-platform) |
| No formal PA open-source procurement or reuse policy in China (July 2023 snapshot) | 2023-07 | https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/OSS%20Country%20Intelligence%20Report%20China.pdf | A (snapshot, dated) | data/catalogue-verified.json (cn-no-pa-reuse-policy) |
| Shenzhen (3 Mar 2024), Wuhan (15 Jan 2026; 30+ scenarios by 2027; funding guaranteed), Chongqing (14 Apr 2026) OpenHarmony plans: targets | as stated | https://www.sz.gov.cn/cn/xxgk/zfxxgj/zcfg/content/post_11171745.html ; https://www.wuhan.gov.cn/zwgk/xxgk/zfwj/bgtwj/202601/t20260115_2712182.shtml ; https://www.cq.gov.cn/ywdt/jrcq/202604/t20260415_15611230.html | A (targets, not results) | data/catalogue-verified.json |
| OpenAtom founded June 2020, hosts OpenHarmony, openEuler | self-description | https://www.openatom.org/ | A | data/catalogue-verified.json (cn-openatom) |
| Fujian provincial e-government cloud lists openEuler-20.03 as default OS; VM counts not shown | PDF dated 9 May 2025 | https://xxzx.fujian.gov.cn/bsfw/yjspt/202311/P020250509556759188404.pdf | A | data/catalogue-verified.json (cn-fujian-egov-cloud-openeuler) |
| MIIT picked Gitee in Aug 2020 as independent hosting platform; not a PA reuse platform | MERICS primer 2021 | https://22.merics.org/sites/default/files/2021-05/MERICS%20Primer%20Open%20Source%202021_0.pdf | B | data/catalogue-verified.json (cn-gitee-miit) |
| EU27 top-10 share of contributions: 3.2% to China-led, 14.6% to US-led projects (2025); lower bound, upper bounds 10.0% and 36.7% | 2025 | KAIYUANSHE China Open Source Annual Report 2025; derived in docs/CONTRIBUTION-FLOWS.md | C (reported by KAIYUANSHE/X-lab; sums are ours) | docs/CONTRIBUTION-FLOWS.md; data/external/kaiyuanshe/derived/contribution-flows-2025.tsv |
| Manifesto principle "Pay once, reuse everywhere" | n/a | https://eu-china-commons.eu/manifesto/ | own text | docs/MANIFESTO.md |

## Cover e-mail

A: redazione@astrid.eu

Oggetto: Proposta di articolo: «Paga una volta, riusa ovunque» e l'art. 69 del CAD

Gentile redazione,
come indicato sul vostro sito scrivo per sottoporvi una proposta. Si tratta di un commento di circa 1.100 parole sul riuso del software nelle pubbliche amministrazioni: che cosa prevede l'articolo 69 del CAD, come Developers Italia lo ha tradotto in strumenti, come si confronta con Paesi Bassi e Francia e con la pratica del settore pubblico cinese, con un diagramma. Chiude con una proposta misurabile. Mi occupo di sicurezza informatica e software aperto. Mi dite se preferite il testo completo, quale lunghezza e licenza, e se avete regole sull'uso di strumenti di AI nella stesura?

Fabio Pietrosanti, Associazione Hermes

## Open points for Fabio

- Astrid publishes no author guidelines: length, licence, pay, exclusivity and AI policy are unknown (outlets.json). Fit is 2 (focus on institutions): the PA angle fits, the China angle is a stretch, so consider MediaLaws (up to 2,000 words, regulatory angle; ask nothing, send to medialaws(at)outlook.com; disclose prior publication).
- The Cour des comptes 2024 criticism is taken from our catalogue entry, not from the original report: open it or drop the sentence.
- Not claimed on purpose: "full ownership" as an obligation (the law says "unless excessively onerous"), "OSI-approved licence" and publiccode.yml as statutory (they come from AgID guidelines and the Developers Italia page), the Tchap user number (DINUM pages disagree).
- Check whether the Developers Italia crawler data or the catalogue API are public before promising that we compute the three numbers.
- The manifesto point 4 is paraphrased in Italian (the manifesto exists in EN and ZH only); check the wording.
- Bio line to confirm. Do not use Agenda Digitale or K4Bits.
