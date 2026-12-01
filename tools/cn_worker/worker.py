#!/usr/bin/env python3
"""Fetch worker for the mainland-China VM (Alibaba Cloud). Standard library only.

It is NOT a proxy: it reads a URL list, fetches each URL at human pace, stores the files,
and the French server pulls them with rsync (see sync.sh). Nothing listens on the network.

Usage on the VM:  python3 worker.py queue.txt out/
Rules (CN-EGRESS-OPTIONS §3, Network Data Security Management Regulations Art. 18):
- public pages only, no login, no CAPTCHA solving: a challenge page is recorded as 'challenge' and not retried
- robots.txt honoured; at least MIN_DELAY seconds between requests to the same host, one request at a time
- User-Agent names the project and a contact page
- linked attachments (pdf/doc/xls/wps/zip/ofd) on the same site are fetched once, same rules
"""
import hashlib, os, re, sys, time, urllib.parse, urllib.request, urllib.robotparser, urllib.error
from datetime import datetime, timezone

UA = "EU-China-Commons-Observatory/1.0 (research archive; +https://eu-china-commons.eu/)"
MIN_DELAY = 10          # seconds between two requests to the same host
MAX_BYTES = 60_000_000  # skip larger files
ATT = re.compile(r'href=["\']([^"\']+\.(?:pdf|docx?|xlsx?|wps|et|zip|rar|ofd))["\']', re.I)
CHALLENGE = re.compile(r'captcha|验证码|滑块|安全验证|人机验证|_waf_|acw_sc__v2|访问过于频繁', re.I)

queue, out = sys.argv[1], sys.argv[2]
os.makedirs(os.path.join(out, "files"), exist_ok=True)
idx_path = os.path.join(out, "index.tsv")
done = set()
if os.path.exists(idx_path):
    for line in open(idx_path, encoding="utf8"):
        f = line.rstrip("\n").split("\t")
        if len(f) >= 5 and f[4] in ("200", "challenge", "robots", "toolarge"):
            done.add(f[1])
last_hit, robots = {}, {}

def now(): return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

def wait(host):
    d = MIN_DELAY - (time.time() - last_hit.get(host, 0))
    if d > 0: time.sleep(d)
    last_hit[host] = time.time()

def allowed(url):
    p = urllib.parse.urlsplit(url); base = f"{p.scheme}://{p.netloc}"
    if base not in robots:
        rp = urllib.robotparser.RobotFileParser(); wait(p.netloc)
        try:
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                rp.parse(r.read(200_000).decode("utf8", "ignore").splitlines())
        except Exception:
            rp.parse([])  # no robots.txt or unreachable: allowed
        robots[base] = rp
    return robots[base].can_fetch(UA, url)

def record(url, fname, code, sha=""):
    with open(idx_path, "a", encoding="utf8") as f:
        f.write(f"{now()}\t{url}\t{fname}\tcn-worker\t{code}\t{sha}\n")
    done.add(url)

def fetch(url, depth=0):
    if url in done: return
    host = urllib.parse.urlsplit(url).netloc
    if not allowed(url): return record(url, "", "robots")
    wait(host)
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.5"})
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            code, ctype = r.status, r.headers.get("Content-Type", "")
            body = r.read(MAX_BYTES + 1)
    except urllib.error.HTTPError as e:
        return record(url, "", str(e.code))
    except Exception as e:
        return record(url, "", "000:" + type(e).__name__)
    if len(body) > MAX_BYTES: return record(url, "", "toolarge")
    ext = os.path.splitext(urllib.parse.urlsplit(url).path)[1].lower()
    if not re.fullmatch(r"\.(pdf|docx?|xlsx?|wps|et|zip|rar|ofd)", ext): ext = ".html"
    if ext == ".html" and CHALLENGE.search(body[:200_000].decode("utf8", "ignore")):
        return record(url, "", "challenge")   # never solved, never retried
    fname = f"files/{host}-{hashlib.sha1(url.encode()).hexdigest()[:10]}.cn{ext}"
    with open(os.path.join(out, fname), "wb") as f: f.write(body)
    record(url, fname, str(code), hashlib.sha256(body).hexdigest())
    if ext == ".html" and depth == 0:
        for a in sorted(set(ATT.findall(body.decode("utf8", "ignore")))):
            au = urllib.parse.urljoin(url, a)
            if urllib.parse.urlsplit(au).netloc == host: fetch(au, 1)

for line in open(queue, encoding="utf8"):
    u = line.strip().split("\t")[0]
    if u.startswith("http"): fetch(u)
print(now(), "queue finished;", len(done), "URLs recorded")
