import re, json
lines = open('/workspace/src/pl08.txt', encoding='latin-1').read().split('\n')
TBL = re.compile(r'^\s*(\d{1,2})\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(.*)$')
table = []
for l in lines:
    m = TBL.match(l)
    if m and len(table) < 20:
        table.append({'pos': int(m.group(1)), 'team': re.sub(r'\s*\(.*?\)\s*', '', m.group(2)).strip(),
                      'p': int(m.group(3)), 'w': int(m.group(4)), 'd': int(m.group(5)), 'l': int(m.group(6)),
                      'gf': int(m.group(7)), 'ga': int(m.group(8)), 'pts': int(m.group(9)),
                      'note': m.group(10).strip()})
json.dump(table, open('/workspace/site/data/pl2008_table.json', 'w'), indent=1)
print(len(table), table[0] if table else None)

d = json.load(open('/workspace/site/data/pl2008.json'))
calc = {}
for r in d:
    for m in r['matches']:
        for t in (m['h'], m['a']):
            calc.setdefault(t.lower(), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[m['h'].lower()], calc[m['a'].lower()]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hs']; hh['ga'] += m['as']; aa['gf'] += m['as']; aa['ga'] += m['hs']
        if m['hs'] > m['as']:
            hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hs'] < m['as']:
            aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else:
            hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
bad = 0
for row in table:
    c = calc.get(row['team'].lower())
    if not c or any(c[x] != row[x] for x in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
        bad += 1
        print('MISMATCH', row['team'], row, c)
print('teams', len(calc), 'mismatches', bad)
