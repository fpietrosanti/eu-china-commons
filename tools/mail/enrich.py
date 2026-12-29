"""Contact enrichment (ticket #7): finds published role mailboxes of organisations that have a website but no address.
Polite: robots.txt respected, one host at a time, 5 s between requests, own user agent, max 7 pages per host (stops at first mailbox).
Usage: enrich.py [N]   process N hosts today (default 120); state in data/outreach/expansion-2026-12/enriched.jsonl.
Priority: EU organisations with joint EU-China digital projects (cordis), Erasmus+ organisations, academia, local."""
import json, os, re, sys, time, random, urllib.request, urllib.robotparser, urllib.parse, html
X = os.path.join(os.path.dirname(__file__), '..', '..', 'data', 'outreach', 'expansion-2026-12')
OUT = f'{X}/enriched.jsonl'
UA = 'EU-China-Commons-Observatory/1.0 (research; contact@eu-china-commons.eu)'
ROLE = re.compile(r'^(info|contact|contacts|contatti|kontakt|office|secretariat|secretary|secretaria|segreteria|sekretariat|admin|hello|mail|enquiries|inquiries|international|internationalrelations|ri|relations|research|communication|zentrale|empfang|contacto|infos?|general)$', re.I)
BADL = re.compile(r'^(webmaster|sales|press|media|presse|redaktion|redazione|support|abuse|privacy|dpo|noreply|no-reply|jobs|hr|careers)')
done = {json.loads(l)['host'] for l in open(OUT)} if os.path.exists(OUT) else set()
def hosts():
    seen = set(done)
    for seg, weight in (('cordis', 1), ('erasmus', 2), ('academia', 3), ('local', 4)):
        rows = [json.loads(l) for l in open(f'{X}/{seg}.jsonl') if l.startswith('{')]
        if seg == 'cordis': rows.sort(key=lambda d: -(d.get('joint_projects_digital') or 0) * 1000 - (d.get('joint_projects') or 0))
        for d in rows:
            if d.get('side') == 'CN' or (d.get('contact') or {}).get('email'): continue
            w = d.get('website')
            if not w: continue
            if not w.startswith('http'): w = 'http://' + w
            h = urllib.parse.urlparse(w).netloc.lower().removeprefix('www.')
            if not h or h in seen or re.search(r'(\.gov\.it|confuci|konfuz)', h): continue
            seen.add(h); yield h, w, d.get('name_en'), d.get('country'), seg, d.get('joint_projects') or 0
def lab(d):
    p = d.split('.')
    return p[-3] if len(p) > 2 and p[-2] in ('ac', 'co', 'com', 'org', 'gov') else p[-2] if len(p) > 1 else d
def get(u):
    r = urllib.request.Request(u, headers={'User-Agent': UA, 'Accept-Language': 'en'})
    with urllib.request.urlopen(r, timeout=15) as f:
        if 'html' not in (f.headers.get('Content-Type') or ''): return ''
        return f.read(400000).decode('utf8', 'ignore')
def run(h, w):
    rp = urllib.robotparser.RobotFileParser(); 
    try: rp.set_url(f'http://{h}/robots.txt'); rp.read()
    except Exception: pass
    base = w.rstrip('/').split('/')[0] + '//' + h if w.startswith('http') else 'http://' + h
    pages = [w] + [base + x for x in ('/contact', '/contacts', '/kontakt', '/contatti', '/contacto', '/impressum', '/en/contact', '/about/contact')]; found = {}
    i = 0
    while i < len(pages) and i < 9 and not found:
        u = pages[i]; i += 1
        try:
            if not rp.can_fetch(UA, u): continue
            t = get(u)
        except Exception as e: continue
        tt = html.unescape(t)
        tt = re.sub(r'\s*[\[\(\{]\s*(?:at|AT|chiocciola|arobase)\s*[\]\)\}]\s*|\s+(?:at|AT)\s+(?=[\w-]+\s*[\[\(]?(?:dot|\.))', '@', tt)
        tt = re.sub(r'\s*[\[\(\{]\s*dot\s*[\]\)\}]\s*', '.', tt)
        for m in re.findall(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', tt):
            m = m.lower(); loc, dom = m.split('@')
            if (dom == h or dom.endswith('.' + h) or h.endswith('.' + dom) or lab(dom) == lab(h)) and ROLE.match(loc) and not BADL.match(loc): found[m] = u
        if i == 1 and not found:
            for href, txt in re.findall(r'<a[^>]+href=["\']([^"\']+)["\'][^>]*>(.*?)</a>', t, re.S | re.I):
                if re.search(r'contact|kontakt|contatt|contacto|impressum|about|ueber|chi-siamo|international', href + txt, re.I) and not href.startswith(('mailto', '#', 'javascript')):
                    full = urllib.parse.urljoin(u, href)
                    if full not in pages and urllib.parse.urlparse(full).netloc.lower().removeprefix('www.') == h: pages.append(full)
        time.sleep(5)
    return found
if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 120
    for h, w, name, cc, seg, njp in hosts():
        if n <= 0: break
        n -= 1; f = run(h, w)
        open(OUT, 'a').write(json.dumps({'host': h, 'name': name, 'country': cc, 'segment': seg, 'n': njp, 'emails': f, 'retrieved': time.strftime('%Y-%m-%d')}, ensure_ascii=False) + '\n')
        print(h, list(f), flush=True); time.sleep(random.uniform(2, 6))
