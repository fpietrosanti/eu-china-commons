"""Send one message as 'Fabio Pietrosanti <contact@eu-china-commons.eu>' through the Gmail API (ticket #7).
Library: send(to, subject, body_text, lang='en', dry=False). Appends the signature and a one-line opt-out. Logs to data/outreach/send-log.tsv."""
import base64, csv, datetime, os, sys
from email.message import EmailMessage
from email.utils import formatdate, make_msgid
sys.path.insert(0, os.path.dirname(__file__))
from google_auth import creds
from googleapiclient.discovery import build
SIG = {
 'en': "Fabio Pietrosanti\nAssociazione Hermes · EU–China Digital Commons Observatory 中欧数字公地观察站\n\nOpen research on how Europe and China can cooperate on digital commons.\neu-china-commons.eu\nMobile +39 340 180 1049 · contact@eu-china-commons.eu",
 'zh': "Fabio Pietrosanti\nAssociazione Hermes · EU–China Digital Commons Observatory 中欧数字公地观察站\n\n关于中欧如何在数字公地领域开展合作的开放研究。\neu-china-commons.eu\n手机 +39 340 180 1049 · contact@eu-china-commons.eu",
 'it': "Fabio Pietrosanti\nAssociazione Hermes · EU–China Digital Commons Observatory 中欧数字公地观察站\n\nRicerca aperta sulla cooperazione tra Europa e Cina sui beni comuni digitali.\neu-china-commons.eu\nCell. +39 340 180 1049 · contact@eu-china-commons.eu"}
OPT = {'zh': "如果您不希望再收到我们的邮件，请回复“STOP”，我会将您从名单中删除。If you prefer not to hear from us again, reply STOP.", 'en': "If you would rather not hear from us again, reply with the word STOP and I will remove you.",
       'it': "Se preferisci non ricevere altre email, rispondi STOP e ti cancello dall'elenco."}
import html, re
ACC = '#1f4e8c'
SIGH = {'zh': "关于中欧如何在数字公地领域开展合作的开放研究。", 'en': "Open research on how Europe and China can cooperate on digital commons.",
        'it': "Ricerca aperta sulla cooperazione tra Europa e Cina sui beni comuni digitali."}
def _paras(body):
    out = []; items = []
    def flush():
        nonlocal items
        if items: out.append('<ol style="margin:0 0 16px 0;padding-left:22px">' + ''.join(f'<li style="margin:0 0 8px 0">{i}</li>' for i in items) + '</ol>'); items = []
    for blk in re.split(r'\n\s*\n', body.strip()):
        lines = blk.split('\n')
        if all(re.match(r'\d+\. ', l) for l in lines):
            items += [re.sub(r'^\d+\. ', '', l) for l in lines]; flush(); continue
        if len(lines) > 1 and re.match(r'\d+\. ', lines[1]):
            out.append(f'<p style="margin:0 0 10px 0">{html.escape(lines[0])}</p>'); items = [re.sub(r'^\d+\. ', '', l) for l in lines[1:]]; flush(); continue
        out.append('<p style="margin:0 0 16px 0">' + html.escape(' '.join(lines)) + '</p>')
    h = ''.join(out)
    return re.sub(r'(https?://[^\s<]+)', lambda m: f'<a href="{m.group(1)}" style="color:{ACC}">{m.group(1)}</a>', h)
def render_html(body, lang, optout):
    sig = (f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin-top:24px;border-collapse:collapse"><tr>'
           f'<td style="border-left:3px solid {ACC};padding:2px 0 2px 14px;font:14px/1.5 -apple-system,Segoe UI,Helvetica,Arial,PingFang SC,Microsoft YaHei,sans-serif;color:#333">'
           f'<div style="font-size:16px;font-weight:600;color:#111">Fabio Pietrosanti</div>'
           f'<div>Associazione Hermes</div>'
           f'<div style="margin-top:6px;font-weight:600;color:{ACC}">EU–China Digital Commons Observatory &nbsp;中欧数字公地观察站</div>'
           f'<div style="color:#555">{SIGH[lang]}</div>'
           f'<div style="margin-top:6px"><a href="https://eu-china-commons.eu" style="color:{ACC};text-decoration:none">eu-china-commons.eu</a> &nbsp;·&nbsp; '
           f'<a href="mailto:contact@eu-china-commons.eu" style="color:{ACC};text-decoration:none">contact@eu-china-commons.eu</a> &nbsp;·&nbsp; '
           f'<a href="tel:+393401801049" style="color:#333;text-decoration:none">+39 340 180 1049</a></div></td></tr></table>')
    foot = f'<p style="margin:22px 0 0 0;font-size:12px;color:#777">{html.escape(OPT[lang])}</p>' if optout else ''
    return ('<!doctype html><html><body style="margin:0;padding:0;background:#ffffff"><div style="max-width:620px;padding:16px;'
            'font:15px/1.6 -apple-system,Segoe UI,Helvetica,Arial,PingFang SC,Microsoft YaHei,sans-serif;color:#222">' + _paras(body) + 'Fabio' + sig + foot + '</div></body></html>')
LOG = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'outreach', 'send-log.tsv')
def send(to, subject, body, lang='en', dry=False, optout=True, tag='', bcc=None):
    m = EmailMessage()
    m['From'] = 'Fabio Pietrosanti <contact@eu-china-commons.eu>'; m['To'] = to; m['Subject'] = subject
    (m.__setitem__('Bcc', bcc) if bcc else None); m['Reply-To'] = 'contact@eu-china-commons.eu'; m['Date'] = formatdate(localtime=True); m['Message-ID'] = make_msgid(domain='eu-china-commons.eu')
    m.set_content(body.rstrip() + '\n\nFabio\n\n-- \n' + SIG[lang] + ('\n\n' + OPT[lang] if optout else ''))
    m.add_alternative(render_html(body, lang, optout), subtype='html')
    if dry: print(m.as_string()); return None
    g = build('gmail', 'v1', credentials=creds())
    r = g.users().messages().send(userId='me', body={'raw': base64.urlsafe_b64encode(m.as_bytes()).decode()}).execute()
    with open(LOG, 'a', newline='') as f:
        csv.writer(f, delimiter='\t').writerow([datetime.datetime.now().isoformat(timespec='seconds'), to, subject, tag, r['id'], r['threadId']])
    return r
if __name__ == '__main__':
    print(send(sys.argv[1], sys.argv[2], sys.argv[3], lang=sys.argv[4] if len(sys.argv) > 4 else 'en', tag='test'))
