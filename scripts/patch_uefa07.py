p = 'scripts/parse_uefa07.py'
s = open(p).read()
old = "start = next(k for k, l in enumerate(lines) if l.strip().startswith('UEFA Cup 2006-07'))"
new = "start = next(k for k, l in enumerate(lines) if l.strip() == 'Details UEFA Cup')"
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
