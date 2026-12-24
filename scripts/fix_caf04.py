import json
p = '/workspace/site/data/cafcl2004.json'
d = json.load(open(p))
d['final'] = d['final'][0] if isinstance(d['final'], list) else d['final']
d.setdefault('topscorers', [])
json.dump(d, open(p, 'w'), indent=1)
print('final', d['final']['h'], d['final']['agg'], d['final']['a'])
print('qual rounds', [(r['name'], len(r['ties'])) for r in d['qual']])
