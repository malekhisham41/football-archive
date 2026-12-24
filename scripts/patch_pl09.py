import json
ALIAS = {'Blackburn': 'Blackburn Rovers', 'Bolton': 'Bolton Wanderers', 'Hull': 'Hull City',
         'Manchester C': 'Manchester City', 'Manchester U': 'Manchester United',
         'Newcastle': 'Newcastle United', 'Newcastle U': 'Newcastle United', 'Stoke': 'Stoke City',
         'Tottenham': 'Tottenham Hotspur', 'WBA': 'West Bromwich Albion', 'West Ham': 'West Ham United'}
p = '/workspace/site/data/pl2009.json'
d = json.load(open(p))
for r in d:
    for m in r['matches']:
        m['h'] = ALIAS.get(m['h'], m['h'])
        m['a'] = ALIAS.get(m['a'], m['a'])
json.dump(d, open(p, 'w'), indent=1)

t = json.load(open('/workspace/site/data/pl2009_table.json'))
calc = {}
for r in d:
    for m in r['matches']:
        for tm in (m['h'], m['a']):
            calc.setdefault(tm, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[m['h']], calc[m['a']]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hs']; hh['ga'] += m['as']; aa['gf'] += m['as']; aa['ga'] += m['hs']
        if m['hs'] > m['as']:
            hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hs'] < m['as']:
            aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else:
            hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
bad = 0
for row in t:
    c = calc.get(row['team'])
    if not c or any(c[x] != row[x] for x in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
        bad += 1
        print('MISMATCH', row['team'], row, c)
print('teams', len(calc), 'mismatches', bad, 'matches', sum(len(r['matches']) for r in d))
