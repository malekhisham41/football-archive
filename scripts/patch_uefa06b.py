p = 'scripts/parse_uefa06.py'
s = open(p).read()
old = "mm = re.match(r'^(\\S.*?)\\s{2,}(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s*$', t)"
new = "mm = re.match(r'^(\\S.*?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s*$', t)"
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('patched')
