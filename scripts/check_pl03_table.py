import json, re, unicodedata
d = json.load(open('/workspace/site/data/pl2003.json'))
tab = json.load(open('/workspace/site/data/pl2003_table.json'))
def key(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z]', '', n.lower())
calc = {}
for r in d:
    for m in r['matches']:
        for t in (m['h'], m['a']):
            calc.setdefault(key(t), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[key(m['h'])], calc[key(m['a'])]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hs']; hh['ga'] += m['as']; aa['gf'] += m['as']; aa['ga'] += m['hs']
        if m['hs'] > m['as']: hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hs'] < m['as']: aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else: hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
bad = 0
for row in tab:
    c = calc.get(key(row['team']))
    if not c or any(c[k] != row[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
        bad += 1
        print('MISMATCH', row['team'], row, c)
print('teams', len(calc), 'table rows', len(tab), 'mismatches', bad)
