p = 'scripts/parse_pl08.py'
s = open(p).read()
old = "ALIAS = {'Wigan': 'Wigan Athletic',"
new = "ALIAS = {'Wigan': 'Wigan Athletic', 'Wigan Ahletic': 'Wigan Athletic', 'Wigan Atletic': 'Wigan Athletic',"
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
