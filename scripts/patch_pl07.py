p = 'scripts/parse_pl07.py'
s = open(p).read()
old = "ALIAS = {'Wigan': 'Wigan Athletic'}"
new = "ALIAS = {'Wigan': 'Wigan Athletic', 'Charlton Ahletic': 'Charlton Athletic', 'Blackburn Rovers': 'Blackburn Rovers'}"
assert old in s
s = s.replace(old, new, 1)
old2 = """            nm = m[k]
            nm = re.sub(r'\\[.*$', '', nm)
            nm = re.split(r'\\s{2,}', nm)[0].strip()"""
new2 = """            nm = m[k]
            nm = re.sub(r'\\[.*$', '', nm)
            nm = nm.replace('\\t', ' ')
            nm = re.split(r'\\s{2,}', nm)[0].strip()"""
assert old2 in s
s = s.replace(old2, new2, 1)
open(p, 'w').write(s)
print('ok')
