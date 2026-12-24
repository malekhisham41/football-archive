p = 'scripts/parse_facup06.py'
s = open(p).read()
old = "    h, hd, score, a, ad, br = mm.groups()"
new = "    h, hd, score, a, ad, br = mm.groups()\n    br = br or ''"
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('patched')
