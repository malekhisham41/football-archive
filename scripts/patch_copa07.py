p = 'scripts/parse_copa07.py'
s = open(p).read()
old = "for a, b in [('\\u2013', '-'), ('\\u2014', '-'), ('\\xa0', ' ')]:"
new = ("for a, b in [('\\u2013', '-'), ('\\u2014', '-'), ('\\xa0', ' '), ('\\x96', '-'), ('\\x97', '-'),\n"
       "              ('\\u0096', '-'), ('\\u0097', '-')]:")
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
