import json
from collections import Counter
for f in ('data/pl2002.json', 'data/pl2003.json'):
    d = json.load(open('/workspace/site/' + f))
    ms = [m for r in d for m in r['matches']]
    c = Counter()
    for m in ms:
        c[m['h']] += 1
        c[m['a']] += 1
    print(f, 'matches', len(ms), 'teams', len(c))
    print('  odd:', sorted([k for k, v in c.items() if v < 10])[:14])
    print('  sample:', sorted(c)[:6])
