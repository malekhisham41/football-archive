import re, json

lines = open('/workspace/src/egy2010.txt', encoding='latin-1').read().split('\n')
r1 = next(i for i, l in enumerate(lines) if l.strip() == 'Round 1')
ft = next(i for i, l in enumerate(lines) if i > r1 and l.strip() == 'Final Table:')
seg = lines[r1:ft]

TBL = re.compile(r'^\s*(?:(\d{1,2})\.)?\s*([A-Za-z].+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(.*)$')
table = []
for l in lines[:r1]:
    m = TBL.match(l)
    if m and len(table) < 16:
        table.append({'pos': int(m.group(1)) if m.group(1) else len(table) + 1,
                      'team': re.sub(r'\s*\(.*?\)\s*', '', m.group(2)).strip(),
                      'p': int(m.group(3)), 'w': int(m.group(4)), 'd': int(m.group(5)), 'l': int(m.group(6)),
                      'gf': int(m.group(7)), 'ga': int(m.group(8)), 'pts': int(m.group(9)),
                      'note': m.group(10).strip()})

ALIAS = {'Ahly': 'Al-Ahly', 'Ahli': 'Al-Ahly', 'Zamalek': 'Zamalek', 'Ismaily': 'Ismaily',
         'Jaish': 'Al-Jaish', 'H Hodoud': 'Haras al-Hodoud', 'G Mehalla': 'Ghazl Al-Mehalla',
         'Ghazl Mehalla': 'Ghazl Al-Mehalla', 'Petrojet': 'Petrojet', 'Mokawloon': 'Mokawloon al-Arab',
         'Mokawleen': 'Mokawloon al-Arab', 'ENPPI': 'ENPPI', 'Masry': 'Al-Masry', 'Suez Cement': 'Suez Cement',
         'Tersana': 'Al-Tersana', 'Ittihad': 'Ittihad', 'Tanta': 'Tanta', 'Assiut Petrol': 'Assiout Petroleum',
         'Olympic': 'Olympic', 'Haras Hodoud': 'Haras al-Hodoud', 'B Mehalla': 'Baladiyyat Al-Mehalla',
         'Suez Cement': 'Asmant Suez', 'Asyut Petrol': 'Assyut Petrol', 'ENPII': 'ENPPI',
         'Shorta': 'Ittihad Al-Shorta', 'Itesalat': 'Itesalat', 'Gouna': 'Al-Gouna'}

RND = re.compile(r'^Round (\d+)\s*(?:\[(.+?)\])?\s*$')
DATE = re.compile(r'^\[(.+?)\]\s*$')
MATCH = re.compile(r'^([^\d]+?)\s+(\d+)-(\d+)\s+(\S.*?)\s*$')
MATCH2 = re.compile(r'^(\S.*?)\s+(\d+)-(\d+)\s{2,}(\S.*?)\s*$')

rounds, cur, date, last, unmatched = [], None, '', None, []
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    m = RND.match(t)
    if m:
        cur = {'round': int(m.group(1)), 'dates': [m.group(2)] if m.group(2) else [], 'matches': []}
        rounds.append(cur); date = m.group(2) or ''; last = None
        continue
    if cur is None:
        continue
    d = DATE.match(t)
    if d:
        date = d.group(1); cur['dates'].append(date); continue
    if ln.startswith(' '):
        if last is not None and t.startswith('['):
            last['sc'] = (last['sc'] + ' ' + t.strip('[]').strip()).strip()
        continue
    awd = re.match(r'^(\S.*?)\s+awd\s+(\S.*?)\s+\[(.+)$', ln.rstrip())
    if awd:
        h, a, note = awd.group(1).strip(), awd.group(2).strip(), awd.group(3).strip()
        g = re.search(r'awarded (\d+)-(\d+)', note)
        hs, as_ = (int(g.group(1)), int(g.group(2))) if g else (0, 0)
        last = {'h': ALIAS.get(h, h), 'a': ALIAS.get(a, a), 'hs': hs, 'as_': as_, 'hg': hs, 'ag': as_,
                'date': date, 'd': date, 'sc': '', 'scorers': '', 'att': '',
                'note': note}
        cur['matches'].append(last)
        continue
    t2 = re.sub(r'\s+(due to .*|\].*)$', '', ln.rstrip())
    mm = MATCH.match(t2) or MATCH2.match(t2)
    if mm:
        h, hs, as_, a = mm.groups()
        a = re.split(r'\s{2,}', a.strip())[0]
        h = re.split(r'\s{2,}', h.strip())[0]
        last = {'h': ALIAS.get(h.strip(), h.strip()), 'a': ALIAS.get(a.strip(), a.strip()),
                'hs': int(hs), 'as_': int(as_), 'hg': int(hs), 'ag': int(as_),
                'date': date, 'd': date, 'sc': '', 'scorers': '', 'att': ''}
        cur['matches'].append(last)
        continue
    if re.search(r'\d+-\d+', t):
        unmatched.append(t[:80])

json.dump({'rounds': rounds, 'table': table}, open('/workspace/site/data/eg2009-10.json', 'w'), indent=1, ensure_ascii=False)
print('rounds', len(rounds), 'matches', sum(len(r['matches']) for r in rounds), 'table', len(table))
print('unmatched', len(unmatched))
for u in unmatched[:6]:
    print('  !', u)

calc = {}
for r in rounds:
    for m in r['matches']:
        for t, gf, ga in ((m['h'], m['hs'], m['as_']), (m['a'], m['as_'], m['hs'])):
            c = calc.setdefault(t, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
bad = 0
for row in table:
    c = calc.get(row['team'])
    if not c or any(c[k] != row[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
        bad += 1
        print('MISMATCH', row['team'], row, c)
print('teams', len(calc), 'mismatches', bad)
