p = 'scripts/parse_cl06.py'
s = open(p).read()
old = """    if re.match(r'^[A-Z][a-z]{2}\\s+\\d+:', t):
        f = re.split(r'\\s{2,}', t)"""
new = """    if re.match(r'^[A-Z][a-z]{2}\\s+\\d+:', t):
        t = re.sub(r'^([A-Z][a-z]{2})\\s+(\\d+):', r'\\1 \\2:', t)
        f = re.split(r'\\s{2,}', t)"""
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('patched')
