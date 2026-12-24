import json, re
lines = open('/workspace/src/engcup06.txt', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(lines) if l.strip() == 'Second Round')
e = next(i for i, l in enumerate(lines) if i > s and l.strip() == 'Third Round')
d = json.load(open('/workspace/site/data/facup2006.json'))
r2 = [r for r in d if r['name'] == '2nd Round'][0]
print('parsed', len(r2['matches']))
for l in lines[s:e]:
    t = l.strip()
    if re.search(r'\d+-\d+', t) and not t.startswith('['):
        print('SRC', t[:110])
