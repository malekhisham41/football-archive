import json, re

# Spain: regroup the source blocks into rounds of exactly ten matches, in order
p = '/workspace/site/data/es2004-05.json'
d = json.load(open(p))
rounds = d['rounds'] if isinstance(d, dict) else d
flat = [m for r in rounds for m in r['matches']]
out = []
for i in range(0, len(flat), 10):
    chunk = flat[i:i + 10]
    out.append({'round': len(out) + 1, 'dates': sorted({m.get('date', '') for m in chunk if m.get('date')}),
                'matches': chunk})
if isinstance(d, dict):
    d['rounds'] = out
    json.dump(d, open(p, 'w'), indent=1)
else:
    json.dump(out, open(p, 'w'), indent=1)
print('spain rounds', len(out), 'matches', sum(len(r['matches']) for r in out))

# Egypt: find where the league section ends
lines = open('/workspace/src/egy05.txt', encoding='latin-1').read().split('\n')
for i, l in enumerate(lines):
    t = l.strip()
    if re.match(r'(?i)^(egyptian cup|cup 2004|cup 2005|egypt cup)', t) or ('Cup' in t and len(t) < 40 and i > 200):
        print(i, repr(t[:60]))
        break
print('total lines', len(lines))
