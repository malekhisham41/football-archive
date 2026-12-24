import json
d = json.load(open('/workspace/site/data/pl2002.json'))
print(d[0]['round'], d[0]['dates'])
print(json.dumps(d[0]['matches'][0], indent=1))
print('blocks', len(d))
