p = 'scripts/parse_es06.py'
s = open(p).read()
old = """    d = DATE.match(t)
    if d:
        date = d.group(1); cur['dates'].append(date); continue"""
new = """    d = DATE.match(t)
    if d and re.search(r'(?i)\\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\\b', d.group(1)) and len(d.group(1)) < 24:
        date = d.group(1); cur['dates'].append(date); continue"""
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('patched')
