p = '/workspace/site/scripts/parse_eg05.py'
s = open(p).read()
old = "lines = open('/workspace/src/egy05.txt', encoding='latin-1').read()"
new = """_raw = open('/workspace/src/egy05.txt', encoding='latin-1').read()
_lines = _raw.split('\\n')
_r1 = next(i for i, l in enumerate(_lines) if l.strip() == 'Round 1')
_ft = next(i for i, l in enumerate(_lines) if i > _r1 and l.strip() == 'Final Table:')
lines = '\\n'.join(_lines[:_ft]).replace"""
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('ok')
