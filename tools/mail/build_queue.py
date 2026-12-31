"""Build data/outreach/mailing/queue.tsv from the expansion lists (ticket #7). Only published organisation mailboxes;
no media or outlet addresses (those wait for approved articles), no Italian public administrations (D1), no Confucius Institutes."""
import csv, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__)); import guard
B = os.path.dirname(__file__) + '/../../data/outreach'
X = f'{B}/expansion-2026-12'
allow = {l.strip().lower() for l in open(f'{B}/mailing/allow.txt')} if os.path.exists(f'{B}/mailing/allow.txt') else set()
BAD_LOCAL = re.compile(r'^(.*confuc.*|.*konfuz.*|webmaster|sales|press|media|presse|redaktion|redazione|redactie|debat|debatt|debatten|kronikk|opinie|opinion|lettere|leitor|editor|editors|editorial|authors|blog|cgtn|rx|zhuanlan|gastartikel|cr|sito|limes|comunicacion|communication|communications|comunicazione)')
BAD_DOM = re.compile(r'(\.gov\.it$|confuci|konfuzius|chinadaily|cgtn|guancha|sixthtone|lwn\.net|apache\.org|thenewstack|opensource\.com|infoq|techpolicy|netzpolitik|key4biz|corcom|zerounoweb|agendadigitale|formiche|astrid|ilmanifesto|limesonline|mulino|innovationpost|cybersecurity360|ai4business|nextwork360|cybersecitalia|twai|nexa)')
HOOK = {
 'sovereignty': "because it works on digital sovereignty, open source, standards or technology policy, the field our research covers.",
 'business': "because it works on business ties between Europe and China, and open source and digital commons are becoming part of that relationship.",
 'local': "because it connects a city or region with China, and municipal open-source practice is one of the places where cooperation can start small.",
 'academia': "because your institution works on Europe–China topics, and we would value an academic reading of our findings.",
 'cordis': "because it has taken part in {n} EU-funded research projects with Chinese partners, which makes it the kind of organisation whose experience our research needs.",
 'committees': "because it follows EU–China and digital policy, where open source has had almost no place so far.",
 'bilateral': "because it works to bring Europe and China closer, and open source and digital commons are a question that relationship has barely addressed yet.",
}
HOOK_IT = {k: v for k, v in {
 'sovereignty': "perché si occupa di sovranità digitale, open source, standard o politica tecnologica, il campo che la nostra ricerca copre.",
 'business': "perché si occupa dei rapporti economici tra Europa e Cina, e open source e beni comuni digitali stanno entrando in quel rapporto.",
 'local': "perché collega una città o una regione con la Cina, e la pratica open source municipale è uno dei luoghi in cui la cooperazione può iniziare in piccolo.",
 'academia': "perché la vostra istituzione lavora su temi Europa–Cina e ci interessa una lettura accademica dei nostri risultati.",
 'cordis': "perché ha partecipato a {n} progetti di ricerca finanziati dall'UE con partner cinesi, il tipo di esperienza che la nostra ricerca deve ascoltare.",
 'committees': "perché segue la politica UE–Cina e digitale, dove l'open source finora ha avuto pochissimo spazio.",
 'bilateral': "perché lavora per avvicinare Europa e Cina, e open source e beni comuni digitali sono una questione che quel rapporto ha affrontato ancora poco."}.items()}
HOOK_ZH_BIL = '因为贵机构致力于促进中国与欧洲之间的交流与合作，而开源与数字公地是这一关系中至今讨论不多的议题。'
have = {r['to'].lower() for r in csv.DictReader(open(f'{B}/mailing/queue.tsv'), delimiter='\t')}
out = []
for seg in ('sovereignty', 'business', 'local', 'academia', 'cordis', 'committees', 'bilateral-A', 'bilateral-B', 'bilateral-C', 'bilateral-IT', 'bilateral-IT2'):
    for l in open(f'{X}/{seg}.jsonl'):
        if not l.startswith('{'): continue
        d = json.loads(l)
        em = (d.get('contact') or {}).get('email') if seg != 'committees' else d.get('functional_email')
        if seg.startswith('bilateral'): seg_key = 'bilateral'
        else: seg_key = seg
        kind = (d.get('contact') or {}).get('kind', 'generic') if seg != 'committees' else 'generic'
        if not em or kind not in ('generic', 'role', 'email', 'functional'): continue
        em = em.lower().strip()
        cleared = bool(d.get('china_function')) or (d.get('media') and d.get('it_cn_specific'))
        conf = re.search(r'confuci|konfuz', em, re.I)   # Confucius Institutes are in again (Fabio, 30 Dec 2026)
        if em in have: continue
        if not (cleared or conf) and (BAD_LOCAL.match(em.split('@')[0]) or BAD_DOM.search(em.split('@')[1])): continue
        if conf and re.match(r'^(webmaster|press|stampa)', em): continue
        name = d.get('name_en') or d.get('name')
        it = em.endswith('.it') or d.get('country') == 'IT'
        if d.get('side') == 'CN' or em.endswith('.cn'): continue   # Chinese side handled by hand
        if it and d.get('type') in ('public-agency', 'public-administration') and not d.get('china_function'): continue
        n = d.get('joint_projects') or 0
        h = (HOOK_IT if it else HOOK)[seg_key].format(n=n)
        have.add(em)
        if seg in ('cordis', 'academia', 'erasmus') and guard.CENTRAL.match(em.split('@')[0]) and em not in allow:   # research organisations: names in any language
            open(f'{B}/mailing/hold.tsv', 'a').write(f'{em}\t{name}\tcentral mailbox of a research organisation: needs a specific unit\n'); continue
        if it and seg_key == 'bilateral':   # Italy–China bodies: Italian + Chinese letter (Fabio, 30 Dec 2026)
            out.append([em, name, 'itzh', h, name, HOOK_ZH_BIL])
        else:
            out.append([em, f"{'la ' if False else ''}{name}", 'it' if it else 'eu', h])
EN = f'{X}/enriched.jsonl'
if os.path.exists(EN):
    for l in open(EN):
        d = json.loads(l)
        if not d['emails']: continue
        em = sorted(d['emails'], key=lambda e: (e.split('@')[0] not in ('info', 'contact', 'contacts'), e))[0]
        cleared = bool(d.get('china_function')) or (d.get('media') and d.get('it_cn_specific'))
        conf = re.search(r'confuci|konfuz', em, re.I)   # Confucius Institutes are in again (Fabio, 30 Dec 2026)
        if em in have: continue
        if not (cleared or conf) and (BAD_LOCAL.match(em.split('@')[0]) or BAD_DOM.search(em.split('@')[1])): continue
        if conf and re.match(r'^(webmaster|press|stampa)', em): continue
        seg = d['segment'] if d['segment'] in HOOK else 'academia'
        it = em.endswith('.it') or d.get('country') == 'IT'
        if it and 'gov.it' in em: continue
        name = d['name'].title() if d['name'].isupper() else d['name']
        have.add(em); out.append([em, name, 'it' if it else 'eu', (HOOK_IT if it else HOOK)[seg].format(n=d.get('n') or 0)])
import sys; sys.path.insert(0, os.path.dirname(__file__)); import guard
held = [r for r in out if r[0] not in allow and guard.is_central(r[0], r[1])]
out = [r for r in out if r not in held]
with open(f'{B}/mailing/hold.tsv', 'a', newline='') as f:
    csv.writer(f, delimiter='\t', lineterminator='\n').writerows([[r[0], r[1], 'central mailbox of a large institution: needs a specific unit'] for r in held])
with open(f'{B}/mailing/queue.tsv', 'a', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n'); w.writerows(out)
print(len(out), 'added')
