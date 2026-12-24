p = 'scripts/parse_eg07.py'
s = open(p).read()
old = """        last = {'h': ALIAS.get(h.strip(), h.strip()), 'a': ALIAS.get(a.strip(), a.strip()),
                'hs': int(hs), 'as_': int(as_), 'date': date, 'd': date, 'sc': ''}"""
new = """        last = {'h': ALIAS.get(h.strip(), h.strip()), 'a': ALIAS.get(a.strip(), a.strip()),
                'hs': int(hs), 'as_': int(as_), 'hg': int(hs), 'ag': int(as_),
                'date': date, 'd': date, 'sc': '', 'scorers': '', 'att': ''}"""
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
