import re, json
lines = open('/workspace/src/ec200203.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('UEFA Cup 2002-03'))
seg = lines[start:]
RND = re.compile(r'^(Qualifying Phase|First Round|Second Round|Third Round|Fourth Round|Quarter-Finals|Semi-Finals|Final)\s*(?:\((.*)\))?\s*$')
CODE = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')
def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 4: return None
    if CODE.match(f[1]) and CODE.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE.match(f[1]) and not CODE.match(f[3]) and CODE.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    elif not CODE.match(f[1]) and CODE.match(f[0][-3:]) and len(f) >= 4:
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    else:
        return None
    tail = ' '.join(rest)
    sc = SCORE.findall(tail)
    if len(sc) < 3: return None
    flag = ''
    mm = re.search(r'(aet|agg)', tail)
    if mm: flag = mm.group(1)
    return h, hc, a, ac, sc[0], sc[1], sc[2], (sc[3] if len(sc) > 3 else ''), flag

def conv(txt):
    sides = []
    for side in txt.split(';'):
        out, mins = [], []
        for tok in [t.strip() for t in side.split(',') if t.strip()]:
            m = re.match(r"^(\d+)'\s*(?:\+\s*(\d+)')?\s*(.*)$", tok)
            if not m: continue
            minu = int(m.group(1)); name = m.group(3).strip(); flag = ''
            if re.search(r'\((own|o\.g\.)\)', name, re.I): flag = 'og'; name = re.sub(r'\((own|o\.g\.)\)', '', name, flags=re.I).strip()
            elif re.search(r'\((pen|p)\)', name, re.I): flag = 'pen'; name = re.sub(r'\((pen|p)\)', '', name, flags=re.I).strip()
            name = re.sub(r'^Ex\.', '', name).strip()
            if not name:
                mins.append(minu); continue
            out.append(f"{name} {minu}{flag}"); mins = []
        if out: sides.append(', '.join(out))
    return '; '.join(sides)
rounds, cur, i = [], None, 0
while i < len(seg):
    t = seg[i].strip()
    m = RND.match(t)
    if m and m.group(1) != 'Final':
        if cur is None or m.group(1) != cur['name'] or cur['ties']:
            cur = {'name': m.group(1), 'meta': t, 'ties': []}
            rounds.append(cur)
        i += 1; continue
    mm = parse_tie(t) if (cur is not None and re.search(r'\d-\d', t) and t[:1] not in '0123456789') else None
    if mm:
        h, hc, a, ac, l1, l2, agg, pens, flag = mm
        sc = []
        j = i + 1
        while j < len(seg) and len(sc) < 2 and seg[j].strip() and not RND.match(seg[j].strip()) and not parse_tie(seg[j].strip()):
            sc.append(seg[j].strip()); j += 1
        cur['ties'].append({'h': h.strip(), 'hc': hc, 'a': a.strip(), 'ac': ac, 'l1': l1, 'l2': l2,
                            'agg': agg, 'pens': pens or '', 'flag': flag or '',
                            'sc1': conv(sc[0]) if sc else '', 'sc2': conv(sc[1]) if len(sc) > 1 else ''})
        i = j; continue
    i += 1
json.dump(rounds, open('/workspace/site/data/uefa2003.json','w'), indent=1)
print([(r['name'], len(r['ties'])) for r in rounds], 'total', sum(len(r['ties']) for r in rounds))
for r in rounds[-3:]:
    for m in r['ties'][:3]: print(' ', m['h'], m['l1'], m['l2'], m['agg'], m['pens'], m['a'], '|', m['sc1'][:55], '|', m['sc2'][:55])
