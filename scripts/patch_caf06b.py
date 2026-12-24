p = 'scripts/parse_caf06b.py'
s = open(p).read()
old = "TBL = re.compile(r'^\\s*(\\d)\\.\\s*(.+?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)-\\s*(\\d+)\\s+(\\d+)\\s*$')"
new = "TBL = re.compile(r'^\\s*(\\d)\\.\\s*(.+?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)-\\s*(\\d+)\\s+(\\d+)[a-z*]?\\s*$')"
assert old in s
s = s.replace(old, new, 1)
s = s.replace("""for g in groups:
    tn = [r['team'] for r in g['table']]""", """ALIAS = {'CS Sfax': 'CS Sfaxien', 'Enyimba': 'Enyimba (Aba)', 'Asante Kotoko': 'Asante Kotoko (Kumasi)',
         'JS Kabylie': 'JS Kabylie (Tizi Ouzou)'}
for g in groups:
    for m in g['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
    tn = [r['team'] for r in g['table']]""")
open(p, 'w').write(s)
print('patched')
