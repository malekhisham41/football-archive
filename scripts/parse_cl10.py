import re, json

lines = open('/workspace/src/ec200910.txt', encoding='utf-8').read().split('\n')
TBL = re.compile(r'^(.+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)[a-z*]?(?:\s+\[(.*?)\])?(?:\s+(.*))?$')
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
    return h, hc, a, ac, sc[0], sc[1], sc[2], (sc[3] if len(sc) > 3 else '')

start = next(k for k, l in enumerate(lines) if l.strip() == 'Group A')
end = next(k for k, l in enumerate(lines) if k > start and l.strip().startswith('1/8 Finals'))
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
        m2 = re.search(r'\((\d)\)\s+(\d+)[a-z*]?\s*$', t)
        if m2:
            t1 = t[:m2.start()].rstrip()
            m1 = re.search(r'\((\d)\)\s+(\d+)[a-z*]?\s+(\S.*)$', t1)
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

# knockout: 1/8 finals, quarter-finals, semi-finals, final
buckets = {'r16': [], 'qf': [], 'sf': []}
i = end
fin = None
order = {'1/8 Finals': 'r16', 'Quarter-Finals': 'qf', 'Semi-Finals': 'sf'}
curk = None
while i < len(lines):
    t = lines[i].strip()
    hd = next((k for k in order if t.startswith(k)), None)
    if hd:
        curk = buckets[order[hd]]
        i += 1
        continue
    if t.startswith('Final ('):
        venue_raw = t[t.index('(') + 1:t.rindex(')')]
        fin = {'venue': venue_raw, 'raw': []}
        i += 1
        while i < len(lines) and lines[i].strip():
            fin['raw'].append(lines[i].strip())
            i += 1
        break
    if curk is not None and re.search(r'\d-\d', t) and not t.startswith(('x ', 'y ')):
        tie = parse_tie(t)
        if tie:
            h, hc, a, ac, l1, l2, agg, pens = tie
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
            curk.append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2, 'agg': agg, 'pens': pens.rstrip('p*'),
                         'extra': '', 'sc1': sc1, 'sc2': sc2})
            i = j
            continue
    i += 1

final = None
if fin:
    m = re.match(r'^(.+?)\s{2,}([A-Za-z]{3})\s+(.+?)\s{2,}([A-Za-z]{3})\s+(\d+)-(\d+)(?:\s+(\d+-\d+)p)?\s*$', fin['raw'][0]) if fin['raw'] else None
    if m:
        sc = ' '.join(x.strip() for x in fin['raw'][1:]).replace('[', '').replace(']', '').strip()
        parts = [p.strip() for p in fin['venue'].split(',')]
        date = parts[0]
        venue = ', '.join(parts[1:])
        final = {'h': m.group(1).strip(), 'a': m.group(3).strip(), 'hs': int(m.group(5)), 'as_': int(m.group(6)),
                 'pens': m.group(7) or '', 'venue': venue, 'date': date, 'att': '67,000', 'sc': sc}

ALIAS = {'Lazio': 'Lazio (Roma)', 'Rosenborg BK': 'Rosenborg BK (Trondheim)'}
for g in groups:
    for m in g['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
    for r in g['table']:
        r['team'] = ALIAS.get(r['team'], r['team'])

out = {'g1': groups, 'g2': [], 'r16': buckets['r16'], 'qf': buckets['qf'], 'sf': buckets['sf'], 'final': final, 'qual': []}
json.dump(out, open('/workspace/site/data/cl2010.json', 'w'), indent=1)
print('groups', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('r16', len(buckets['r16']), 'qf', len(buckets['qf']), 'sf', len(buckets['sf']))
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
