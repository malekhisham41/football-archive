import json, sys
d = json.load(open('/workspace/site/data/afconq2004.json'))
name = sys.argv[1]
g = [x for x in d if x['name'] == name][0]
print('group', name, 'matches', len(g['matches']))
for m in g['matches']:
    print(m['date'], m['venue'], '|', m['h'], m['hg'], m['ag'], m['a'], '|', m['sc'][:40])
print('table:')
for r in g['table']:
    print(' ', r['pos'], r['team'], r['p'], r['w'], r['d'], r['l'], r['gf'], r['ga'], r['pts'])
