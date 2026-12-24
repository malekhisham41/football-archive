p = 'scripts/parse_uefa07.py'
s = open(p).read()
old = "mg = re.match(r'^([A-Z][a-z]{2}\\s+\\d{1,2}):\\s*(\\S.*?)\\s{2,}(\\d+)\\s{2,}(\\S.*?)\\s{2,}(\\d+)\\s*$', t)"
new = "mg = re.match(r'^([A-Z][a-z]{2}\\s+\\d{1,2}):\\s*(\\S.*?)\\s{2,}(\\d+)\\s{2,}(\\S.*?)\\s{2,}(\\d+)[a-z*]?\\s*$', t)"
assert old in s, 'mg'
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
