p = 'scripts/parse_lc06.py'
s = open(p).read()
s = s.replace("end = next(k for k, l in enumerate(lines) if 'ZZZ' in l and k > start)", "end = len(lines)")
open(p, 'w').write(s)
print('ok')
