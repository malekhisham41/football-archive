import re
lines = open('/workspace/src/ec200304.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('UEFA Cup 2003-04'))
seg = lines[start:]
RND = re.compile(r'^(Qualifying Phase|First Round|Second Round|Third Round|Fourth Round|Quarter-Finals|Semi-Finals|Final)\s*(?:\((.*)\))?\s*$')
CODE = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')
cur = None
for ln in seg:
    t = ln.strip()
    m = RND.match(t)
    if m:
        cur = m.group(1)
        continue
    if re.search(r'\d-\d', t) and re.search(r'[A-Za-z]{3}\s', t) and cur == 'First Round':
        f = re.split(r'\s{2,}', t)
        ok = len(f) >= 5 and (CODE.match(f[1]) or CODE.match(f[0][-3:]))
        sc = SCORE.findall(' '.join(f[4:] if len(f) > 4 else f))
        if not (ok and len(sc) >= 3):
            print(repr(t[:100]))
