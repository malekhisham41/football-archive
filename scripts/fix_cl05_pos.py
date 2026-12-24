import json
p = '/workspace/site/data/cl2005.json'
d = json.load(open(p))
for g in d['g1']:
    for t in g['table']:
        t['pos_g1'] = [g['name'], t['pos'], t['pts']]
json.dump(d, open(p, 'w'), indent=1)
print('pos_g1 added to', sum(len(g['table']) for g in d['g1']), 'clubs')
print(d['g1'][0]['table'][0])
