import re, json
lines = open('/workspace/src/afcon08.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip() == 'Group Stage')
seg = lines[start:]
# find the real group headers (after Group Stage, skipping the TOC which precedes it)
grp_idx = [(i, l.strip()) for i, l in enumerate(seg) if re.match(r'^Group \d+$', l.strip())]
print(grp_idx[:4])
d = json.load(open('/workspace/site/data/afconq2008.json'))
for g in d:
    if g['name'] in ('Group 2', 'Group 5', 'Group 10', 'Group 11'):
        print('==', g['name'], 'matches', len(g['matches']))
        for m in g['matches']:
            print('   ', m['h'], m['hs'], m['as_'], m['a'])
        print('   table', [t['team'] for t in g['table']])
