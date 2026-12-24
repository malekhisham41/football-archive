import json
for f in ('es2002-03.json', 'es2003-04.json', 'eg2002-03.json', 'eg2003-04.json'):
    d = json.load(open('/workspace/site/data/' + f))
    if isinstance(d, dict):
        r = d.get('rounds', [])
    else:
        r = d
    sizes = [len(x['matches']) for x in r]
    print(f, 'blocks', len(r), 'matches', sum(sizes), 'sizes', sorted(set(sizes)))
