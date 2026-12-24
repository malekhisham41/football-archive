p = 'scripts/parse_afcon08f.py'
s = open(p).read()
old = """        cur['matches'].append({'date': f"{mm.group(1)}-{mm.group(2)}-{mm.group(3)}", 'h': mm.group(4).strip(),
                               'hs': int(mm.group(5)), 'as_': int(mm.group(6)), 'a': mm.group(7).strip(),
                               'venue': (mm.group(8) or '').strip()})"""
new = """        away = re.sub(r'\\s*\\[.*$', '', mm.group(7)).strip()
        note = ' '.join(re.findall(r'\\[([^\\]]+)\\]', mm.group(7)))
        cur['matches'].append({'date': f"{mm.group(1)}-{mm.group(2)}-{mm.group(3)}", 'h': mm.group(4).strip(),
                               'hs': int(mm.group(5)), 'as_': int(mm.group(6)), 'a': away,
                               'venue': (mm.group(8) or '').strip(), 'note': note})"""
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
