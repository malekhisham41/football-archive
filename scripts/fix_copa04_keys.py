import json
p = '/workspace/site/data/copadelrey2004.json'
d = json.load(open(p))
for r in d:
    for m in r['matches']:
        m.setdefault('hd', '')
        m.setdefault('ad', '')
        m.setdefault('date', '')
json.dump(d, open(p, 'w'), indent=1)
print('ok', sum(len(r['matches']) for r in d))
