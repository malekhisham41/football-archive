p = '/workspace/site/scripts/parse_eg09.py'
s = open(p).read()
old = "TBL = re.compile(r'^\\s*(\\d{1,2})\\.(.+?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)-\\s*(\\d+)\\s+(\\d+)\\s*(.*)$')"
new = "TBL = re.compile(r'^\\s*(?:(\\d{1,2})\\.)?\\s*([A-Za-z].+?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)-\\s*(\\d+)\\s+(\\d+)\\s*(.*)$')"
assert old in s, 'TBL not found'
s = s.replace(old, new)
old2 = ("        table.append({'pos': int(m.group(1)), 'team': re.sub(r'\\s*\\(.*?\\)\\s*', '', m.group(2)).strip(),")
new2 = ("        table.append({'pos': int(m.group(1)) if m.group(1) else len(table) + 1,\n"
        "                      'team': re.sub(r'\\s*\\(.*?\\)\\s*', '', m.group(2)).strip(),")
assert old2 in s, 'append not found'
s = s.replace(old2, new2)
# the other fields shift by one group when the position is optional
old3 = ("                      'p': int(m.group(3)), 'w': int(m.group(4)), 'd': int(m.group(5)), 'l': int(m.group(6)),\n"
        "                      'gf': int(m.group(7)), 'ga': int(m.group(8)), 'pts': int(m.group(9)),\n"
        "                      'note': m.group(10).strip()})")
new3 = ("                      'p': int(m.group(3)), 'w': int(m.group(4)), 'd': int(m.group(5)), 'l': int(m.group(6)),\n"
        "                      'gf': int(m.group(7)), 'ga': int(m.group(8)), 'pts': int(m.group(9)),\n"
        "                      'note': m.group(10).strip()})")
s = s.replace(old3, new3)
# name aliases seen in this season's match lines
old4 = "         'Suez Cement': 'Asmant Suez'}"
new4 = ("         'Suez Cement': 'Asmant Suez', 'Asyut Petrol': 'Assyut Petrol', 'ENPII': 'ENPPI',\n"
        "         'Shorta': 'Ittihad Al-Shorta', 'Itesalat': 'Itesalat'}")
assert old4 in s
s = s.replace(old4, new4)
open(p, 'w').write(s)
print('patched')
