p = 'scripts/parse_uefa06.py'
s = open(p).read()
old = "mg = re.match(r'^(?:([A-Z][a-z]{2}\\s+\\d{1,2}):\\s*)?(\\S.*?)\\s{2,}(\\d+)\\s{2,}(\\S.*?)\\s{2,}(\\d+)\\s*$', t)"
new = "mg = re.match(r'^([A-Z][a-z]{2}\\s+\\d{1,2}):\\s*(\\S.*?)\\s{2,}(\\d+)\\s{2,}(\\S.*?)\\s{2,}(\\d+)\\s*$', t)"
assert old in s, 'mg'
s = s.replace(old, new, 1)
old2 = "json.dump({'rounds': rounds, 'groups': groups}"
new2 = """ALIAS = {'Hertha BSC': 'Hertha BSC (Berlin)'}
for g in groups:
    for m in g['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
json.dump({'rounds': rounds, 'groups': groups}"""
assert old2 in s, 'dump'
s = s.replace(old2, new2, 1)
open(p, 'w').write(s)
print('patched')
