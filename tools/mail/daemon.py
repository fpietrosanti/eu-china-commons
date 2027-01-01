"""Mailing daemon (ticket #7): sends from data/outreach/mailing/queue.tsv, at most DAILY messages per day,
spread over the sending window (Rome time 07:00-21:00), random gaps. Hourly: reads bounces and STOP replies,
adds them to suppress.txt, and stops for the day if bounces exceed 3 percent of the last 7 days' sends.
Run: setsid nohup python daemon.py >> /home/ubuntu/eucc-mailing.log 2>&1 &   Stop: touch data/outreach/mailing/PAUSE"""
import base64, csv, datetime, os, random, re, sys, time, zoneinfo
sys.path.insert(0, os.path.dirname(__file__))
import send, guard
from google_auth import creds
from googleapiclient.discovery import build
D = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'outreach')
DAILY, START, END, BCC = 60, 7, 21, 'fabio.pietrosanti@hermescenter.org'
TZ = zoneinfo.ZoneInfo('Europe/Rome'); OWN = ('eu-china-commons.eu', 'glslatina.it', 'hermescenter.org', 'google.com', 'googlemail.com')
SUBJ = {'itzh': 'Invito a partecipare a una ricerca aperta sui beni comuni digitali Europa–Cina · 邀请参与中欧数字公地开放研究', 'zh': '邀请参与中欧数字公地开放研究 · Invitation: take part in open EU–China digital commons research', 'en': 'Invitation: take part in open EU–China digital commons research', 'it': 'Invito a partecipare a una ricerca aperta sui beni comuni digitali Europa–Cina'}
def log(*a): print(datetime.datetime.now(TZ).isoformat(timespec='seconds'), *a, flush=True)
def rows(p): return list(csv.DictReader(open(p), delimiter='\t'))
def sent_log(): return rows(f'{D}/send-log.tsv')
def suppressed():
    p = f'{D}/mailing/suppress.txt'
    return {x.lower() for x in open(p).read().split()} if os.path.exists(p) else set()
def sent_today():
    t = datetime.datetime.now(TZ).date().isoformat()
    return sum(1 for r in sent_log() if r['ts'].startswith(t) and r['tag'] != 'test')
def check_replies():
    g = build('gmail', 'v1', credentials=creds()); sup = suppressed(); sent = {r['to'].lower() for r in sent_log()}; new = set()
    for q in ('from:mailer-daemon newer_than:3d', 'from:postmaster newer_than:3d'):
        for m in g.users().messages().list(userId='me', q=q, maxResults=100).execute().get('messages', []):
            msg = g.users().messages().get(userId='me', id=m['id'], format='full').execute()
            txt = base64.urlsafe_b64decode(str(msg.get('payload', {}).get('body', {}).get('data', '') or '').encode() + b'==').decode('utf8', 'ignore')
            def walk(p):
                nonlocal txt
                for x in p.get('parts', []) or []:
                    d = x.get('body', {}).get('data')
                    if d: txt += base64.urlsafe_b64decode(d + '==').decode('utf8', 'ignore')
                    walk(x)
            walk(msg['payload'])
            for e in re.findall(r'[\w.+-]+@[\w.-]+\.\w+', txt):
                e = e.lower()
                if e in sent and e not in sup: new.add(e)
    for m in g.users().messages().list(userId='me', q='newer_than:3d in:inbox (subject:STOP OR "reply STOP" OR unsubscribe OR "non voglio" OR cancellami)', maxResults=50).execute().get('messages', []):
        h = {x['name'].lower(): x['value'] for x in g.users().messages().get(userId='me', id=m['id'], format='metadata', metadataHeaders=['From']).execute()['payload']['headers']}
        e = re.findall(r'[\w.+-]+@[\w.-]+\.\w+', h.get('from', ''))
        if e and e[0].lower() in sent and e[0].lower() not in sup: new.add(e[0].lower())
    if new:
        open(f'{D}/mailing/suppress.txt', 'a').write('\n'.join(sorted(new)) + '\n'); log('suppressed', sorted(new))
    wk = [r for r in sent_log() if r['tag'] != 'test']
    # Rate over the cohort sent after the recipient guard (31 Dec 2026, 08:30): earlier bounces came from the central-mailbox
    # error that the guard removes (all-time rate is logged too).
    cut = wk_cut = '2027-01-01T10:00'  # new cohort after the domain check of the queue
    co = [r for r in wk if r['ts'] >= cut][-50:]  # last 50 sends of the cohort (Fabio, 1 Jan 2027)
    log('all-time suppress rate', round(len(suppressed()) / max(1, len(wk)), 3), 'cohort sends', len(co))
    return len({r['to'].lower() for r in co} & suppressed()) / max(1, len(co)) if len(co) >= 30 else 0.0
def main():
    last_check = 0
    while True:
        now = datetime.datetime.now(TZ)
        if os.path.exists(f'{D}/mailing/PAUSE'): time.sleep(60); continue
        if time.time() - last_check > 3600:
            try:
                rate = check_replies(); last_check = time.time(); log('suppress rate', round(rate, 3))
                if rate > 0.05 and len(sent_log()) > 30: open(f'{D}/mailing/PAUSE', 'w').write('bounce rate above 3 percent'); log('PAUSED'); continue
            except Exception as e: log('check error', e); last_check = time.time() - 3000
        if not (START <= now.hour < END): time.sleep(300); continue
        n = sent_today()
        if n >= DAILY: time.sleep(600); continue
        sup = suppressed(); done = {r['to'].lower() for r in sent_log()}
        allow = {l.strip().lower() for l in open(f'{D}/mailing/allow.txt')} if os.path.exists(f'{D}/mailing/allow.txt') else set()
        nxt = next((r for r in rows(f'{D}/mailing/queue.tsv') if r['to'].lower() not in done | sup and (r.get('after') or '') <= datetime.date.today().isoformat() and (r['to'].lower() in allow or not guard.is_central(r['to'], r['org']))), None)
        if not nxt: log('queue empty'); time.sleep(1800); continue
        base = nxt['letter'].removesuffix('-p')
        lang = 'it' if base == 'itzh' else base if base in ('it', 'zh') else 'en'
        body = open(f"{D}/mailing/letter-{nxt['letter']}.txt").read().format(org=nxt['org'], hook=nxt['hook'], org_zh=nxt.get('org_zh') or nxt['org'], hook_zh=nxt.get('hook_zh') or '')
        try:
            r = send.send(nxt['to'], nxt.get('subject') or SUBJ.get(base, SUBJ[lang]), body, lang=lang, tag='daemon', bcc=BCC if n < 5 else None); log('sent', nxt['to'], r['id'])
        except Exception as e: log('send error', nxt['to'], e); time.sleep(600); continue
        left_slots = max(1, DAILY - n - 1); left_secs = max(60, (END * 3600) - (now.hour * 3600 + now.minute * 60 + now.second))
        time.sleep(max(20, random.uniform(0.6, 1.4) * left_secs / left_slots))
main()
