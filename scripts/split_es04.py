import json

p = '/workspace/site/data/es2003-04.json'
d = json.load(open(p))
rounds = d['rounds'] if isinstance(d, dict) else d
split = []
for r in rounds:
    ms = r['matches']
    if len(ms) > 10:
        for i in range(0, len(ms), 10):
            chunk = ms[i:i + 10]
            split.append({'round': 0, 'dates': sorted({m.get('date', '') for m in chunk if m.get('date')}), 'matches': chunk})
    else:
        split.append(r)
for i, r in enumerate(split, 1):
    r['round'] = i
if isinstance(d, dict):
    d['rounds'] = split
    json.dump(d, open(p, 'w'), indent=1)
else:
    json.dump(split, open(p, 'w'), indent=1)
print('spain blocks now', len(split), 'matches', sum(len(x['matches']) for x in split))
tab = d['table'] if isinstance(d, dict) else []
print('top of table:', [(t['pos'], t['team'], t['pts']) for t in tab[:3]])
