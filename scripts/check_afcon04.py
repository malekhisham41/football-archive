import json, re

d = json.load(open('/workspace/site/data/afcon2004.json'))
bad = 0
for g in d['groups']:
    calc = {}
    for m in g['matches']:
        for t in (m['h'], m['a']):
            calc.setdefault(t.lower(), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[m['h'].lower()], calc[m['a'].lower()]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hg']; hh['ga'] += m['ag']; aa['gf'] += m['ag']; aa['ga'] += m['hg']
        if m['hg'] > m['ag']:
            hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hg'] < m['ag']:
            aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else:
            hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
    for row in g['table']:
        c = calc.get(row['team'].lower())
        if not c or any(c[x] != row[x] for x in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
            bad += 1
            print('MISMATCH', g['name'], row['team'], row, c)
print('table mismatches', bad)
