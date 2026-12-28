"""OAuth Google for the project mailbox, in two steps, no browser on the server (ticket #7).
  google_auth.py url             -> prints the link Fabio opens while signed in as the mailbox account (default fabio.pietrosanti@glslatina.it, set EUCC_MAIL_ACCOUNT to change)
  google_auth.py code '<URL>'    -> exchange: paste the whole http://localhost/?code=... address
  google_auth.py test            -> shows the account and the scopes
Scopes: gmail.send (send), gmail.readonly (read bounces and the alias verification mail),
gmail.settings.basic + gmail.settings.sharing (add contact@eu-china-commons.eu as authorised sender).
Token in ~/.secrets/eu-china-commons/ (mode 600, never in git). Independent of the Consorzio token."""
import json, os, sys, urllib.parse
from google_auth_oauthlib.flow import InstalledAppFlow
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
S = os.path.expanduser('~/.secrets/eu-china-commons')
ACCOUNT = os.environ.get('EUCC_MAIL_ACCOUNT', 'fabio.pietrosanti@glslatina.it')
CLIENT, TOKEN, STATE = f'{S}/google-client.json', f'{S}/google.token.json', f'{S}/flowstate.json'
SCOPES = ['https://www.googleapis.com/auth/gmail.send', 'https://www.googleapis.com/auth/gmail.readonly',
          'https://www.googleapis.com/auth/gmail.settings.basic', 'https://www.googleapis.com/auth/gmail.settings.sharing']
def save(p, d):
    fd = os.open(p, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(fd, 'w') as f: f.write(d)
def creds():
    c = Credentials.from_authorized_user_file(TOKEN, SCOPES)
    if not c.valid and c.refresh_token: c.refresh(Request()); save(TOKEN, c.to_json())
    return c
if __name__ == '__main__':
    cmd = sys.argv[1]
    if cmd == 'url':
        fl = InstalledAppFlow.from_client_secrets_file(CLIENT, SCOPES, redirect_uri='http://localhost', autogenerate_code_verifier=True)
        url, st = fl.authorization_url(access_type='offline', prompt='consent', login_hint=ACCOUNT)
        save(STATE, json.dumps({'state': st, 'verifier': fl.code_verifier})); print(url)
    elif cmd == 'code':
        st = json.load(open(STATE))
        fl = InstalledAppFlow.from_client_secrets_file(CLIENT, SCOPES, redirect_uri='http://localhost', state=st['state'])
        fl.code_verifier = st['verifier']
        fl.fetch_token(code=urllib.parse.parse_qs(urllib.parse.urlparse(sys.argv[2]).query)['code'][0])
        save(TOKEN, fl.credentials.to_json()); os.remove(STATE); print('token saved')
    elif cmd == 'test':
        from googleapiclient.discovery import build
        c = creds(); g = build('gmail', 'v1', credentials=c)
        print(g.users().getProfile(userId='me').execute()['emailAddress']); print(c.scopes)
