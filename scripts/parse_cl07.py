import re, json

lines = open('/workspace/src/ec200607.txt', encoding='utf-8').read().split('\n')
MATCH = re.compile(r'^([A-Z][a-z]{2})\s+(\d+):\s+(.+?)\s+(?:\((\d)\)\s+)?(\d+)\s+(.+?)\s+(?:\((\d)\)\s+)?(\d+)(?:\s*[a-z*]+)?\s*$')
TBL = re.compile(r'^(.{3,34}?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)[a-z*]?(?:\s+\[(.*?)\])?(?:\s+(.*))?$')
CODE = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')

def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 5:
        return None
    if CODE.match(f[1]) and CODE.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE.match(f[1]) and not CODE.match(f[3]) and CODE.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    elif not CODE.match(f[1]) and CODE.match(f[0][-3:]):
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    else:
        return None
    tail = ' '.join(rest)
    sc = SCORE.findall(tail)
    if len(sc) < 3:
        return None
    return h, hc, a, ac, sc[0], sc[1], sc[2]

start = next(k for k, l in enumerate(lines) if l.strip() == 'Group A')
end = next(k for k, l in enumerate(lines) if k > start and l.strip().startswith('Quarter-Finals'))
seg = lines[start:end]
groups, cur = [], None
for ln in seg:
    t = ln.strip()
    m = re.match(r'^Group ([A-H])$', t)
    if m:
        cur = {'name': m.group(1), 'table': [], 'matches': []}
        groups.append(cur)
        continue
    if cur is None or not t:
        continue
    if re.match(r'^[A-Z][a-z]{2}\s+\d+:', t):
        t = re.sub(r'^([A-Z][a-z]{2})\s+(\d+):', r'\1 \2:', t)
        m2 = re.search(r'\((\d)\)\s+(\d+)\s*$', t)
        if m2:
            t1 = t[:m2.start()].rstrip()
            m1 = re.search(r'\((\d)\)\s+(\d+)\s+(\S.*)$', t1)
            if m1:
                dm = re.match(r'^([A-Z][a-z]{2})\s+(\d+):\s*(.+)$', t1[:m1.start()].strip())
                if dm:
                    cur['matches'].append({'d': dm.group(1) + ' ' + dm.group(2), 'h': dm.group(3).strip(),
                                           'hht': m1.group(1), 'hs': int(m1.group(2)),
                                           'a': m1.group(3).strip(), 'aht': m2.group(1),
                                           'as_': int(m2.group(2)), 'sc': ''})
                    continue
    tb = TBL.match(ln)
    if tb and cur['matches']:
        cur['table'].append({'team': tb.group(1).strip(), 'p': int(tb.group(2)), 'w': int(tb.group(3)),
                             'd': int(tb.group(4)), 'l': int(tb.group(5)), 'gf': int(tb.group(6)),
                             'ga': int(tb.group(7)), 'pts': int(tb.group(8)), 'note': (tb.group(9) or '').strip(),
                             'pos': len(cur['table']) + 1})

k = next(k for k, l in enumerate(lines) if l.strip().startswith('Quarter-Finals'))
qf, sf, fin = [], [], None
i = k
while i < len(lines):
    t = lines[i].strip()
    if t.startswith('Quarter-Finals'):
        cur, i = qf, i + 1
        continue
    if t.startswith('Semi-Finals'):
        cur, i = sf, i + 1
        continue
    if t.startswith('Final ('):
        venue = t[t.index('(') + 1:t.rindex(')')]
        fin = {'venue': venue, 'raw': []}
        i += 1
        while i < len(lines) and lines[i].strip():
            fin['raw'].append(lines[i].strip())
            i += 1
        break
    tie = parse_tie(t) if re.search(r'\d-\d', t) else None
    if tie:
        h, hc, a, ac, l1, l2, agg = tie
        sc1 = sc2 = ''
        j = i + 1
        got = 0
        while j < len(lines) and got < 2 and lines[j].strip().startswith('['):
            txt = lines[j].strip().strip('[]')
            if got == 0:
                sc1 = txt
            else:
                sc2 = txt
            got += 1
            j += 1
        cur.append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2, 'agg': agg,
                    'extra': '', 'sc1': sc1, 'sc2': sc2})
        i = j
        continue
    i += 1

final = None
if fin:
    m = re.match(r'^(.+?)\s{2,}([A-Za-z]{3})\s+(.+?)\s{2,}([A-Za-z]{3})\s+(\d+)-(\d+)(?:\s+(\d+-\d+)p)?\s*$', fin['raw'][0]) if fin['raw'] else None
    if m:
        sc = ' '.join(x.strip() for x in fin['raw'][1:]).replace('[', '').replace(']', '').strip()
        date = re.search(r'([A-Z][a-z]+ \d{1,2})', fin['venue'])
        venue = fin['venue'].split(',', 1)[1].strip() if ',' in fin['venue'] else fin['venue']
        final = {'h': m.group(1).strip(), 'a': m.group(3).strip(), 'hs': int(m.group(5)), 'as_': int(m.group(6)),
                 'pens': m.group(7) or '', 'venue': venue, 'date': (date.group(1) + ' 2005') if date else '', 'att': '', 'sc': sc}

ALIAS = {'Galatasaray SK': 'Galatasaray SK (Istanbul)', 'SL Benfica': 'SL Benfica (Lisboa)', 'Rosenborg BK': 'Rosenborg BK (Trondheim)',
         'Olympiakos (Piraeus)': 'Olympiakos (Piraeus)', 'Schalke': 'Schalke 04'}
for g in groups:
    for m in g['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
if final:
    final['date'] = 'May 23 2007'
    final['venue'] = 'Olympic Stadium, Athens'
out = {'g1': groups, 'g2': [], 'qf': qf, 'sf': sf, 'final': final, 'qual': []}
json.dump(out, open('/workspace/site/data/cl2007.json', 'w'), indent=1)
print('groups', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('qf', len(qf), 'sf', len(sf))
print('final', final)
bad = 0
for g in groups:
    calc = {}
    for m in g['matches']:
        for t in (m['h'], m['a']):
            calc.setdefault(t, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[m['h']], calc[m['a']]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hs']; hh['ga'] += m['as_']; aa['gf'] += m['as_']; aa['ga'] += m['hs']
        if m['hs'] > m['as_']:
            hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hs'] < m['as_']:
            aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else:
            hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
    for row in g['table']:
        c = calc.get(row['team'])
        if not c or any(c[x] != row[x] for x in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
            bad += 1
            print('  MISMATCH', g['name'], row['team'], row, c)
print('table mismatches', bad)
