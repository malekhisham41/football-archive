import json
p = '/workspace/site/data/leagcup2010.json'
d = json.load(open(p))
ALIAS = {'Manchester U': 'Manchester United', 'Manchester C': 'Manchester City',
         'Aston Villa': 'Aston Villa', 'Blackburn': 'Blackburn Rovers'}
for r in d:
    for m in r['matches']:
        m['h'] = ALIAS.get(m['h'], m['h'])
        m['a'] = ALIAS.get(m['a'], m['a'])
json.dump(d, open(p, 'w'), indent=1)
names = sorted({m[k] for r in d for m in r['matches'] for k in ('h', 'a')})
print(len(names), names)
