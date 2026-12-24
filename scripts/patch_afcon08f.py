p = 'scripts/parse_afcon08f.py'
s = open(p).read()
s = s.replace("KO = re.compile(r'^(Quarter-Finals|Semi-Finals|Third Place Match|Final)\\b')",
              "KO = re.compile(r'^(Quarter-?finals|Semi-?finals|Third Place Match|Final)\\b')")
s = s.replace("        c = calc.get(r['team'])", "        c = calc.get(r['team']) or calc.get(r['team'].lower())")
s = s.replace("            c = calc.setdefault(t,", "            c = calc.setdefault(t.lower(),")
open(p, 'w').write(s)
print('ok')
