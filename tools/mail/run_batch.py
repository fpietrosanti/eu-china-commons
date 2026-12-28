"""Send the next messages from data/outreach/mailing/queue.tsv, up to a daily cap (ticket #7).
Usage: run_batch.py [max]  . Skips addresses already in send-log.tsv or in suppress.txt. 30-60 s between sends."""
import csv, os, random, sys, time, datetime
sys.path.insert(0, os.path.dirname(__file__))
import send
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'outreach')
CAP = 30; BCC = 'fabio.pietrosanti@hermescenter.org'
sent = {r['to'].lower() for r in csv.DictReader(open(f'{D}/send-log.tsv'), delimiter='\t')}
today = sum(1 for r in csv.DictReader(open(f'{D}/send-log.tsv'), delimiter='\t') if r['ts'].startswith(datetime.date.today().isoformat()) and r['tag'] != 'test')
sup = set(open(f'{D}/mailing/suppress.txt').read().split()) if os.path.exists(f'{D}/mailing/suppress.txt') else set()
n = min(int(sys.argv[1]) if len(sys.argv) > 1 else CAP, CAP - today)
for r in csv.DictReader(open(f'{D}/mailing/queue.tsv'), delimiter='\t'):
    if n <= 0: break
    to = r['to'].lower()
    if to in sent or to in sup: continue
    body = open(f"{D}/mailing/letter-{r['letter']}.txt").read().format(org=r['org'], hook=r['hook'])
    res = send.send(r['to'], 'Invitation: take part in open EU–China digital commons research', body, lang='en', tag='batch1', bcc=BCC)
    print(r['to'], res['id'], flush=True); n -= 1; time.sleep(random.randint(30, 60))
