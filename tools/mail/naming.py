"""Plausible address variants for a named contact (ticket #7, rule of 31 Dec 2026).
Use only when the organisation itself publishes the person's name/role as a contact for the topic and we know the domain's
convention from at least one published address of a colleague (e.g. 'm.rossi@x.it' -> pattern 'f.last').
variants(first, last, domain, pattern=None) -> list of addresses, most plausible first (the published convention first).
Policy: send to ONE variant; if it bounces (hourly bounce check), queue the next one; at most 3 tries per person."""
import re, unicodedata
def _a(s): return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower()).encode('ascii', 'ignore').decode())
PATTERNS = ['first.last', 'f.last', 'flast', 'firstlast', 'last', 'first_last', 'first', 'last.first', 'lastf']
def make(p, f, l):
    f, l = _a(f), _a(l)
    return {'first.last': f'{f}.{l}', 'f.last': f'{f[:1]}.{l}', 'flast': f'{f[:1]}{l}', 'firstlast': f'{f}{l}', 'last': l, 'first_last': f'{f}_{l}', 'first': f, 'last.first': f'{l}.{f}', 'lastf': f'{l}{f[:1]}'}[p]
def infer(example_local, first, last):
    """Pattern of a known published address of a colleague, given that colleague's name."""
    for p in PATTERNS:
        if make(p, first, last) == example_local.lower(): return p
def variants(first, last, domain, pattern=None):
    order = ([pattern] if pattern else []) + [p for p in PATTERNS if p != pattern]
    return [f'{make(p, first, last)}@{domain}' for p in order[:3 if pattern is None else 3]]
