---
id: 09-software-industriale-aperto
outlet: Formiche.net
outlet_status: ask
language: it
words: 1090
ai_rule_of_outlet: "none found. outlets.json: rule_quote empty, ai_policy 'unknown'; contacts page https://formiche.net/contatti/ lists info@formiche.net and rivista@formiche.net; accepts_unsolicited 'unclear (no contribution rule read)'"
ai_compliance: "No AI rule is published, so ask in the pitch e-mail how the desk treats AI-assisted drafting. In any case rewrite every sentence by hand in your own voice before sending, check each number against the fact sheet, and declare AI-assisted drafting if the desk asks or has a rule."
state: draft-for-rewrite
alternative_outlets: "China Files (IT, status ask, editors named on chi-siamo; desk redazione.chinafiles@gmail.com); do NOT use Agenda Digitale or K4Bits (kept by Fabio for other projects)"
---

# Dati e software dell'auto: due stack aperti si parlano, e a un produttore italiano conviene

Un progetto pilota con 25 aziende cinesi, due stack aperti per il veicolo. Per un produttore italiano, standard che restano aperti costano meno di due sistemi incompatibili.

Il 17 settembre 2025 Catena-X, l'associazione che governa lo spazio di dati dell'industria automobilistica europea, ha presentato allo IAA un progetto pilota con 25 aziende cinesi. Dieci mesi dopo, il 22 luglio 2026, ha annunciato con CAAM (l'associazione dei costruttori cinesi) e con VDA China un ecosistema di dati transfrontaliero, gestito dall'interno della Cina da un operatore locale, Zhonglian: il secondo operatore di Catena-X e il primo fuori dall'Europa. Il primo caso d'uso è il passaporto delle batterie, previsto dal regolamento europeo.

Sono annunci, e vanno letti come tali. Nell'annuncio le operazioni risultano in partenza a metà novembre 2026; non abbiamo trovato una conferma successiva che siano iniziate. Ma la sequenza delle date, che trovate nella figura, mostra che tra l'accordo firmato a Auto Shanghai (24 aprile 2025) e l'annuncio operativo sono passati circa quindici mesi (nostro calcolo).

## Il codice sotto lo spazio di dati

Uno spazio di dati è un insieme di regole e di software che permette ad aziende diverse di scambiarsi informazioni sulla filiera senza consegnarle a un'unica piattaforma. Il software di riferimento di Catena-X si chiama Tractus-X ed è un progetto aperto della Eclipse Foundation, ospitato con BMW, Mercedes-Benz, Volkswagen, Fraunhofer ISST e IDSA. Il 2 dicembre 2026 è uscita la versione 26.12: le note di rilascio elencano 101 contributori, contro i 53 della 25.12 di un anno prima.

Quel numero dice che la comunità è cresciuta. Non dice da dove vengono i contributori, né se una parte arriva dalla Cina. Tractus-X elenca una «community base» in Cina tra le sue otto, in otto paesi, e nel muro dei loghi di Catena-X compaiono CATL e Huawei, senza che sia spiegato il loro ruolo. Quanto al lato cinese dell'intesa, non abbiamo trovato prove che la piattaforma di Zhonglian usi o arricchisca il codice di Tractus-X. Per ora il ponte è sugli standard e sull'interoperabilità: un secondo accordo, riferito da JETRO, riguarda l'interconnessione tecnica tra Zhonglian e Cofinity-X, che resta il titolare della licenza tecnologica.

C'è poi un livello più concreto. Nell'ottobre 2025 T-Systems ha annunciato che il suo servizio di connessione a Catena-X gira su infrastruttura locale in Cina, perché i fornitori cinesi possano entrare nella rete; il primo caso era la gestione dei certificati aziendali. A maggio 2026 l'ufficio dati del Jiangsu ha riportato il lancio di una *digital clearing house* di Catena-X in Cina, promossa da Sungent, CAICT, Cofinity-X e GIZ.

## Il veicolo: due stack, un punto di contatto

Sul software dentro l'auto i due lati hanno ciascuno il proprio progetto di fondazione. In Europa c'è Eclipse SDV, con il nucleo S-CORE: la versione 0.10 è del 3 novembre 2026, e il progetto stesso precisa che non è un rilascio di produzione né una certificazione di sicurezza funzionale. La 1.0 è indicata per dicembre 2026, ed è un obiettivo. Il protocollo d'intesa tra Eclipse e VDA è passato da 11 firmatari (giugno 2025) a 32 aziende (gennaio 2026). Il risparmio di sforzo fino al 40% e i tempi di mercato più rapidi del 30% sono obiettivi dichiarati, non risultati misurati.

In Cina c'è EasyXMen (开源小满), lanciato da OpenAtom con CAAM, iSOFT e più di dieci tra costruttori e produttori di chip, tra cui FAW, Dongfeng e Changan. È in prevalenza sotto LGPL 2.1 con eccezioni, e i repository principali stanno su AtomGit. Secondo un sito di notizie, caiwennews, la versione V26.10 è stata presentata a Suzhou a fine ottobre con 25 milioni di veicoli in produzione di serie: è un dato dichiarato dal produttore, che non siamo riusciti a verificare.

Il punto di contatto è AUTOSAR, ente tedesco di standardizzazione. Il 20 agosto 2026 ha pubblicato su GitHub la versione 1.0 di CAPI, un'implementazione della piattaforma adattiva il cui codice è stato contribuito dalla cinese iSOFT, la stessa azienda tra i promotori di EasyXMen. Nel software dell'auto, cioè, i due stack non sono mondi separati: c'è un'azienda che lavora in entrambi.

## Quello che qui non torna del tutto

Chi lavora in sicurezza informatica diffida delle parole generose. «Aperto» è una di quelle. CAPI è visibile su GitHub, ma AUTOSAR scrive che i file sono a scopo informativo e che lo sfruttamento commerciale richiede una licenza dell'associazione: è codice leggibile, non open source. Un connettore aperto, poi, non è per questo sicuro: serve qualcuno che lo verifichi. S-CORE 0.10 genera gli SBOM già nella pipeline di integrazione, ed è il genere di dettaglio che farei controllare prima di fidarsi.

Ci sono anche due limiti di natura diversa. Che i dati di una filiera passino da un operatore in Cina è una questione che imprese e governi valuteranno secondo le proprie regole; i fatti che abbiamo non permettono di dire come andrà. E il denaro pubblico finisce: Factory-X, il progetto tedesco di spazio di dati per la manifattura finanziato dal ministero dell'economia, ha pubblicato la specifica finale il 29 giugno 2026 e ha archiviato il repository perché il finanziamento era terminato. Un'architettura aperta non si mantiene da sola.

## Dove incontra l'Italia

Prendiamo un esempio ipotetico, non un caso documentato. Un fornitore italiano di componenti vende a un costruttore tedesco e a uno cinese. Il primo gli chiede di collegarsi a Catena-X; il secondo ha un fornitore di dati cinese che parla con quella rete. Se le due reti restano interoperabili sul piano degli standard, il fornitore integra una volta e passa i dati a entrambi. Se divergono, integra due volte, mantiene due connettori, fa due audit. Non abbiamo un numero per questo costo: è un ragionamento, e andrebbe misurato su un caso reale.

Lo stesso vale dentro il veicolo. Se i due stack restano compatibili nei punti di contatto, come AUTOSAR, il codice del fornitore va dove serve; se si separano, deve scegliere un lato.

## Una richiesta concreta

Proponiamo una cosa piccola. L'accordo di interconnessione tecnica tra Zhonglian e Cofinity-X, riferito da JETRO, dovrebbe avere una specifica pubblica, con licenza aperta e con l'elenco di ciò che differisce tra la versione europea e quella cinese. Chi produce in Italia, e le associazioni che lo rappresentano, possono chiederla ai propri clienti e a Catena-X come condizione di lavoro. Come Osservatorio, a ogni rilascio di Tractus-X conteremo i contributori per paese di appartenenza, così che tra un anno si possa dire se il 101 di oggi comprende anche chi lavora dall'altra parte.

## Figure

File: `09-software-industriale-aperto.svg` (PNG: `09-software-industriale-aperto.png`)

Alt text: Linea del tempo da aprile 2025 a dicembre 2026 con nove tappe: accordo CAAM-VDA-Catena-X (24 aprile 2025), lettera d'intenti a Suzhou (17 luglio 2025), pilota con 25 aziende cinesi (17 settembre 2025), connessione T-Systems in Cina (14 ottobre 2025), clearing house del Jiangsu (8 maggio 2026), ecosistema transfrontaliero annunciato (22 luglio 2026), firma riportata da CAAM (3 agosto 2026), avvio operativo annunciato a metà novembre 2026 e non verificato, rilascio Tractus-X 26.12 con 101 contributori (2 dicembre 2026).

Caption: Le tappe datate dello spazio di dati automobilistico Cina-Europa. Le tappe annunciate non sono verificate come operative. Fonti: Catena-X, CAAM, ufficio dati del Jiangsu, T-Systems, GitHub Tractus-X. (La figura è in inglese, come previsto dal brief.)

## Bio line

Fabio Pietrosanti lavora in sicurezza informatica e software aperto ed è dell'Associazione Hermes, che promuove la tecnologia indipendente e i beni comuni digitali; coordina l'Osservatorio sui beni comuni digitali Europa-Cina. (da confermare da Fabio)

## Fact sheet

| Claim | Value | Source URL | Level | File in repo |
|---|---|---|---|---|
| CAAM, VDA, Catena-X cooperation agreement | 24 Apr 2025, Auto Shanghai | http://www.caam.org.cn/chn/1/cate_3/con_5236714.html | A | data/catalogue-verified.json (xx-catenax-caam-trusted-data-space) |
| Tripartite LoI with CAICT and Sungent | 17 Jul 2025, Suzhou | https://catena-x.net/news/catena-x-expands-global-collaboration-tripartite-letter-of-intent-signed-in-suzhou/ | A | same |
| Pilot with 25 Chinese companies at IAA | page dated 17 Sep 2025 (datePublished in page metadata, read 15 Dec 2026) | https://catena-x.net/news/catena-x-showcases-breakthrough-china-pilot-with-25-companies-unveiled-at-iaa/ | A | same |
| T-Systems Catena-X connectivity on local infrastructure in China | 14 Oct 2025; first use case company certificate management | https://dih.telekom.com/en/delivering-global-sovereignty-t-systems-launches-catena-x-connectivity-in-china-with-local-infrastructure | A | docs/INDUSTRIAL-STACKS.md |
| Digital clearing house launch reported by Jiangsu Data Bureau | 8 May 2026 (reprint of Suzhou Data Bureau); promoters Sungent, Catena-X, CAICT, Cofinity-X, GIZ | http://jszwb.jiangsu.gov.cn/art/2026/5/8/art_19420_11766938.html | A | data/catalogue-verified.json |
| Cross-border data ecosystem with CAAM and VDA China, Zhonglian operating partner (second, first outside Europe); first use case battery passports; operations "due to start mid-November 2026" | 22 Jul 2026; go-live not verified | https://catena-x.net/news/catena-x-launches-worlds-first-cross-border-automotive-industry-data-ecosystem-between-china-and-europe/ | A (announcement) | docs/INDUSTRIAL-STACKS.md |
| CAAM reports the ecosystem signing | 3 Aug 2026 | http://www.caam.org.cn/data/chn/8/cate_81/chn/1/cate_1/con_5237259.html | A | data/catalogue-verified.json |
| Second agreement on technical interconnection Zhonglian-Cofinity-X; Zhonglian founded Apr 2020 with CAAM, NIO, Bosch China | signed 22 Jul 2026 | https://www.jetro.go.jp/biznews/2026/08/372a73d916be8ced.html | B | docs/INDUSTRIAL-STACKS.md |
| About 15 months from agreement to announced operation | 24 Apr 2025 to 22 Jul 2026 | our calculation | calc | this file |
| No evidence found that Zhonglian uses or contributes to Tractus-X code | not found | n/a | not found | docs/INDUSTRIAL-STACKS.md |
| Tractus-X release 26.12: 101 contributors; 25.12: 53 | 2 Dec 2026; 3 Dec 2025 | https://github.com/eclipse-tractusx/tractus-x-release/releases/tag/26.12 (also tag 25.12; both opened 15 Dec 2026) | A | docs/INDUSTRIAL-STACKS.md |
| Tractus-X hosted with BMW, Mercedes-Benz, VW, Fraunhofer ISST, IDSA; China community base among 8 in 8 countries; CATL and Huawei on logo wall, roles not described | n/d | https://eclipse-tractusx.github.io/ ; https://catena-x.net/en/ | A | data/catalogue-verified.json (eu-tractusx-catenax) |
| Eclipse S-CORE milestone 0.10, SBOM in CI, not a production release or safety certification; 1.0 target Dec 2026 | 3 Nov 2026; 20 Nov 2026 | https://eclipse.dev/score/articles.html | A (target) | docs/INDUSTRIAL-STACKS.md |
| Eclipse-VDA MoU 11 signatories (Jun 2025) to 32 companies (Jan 2026); 40% effort and 30% faster time to market are targets | 6 Jan 2026 | https://vda.de/en/press/press-releases/2026/260107_Automotive-innovation-through-open-collaboration--Momentum-builds-around-open-source-software-as-a-key-driver-of-efficiency-and-success | A (targets) | docs/INDUSTRIAL-STACKS.md |
| EasyXMen: OpenAtom, CAAM, iSOFT, >10 OEM and chip firms incl. FAW, Dongfeng, Changan; mainly LGPL-2.1 with exceptions; main repos on AtomGit | page read 1 Dec 2026 | https://gitee.com/easyxmen | A | docs/INDUSTRIAL-STACKS.md; data/catalogue-verified.json (cn-easyxmen-automotive) |
| EasyXMen V26.10 at SAECCE (27-30 Oct 2026), 25 m units in series production (self-reported) | reported 3 Nov 2026 | https://www.caiwennews.com/article/1680899.shtml | C | docs/INDUSTRIAL-STACKS.md |
| AUTOSAR CAPI 1.0 published 20 Aug 2026, code contributed by iSOFT; source-available, commercial use needs an AUTOSAR licence | 20 Aug 2026 | https://github.com/AUTOSAR/capi/releases/tag/v1.0.0 ; https://www.autosar.org/capi/capi-release | A | docs/INDUSTRIAL-STACKS.md |
| Factory-X final specification 29 Jun 2026; repository archived because public funding ended | 29 Jun 2026 | https://factory-x-contributions.github.io/architecture-decisions/blog/Release%202026-6 | A | docs/INDUSTRIAL-STACKS.md |

## Pitch e-mail

A: info@formiche.net (redazione, da pagina contatti; verificare che sia l'indirizzo giusto per proposte di articoli)

Oggetto: Proposta di commento: software e dati dell'auto tra Europa e Cina, vista da un produttore italiano

Buongiorno,
seguo la sezione Innovazione di Formiche.net e il taglio «analisi, commenti, scenari». Vi propongo un commento di circa 1.100 parole su un fatto documentato: Catena-X, con CAAM e VDA China, ha annunciato nel luglio 2026 un ecosistema di dati automobilistico tra Europa e Cina. Il pezzo guarda a cosa significa per un fornitore italiano, con una linea del tempo e i limiti dichiarati. Non è un pezzo promozionale. Se vi interessa, ve lo invio; dite voi se avete regole su testi assistiti da AI.

Fabio Pietrosanti, Associazione Hermes

## Open points for Fabio

- Formiche.net has no published contribution rule and no AI rule (checked in outlets.json only; open the contacts page yourself). Check the right address (info@ or the desk of Innovazione) before sending. Competing pieces on US-China are likely (risk in outlets.json).
- Rewrite by hand; keep the numbers. Check once more the date of the 22 July signing: Catena-X announced it, JETRO (level B) says it was signed at CAAM's China Auto Forum in Shanghai.
- "Nel muro dei loghi" refers to a page read earlier; reopen https://catena-x.net/en/ before sending.
- The Italian supplier is explicitly hypothetical; if you know a real case (with permission), replace it. The proposal to count Tractus-X contributors by country is a commitment of the Observatory: confirm that we can do it (the release notes list GitHub handles, not countries).
- Bio line to confirm. Decide whether to name Cofinity-X, Sungent and CAICT (fine, all in sources) or cut for length.
- Alternative: China Files (ask first, editors named on their page; fit 4). Do not use Agenda Digitale or K4Bits.
