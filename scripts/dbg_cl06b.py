import json
d = json.load(open('/workspace/site/data/cl2006.json'))
for g in d['g1'] if 'g1' in d else d['groups']:
    print(g['name'], 'matches', len(g['matches']), 'table', len(g['table']))
    cnt = {}
    for m in g['matches']:
        for t in (m['h'], m['a']):
            cnt[t] = cnt.get(t, 0) + 1
    print('   ', {k: v for k, v in sorted(cnt.items())})
    print('   table teams', [t['team'] for t in g['table']])
