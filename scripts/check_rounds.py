import json
from collections import Counter
d = json.load(open('/workspace/site/data/pl2003.json'))
for r in d:
    if len(r['matches']) != 20:
        print('round', r.get('round'), 'matches', len(r['matches']), r.get('dates'))
        for m in r['matches'][:4]:
            print('   ', m['h'], m['hg'], m['ag'], m['a'])
c = Counter()
for r in d:
    for m in r['matches']:
        c[m['h']] += 1
        c[m['a']] += 1
print('teams short:', {k: v for k, v in c.items() if v != 38})
