p = 'scripts/parse_afconq08.py'
s = open(p).read()
old = """        last = {'h': mm.group(1).strip(), 'hs': int(mm.group(2)), 'as_': int(mm.group(3)), 'a': mm.group(4).strip(), 'sc': ''}"""
new = """        hh = re.split(r'\\s{2,}\\[', mm.group(1))[0].strip()
        aa = re.split(r'\\s{2,}\\[', mm.group(4))[0].strip()
        note = ''
        if '[' in mm.group(4):
            note = mm.group(4).split('[', 1)[1].strip(' ]')
        last = {'h': hh, 'hs': int(mm.group(2)), 'as_': int(mm.group(3)), 'a': aa, 'sc': '', 'note': note}"""
assert old in s
s = s.replace(old, new, 1)
s = s.replace("ALIAS = {'eqguinea': 'Eq. Guinea', 'ivorycoast': 'IVORY COAST'}",
              "ALIAS = {'eqguinea': 'Eq. Guinea', 'equatorialguinea': 'Eq. Guinea',\n"
              "         'congokinshasa': 'Congo-Kinsh.', 'congokinsh': 'Congo-Kinsh.',\n"
              "         'congobrazzaville': 'Congo-Brazz.', 'congobrazz': 'Congo-Brazz.'}")
open(p, 'w').write(s)
print('ok')
