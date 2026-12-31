"""Recipient guard (ticket #7, rule of 31 Dec 2026): never write to the central/generic mailbox of a large institution
(university, research organisation, public agency, ministry, big company). A generic desk of a big organisation does not
forward an invitation to the person who works on the subject; the letter dies or looks like spam. For these we need a
SPECIFIC unit: a China/Asia centre, Confucius Institute, international/EU-projects office named for the topic, a department
that does the work, or a named contact the organisation itself publishes for it.
is_central(email, org, type) -> True when the address must be held (written to mailing/hold.tsv, not sent)."""
import re
CENTRAL = re.compile(r'^(info\w*|mail|contact\w*|office\w*|segreteria\w*|secretar\w*|sekretariat\w*|ateneo|urp|rettorato|zentrale|general\w*|admin\w*|hello|enquir\w*|inquir\w*|communicat\w*|press\w*|president|rector|protocollo|registrar|international\w*|relations|reception|helpdesk|desk|post|postbox|kontakt\w*|service\w*)$', re.I)
BIG_DOM = re.compile(r'(^|\.)(uni[a-z-]*|univ[a-z-]*|[a-z]*uni)\.|\.edu(\.|$)|\.ac\.[a-z]{2}$|\.gov\.[a-z]{2}$|\.gv\.at$|\.gouv\.|\.gob\.|\.bund\.|ethz|epfl|cnrs|csic|fraunhofer|\bcnr\.|inria|kuleuven|tudelft|sorbonne|polimi|polito|\.kit\.edu|ulisboa|europa\.eu', re.I)
ORG_BIG = re.compile(r'parliament|parlament|oireachtas|bundestag|bundes|assembly|senate|government|commission|bank\b|universit|universiteit|universidad|universidade|hochschule|egyetem|panepistim|politecnic|polytechn|institut|instituto|institute|rijks|national|nationale|nazionale|authority|agency|agentur|ministr|ministerio|council|consiglio|centre national|office|school of|school$|college|hospital|klinik|fraunhofer|max planck|cnrs|cnr\b|csic|teagasc|rivm|\bkit\b', re.I)
BIG_TYPE = {'university', 'research-centre', 'public-agency', 'public-administration', 'eu-agency', 'ministry', 'commission-dg', 'company'}
TOPIC = re.compile(r'confuc|konfuz|china|chin\b|chine|china|asia|asien|orient|sino|cina|cinese|east|oriente|oost', re.I)
def is_central(email, org='', typ=''):
    loc, dom = email.lower().split('@')
    big = bool(BIG_DOM.search(dom)) or (typ or '') in BIG_TYPE or bool(ORG_BIG.search(org))
    return big and bool(CENTRAL.match(loc)) and not TOPIC.search(org + ' ' + dom + ' ' + loc)
