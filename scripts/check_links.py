#!/usr/bin/env python3
"""Check every internal link and asset reference in the built site resolves to a real file."""
import os, re, sys, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HREF = re.compile(r'(?:href|src)="([^"]+)"')
bad = []
pages = 0
for dp, _, fs in os.walk(ROOT):
    if '/.git' in dp: continue
    for f in fs:
        if not f.endswith('.html'): continue
        p = os.path.join(dp, f); pages += 1
        s = open(p, encoding='utf-8', errors='replace').read()
        for u in HREF.findall(s):
            u = html.unescape(u)
            if u.startswith(('http://','https://','mailto:','#','data:','sms:','tel:')) or not u: continue
            t = u.split('#')[0].split('?')[0]
            if not t: continue
            tp = os.path.normpath(os.path.join(dp, t))
            if not os.path.exists(tp): bad.append((os.path.relpath(p, ROOT), u))
print(f"pages: {pages}  broken: {len(bad)}")
for a, b in bad[:30]: print(" ", a, "->", b)
sys.exit(1 if bad else 0)
