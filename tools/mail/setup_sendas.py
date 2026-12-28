"""Add contact@eu-china-commons.eu as authorised sender (send-as) on the hermescenter.org mailbox (ticket #7)."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from google_auth import creds
from googleapiclient.discovery import build
g = build('gmail', 'v1', credentials=creds())
sa = g.users().settings().sendAs()
print([ (x['sendAsEmail'], x.get('verificationStatus'), x.get('isDefault')) for x in sa.list(userId='me').execute()['sendAs']])
if len(sys.argv) > 1 and sys.argv[1] == 'create':
    r = sa.create(userId='me', body={'sendAsEmail': 'contact@eu-china-commons.eu', 'displayName': 'Fabio Pietrosanti',
                                     'replyToAddress': 'contact@eu-china-commons.eu', 'treatAsAlias': True}).execute()
    print(r)
