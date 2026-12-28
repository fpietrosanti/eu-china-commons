"""Build the public, unlinked dashboard site/inviti-a-collaborare/index.html (ticket #7).
Only aggregates: no names, no addresses. Replies are counted from Gmail threads (cached in mailing/status.json).
Run: build_dashboard.py [--refresh]  (refresh reads Gmail; ubuntu venv)."""
import csv, datetime, json, os, sys, collections
R = os.path.join(os.path.dirname(__file__), '..', '..')
D = f'{R}/data/outreach'; OUT = f'{R}/site/inviti-a-collaborare'
OWN = ('eu-china-commons.eu', 'glslatina.it', 'hermescenter.org')
log = [r for r in csv.DictReader(open(f'{D}/send-log.tsv'), delimiter='\t') if r['tag'] != 'test']
queue = list(csv.DictReader(open(f'{D}/mailing/queue.tsv'), delimiter='\t'))
sup = set(open(f'{D}/mailing/suppress.txt').read().split()) if os.path.exists(f'{D}/mailing/suppress.txt') else set()
st_p = f'{D}/mailing/status.json'
status = json.load(open(st_p)) if os.path.exists(st_p) else {'replied': 0, 'checked': ''}
if '--refresh' in sys.argv:
    sys.path.insert(0, os.path.dirname(__file__))
    from google_auth import creds
    from googleapiclient.discovery import build
    g = build('gmail', 'v1', credentials=creds()); n = 0
    for r in log:
        t = g.users().threads().get(userId='me', id=r['thread_id'], format='metadata', metadataHeaders=['From']).execute()
        if any(not any(o in h['value'] for o in OWN) for m in t['messages'][1:] for h in m['payload']['headers'] if h['name'].lower() == 'from'): n += 1
    status = {'replied': n, 'checked': datetime.datetime.now().isoformat(timespec='minutes')}
    json.dump(status, open(st_p, 'w'))
sent_to = {r['to'].lower() for r in log}
left = [r for r in queue if r['to'].lower() not in sent_to | sup]
lang = collections.Counter({'zh': '中文', 'it': 'Italiano', 'eu': 'English', 'cn': 'English'}.get(r_l, r_l) for r_l in [q['letter'] for q in queue if q['to'].lower() in sent_to])
days = collections.OrderedDict()
for r in log: days[r['ts'][:10]] = days.get(r['ts'][:10], 0) + 1
today = datetime.date.today(); end = datetime.date(2027, 1, 31)
cap_left = max(0, (end - today).days) * 30
total = len(log); supp = len(sup)
bars = ''
if days:
    mx = max(days.values()); w = 34; bars = ''.join(
        f'<rect x="{i*w+6}" y="{110-int(v/mx*100)}" width="26" height="{int(v/mx*100)}" fill="#1f4e8c"/><text x="{i*w+19}" y="{106-int(v/mx*100)}" font-size="10" text-anchor="middle">{v}</text><text x="{i*w+19}" y="126" font-size="9" text-anchor="middle">{d[8:]}/{d[5:7]}</text>'
        for i, (d, v) in enumerate(days.items()))
stages = [('Organisazioni nelle liste / Organisations mapped', 2500), ('Con indirizzo pubblico trovato / With a public mailbox', len(sent_to) + len(left) + supp),
          ('In coda / Queued', len(left)), ('Inviti inviati / Invitations sent', total), ('Risposte / Replies', status['replied']),
          ('Rimbalzi o richieste STOP / Bounces or STOP', supp)]
rows = ''.join(f'<tr><td>{a}</td><td style="text-align:right"><b>{b:,}</b></td></tr>' for a, b in stages)
html = f'''<!doctype html><html lang="it"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Inviti a collaborare</title><link rel="stylesheet" href="/assets/style.css">
<style>body{{font:16px/1.6 system-ui,sans-serif;max-width:760px;margin:0 auto;padding:16px;color:#222}}table{{border-collapse:collapse;width:100%}}td{{padding:8px 4px;border-bottom:1px solid #e8e6e1}}.k{{display:flex;gap:12px;flex-wrap:wrap;margin:16px 0}}.k div{{flex:1;min-width:120px;background:#fbfaf7;border:1px solid #e8e6e1;border-radius:8px;padding:12px}}.k b{{font-size:28px;display:block}}small{{color:#666}}</style></head><body>
<h1>Inviti a collaborare</h1><p>Stato degli inviti dell'Osservatorio Europa–Cina sui beni comuni digitali a organizzazioni ed esperti. <small>Status of our invitations to organisations and experts to take part in the research. Aggregate numbers only; no names or addresses are published.</small></p>
<div class="k"><div><b>{total}</b>inviti inviati<br><small>invitations sent</small></div><div><b>{len(left)}</b>in coda<br><small>queued</small></div><div><b>{status["replied"]}</b>risposte<br><small>replies</small></div><div><b>{supp}</b>rimbalzi/STOP<br><small>bounces/opt-outs</small></div></div>
<h2>Pipeline</h2><table>{rows}</table>
<h2>Invii per giorno / Sent per day</h2><svg viewBox="0 0 {max(10,len(days))*34+12} 134" style="max-width:640px;width:100%;height:auto" role="img" aria-label="Invitations sent per day">{bars}</svg>
<h2>Previsione al 31 gennaio 2027 / Forecast to 31 Jan 2027</h2>
<p>Ritmo: fino a 30 inviti al giorno, tra le 7 e le 21 (ora di Roma). Capacità massima fino al 31 gennaio: circa <b>{total + cap_left:,}</b> inviti. Il numero reale dipende dagli indirizzi pubblici che troviamo: oggi in coda ce ne sono {len(left)}.
<br><small>Pace: up to 30 a day. Capacity to 31 January: about {total + cap_left:,}; the real figure depends on the public mailboxes we find.</small></p>
<h2>Come scriviamo / How we write</h2><p>Solo a indirizzi pubblicati dalle organizzazioni o da persone che lavorano sul tema. Ogni lettera è firmata Fabio Pietrosanti, Associazione Hermes, in inglese, italiano o cinese, con la possibilità di rispondere STOP. Non diciamo che qualcuno ci sostenga.
<br><small>Only to mailboxes published by organisations or by people working on the topic. Every letter is signed, in English, Italian or Chinese, and anyone can reply STOP. We never claim that anyone supports us.</small></p>
<p><small>Aggiornato / Updated: {datetime.datetime.now().strftime("%Y-%m-%d %H:%M")} · <a href="mailto:contact@eu-china-commons.eu">contact@eu-china-commons.eu</a></small></p></body></html>'''
os.makedirs(OUT, exist_ok=True); open(f'{OUT}/index.html', 'w').write(html); print('built', total, len(left), supp, status['replied'])
