import json
d = json.load(open('/workspace/site/data/uefa2006.json'))
for g in d['groups']:
    if g['name'] in ('C', 'D'):
        print('Group', g['name'], len(g['matches']))
        for m in g['matches']:
            print('   ', m['h'], m['hs'], '-', m['as_'], m['a'])
        print('   table:', [t['team'] for t in g['table']])
