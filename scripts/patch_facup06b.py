p = 'scripts/parse_facup06.py'
s = open(p).read()
old = "\\s*\\[(.*)$')"
new = "\\s*(?:\\[(.*))?$')"
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('patched')
