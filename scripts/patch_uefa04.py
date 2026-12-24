p = '/workspace/site/scripts/parse_uefa04.py'
s = open(p).read()
old = 'and not parse_tie(seg[j].strip())'
new = 'and not parse_tie(seg[j].strip()) and len(SCORE.findall(seg[j])) < 3'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('ok')
