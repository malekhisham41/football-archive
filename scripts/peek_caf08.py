import json
d = json.load(open('/workspace/site/data/cafcl2008.json'))
for g in d['groups']:
    print(g['name'], [r['team'] for r in g['table']])
    for m in g['matches']:
        if m['a'] == '?':
            print('   UNRESOLVED', m['date'], '|', m['raw'])
