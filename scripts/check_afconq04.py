import json, re, unicodedata
d = json.load(open('/workspace/site/data/afconq2004.json'))
def key(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z]', '', n.lower())
for g in d:
    calc = {}
    for m in g['matches']:
        if m['hg'] is None:
            continue
        for t in (m['h'], m['a']):
            calc.setdefault(key(t), {'p': 0, 'gf': 0, 'ga': 0, 'pts': 0, 'w': 0, 'd': 0, 'l': 0})
        hh, aa = calc[key(m['h'])], calc[key(m['a'])]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hg']; hh['ga'] += m['ag']; aa['gf'] += m['ag']; aa['ga'] += m['hg']
        if m['hg'] > m['ag']: hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hg'] < m['ag']: aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else: hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
    bad = []
    for r in g['table']:
        c = calc.get(key(r['team']))
        if not c:
            bad.append((r['team'], 'no matches'))
        elif any(c[k] != r[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
            bad.append((r['team'], c, {k: r[k] for k in ('p','w','d','l','gf','ga','pts')}))
    print('group', g['name'], 'matches', len(g['matches']), 'rows', len(g['table']), 'bad', len(bad))
    for b in bad:
        print('   ', b)
