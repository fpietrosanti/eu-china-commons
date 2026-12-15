#!/usr/bin/env python3
"""Build the editorial-outlets database from the research passes (ticket #4).
Inputs in data/outreach/editorial-2026-12/: europe.jsonl, opensource.jsonl, italy.jsonl, memberstates.jsonl, china.jsonl, manual.jsonl, overrides.jsonl (hand edits keyed by name).
Outputs: outlets.json, outlets.tsv, outlets.db (SQLite). status: open = rule read and unsolicited pieces accepted; closed = rules say no; ask = uncertain, contact the editors to ask whether they would publish about the project.
Run: python3 tools/build_outlets_db.py"""
import json, os, sqlite3, csv
D = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data/outreach/editorial-2026-12')
def load(f):
    p = os.path.join(D, f)
    return [json.loads(l) for l in open(p, encoding='utf8') if l.strip()] if os.path.exists(p) else []
rows = []
for f, region in [('europe.jsonl', 'europe'), ('opensource.jsonl', 'opensource'), ('italy.jsonl', 'italy'), ('memberstates.jsonl', 'memberstates'), ('china.jsonl', 'china'), ('manual.jsonl', 'manual')]:
    for r in load(f):
        r.setdefault('region', region); r['source_file'] = f; rows.append(r)
ov = {r['name']: r for r in load('overrides.jsonl')}
seen = {}
for r in rows:
    r.update(ov.get(r['name'], {}))
    acc = str(r.get('accepts_unsolicited', '')).lower()
    if 'status' not in r:
        if acc.startswith('no'): r['status'] = 'closed'
        elif acc.startswith('yes') and r.get('evidence_level') == 'A': r['status'] = 'open'
        else: r['status'] = 'ask'
    if r['status'] == 'ask':
        r['needs_contact'] = True
        r.setdefault('why_in_tune', '')
    r.setdefault('ai_policy', 'unknown'); r.setdefault('self_promotion_limit', 'unknown'); r.setdefault('who_writes', ''); r.setdefault('target_articles', 0)
    key = (r.get('url') or r['name']).rstrip('/').lower()
    if key in seen:   # duplicate across files: keep the one with the better evidence level
        if 'ABCDU'.find(r.get('evidence_level', 'D')) < 'ABCDU'.find(seen[key].get('evidence_level', 'D')): seen[key] = r
    else: seen[key] = r
out = sorted(seen.values(), key=lambda r: ({'open': 0, 'ask': 1, 'closed': 2}[r['status']], -(r.get('fit') or 0) if isinstance(r.get('fit'), int) else 0, r['name']))
json.dump(out, open(os.path.join(D, 'outlets.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
cols = ['name', 'region', 'country', 'language', 'type', 'url', 'status', 'needs_contact', 'accepts_unsolicited', 'submission_page_url', 'submission_contact', 'paid', 'licence_exclusivity', 'typical_length', 'lead_time', 'ai_policy', 'self_promotion_limit', 'why_in_tune', 'risks', 'fit', 'audience_evidence', 'evidence_level', 'retrieved', 'who_writes', 'target_articles', 'notes']
with open(os.path.join(D, 'outlets.tsv'), 'w', encoding='utf8', newline='') as f:
    w = csv.writer(f, delimiter='\t'); w.writerow(cols)
    for r in out: w.writerow([str(r.get(c, '')).replace('\t', ' ').replace('\n', ' ') for c in cols])
db = os.path.join(D, 'outlets.db')
if os.path.exists(db): os.remove(db)
c = sqlite3.connect(db); c.execute('create table outlets (%s)' % ','.join(cols))
c.executemany('insert into outlets values (%s)' % ','.join('?' * len(cols)), [[str(r.get(k, '')) for k in cols] for r in out])
c.execute('create table articles (id integer primary key, title text, outlet text, language text, author text, topic text, state text, pitched text, published text, url text, notes text)')
c.commit()
from collections import Counter
print(len(out), 'outlets', dict(Counter(r['status'] for r in out)))
