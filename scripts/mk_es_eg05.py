import json, re, subprocess

# Spain
subprocess.run(['python3', 'scripts/parse_es.py', '/workspace/src/span05.html', 'data/es2004-05.json'],
               cwd='/workspace/site', check=False)
p = '/workspace/site/data/es2004-05.json'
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
tab = d['table'] if isinstance(d, dict) else []
print('spain blocks', len(split), 'matches', sum(len(x['matches']) for x in split))
print('top:', [(t['pos'], t['team'], t['pts']) for t in tab[:3]])

# Egypt
s = open('/workspace/site/scripts/parse_eg04.py').read()
s = s.replace('egy04.txt', 'egy05.txt').replace('eg2003-04.json', 'eg2004-05.json')
open('/workspace/site/scripts/parse_eg05.py', 'w').write(s)
