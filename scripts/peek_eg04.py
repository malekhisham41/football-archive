import json, re
d = json.load(open('/workspace/site/data/eg2003-04.json'))
rounds = d['rounds'] if isinstance(d, dict) else d
print('blocks', len(rounds))
for r in rounds[:6]:
    print('round', r.get('round'), 'n', len(r['matches']), 'dates', r.get('dates'))
    for m in r['matches'][:3]:
        print('   ', m.get('h'), m.get('hs'), m.get('as'), m.get('a'))
print('table rows', len(d.get('table', [])) if isinstance(d, dict) else 0)
