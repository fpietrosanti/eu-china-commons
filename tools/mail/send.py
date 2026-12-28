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
 'it': "Fabio Pietrosanti\nAssociazione Hermes · EU–China Digital Commons Observatory 中欧数字公地观察站\n\nRicerca aperta sulla cooperazione tra Europa e Cina sui beni comuni digitali.\neu-china-commons.eu\nCell. +39 340 180 1049 · contact@eu-china-commons.eu"}
OPT = {'en': "If you would rather not hear from us again, reply with the word STOP and I will remove you.",
       'it': "Se preferisci non ricevere altre email, rispondi STOP e ti cancello dall'elenco."}
LOG = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'outreach', 'send-log.tsv')
def send(to, subject, body, lang='en', dry=False, optout=True, tag='', bcc=None):
    m = EmailMessage()
    m['From'] = 'Fabio Pietrosanti <contact@eu-china-commons.eu>'; m['To'] = to; m['Subject'] = subject
    (m.__setitem__('Bcc', bcc) if bcc else None); m['Reply-To'] = 'contact@eu-china-commons.eu'; m['Date'] = formatdate(localtime=True); m['Message-ID'] = make_msgid(domain='eu-china-commons.eu')
    m.set_content(body.rstrip() + '\n\n-- \n' + SIG[lang] + ('\n\n' + OPT[lang] if optout else ''))
    if dry: print(m.as_string()); return None
    g = build('gmail', 'v1', credentials=creds())
    r = g.users().messages().send(userId='me', body={'raw': base64.urlsafe_b64encode(m.as_bytes()).decode()}).execute()
    with open(LOG, 'a', newline='') as f:
        csv.writer(f, delimiter='\t').writerow([datetime.datetime.now().isoformat(timespec='seconds'), to, subject, tag, r['id'], r['threadId']])
    return r
if __name__ == '__main__':
    print(send(sys.argv[1], sys.argv[2], sys.argv[3], lang=sys.argv[4] if len(sys.argv) > 4 else 'en', tag='test'))
