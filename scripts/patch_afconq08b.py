p = 'scripts/parse_afconq08.py'
s = open(p).read()
s = s.replace("TBL = re.compile(r'^\\s*(\\d)\\.(.+?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)-\\s*(\\d+)\\s+(\\d+)\\s*$')",
              "TBL = re.compile(r'^\\s*(\\d)\\.(.+?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)-\\s*(\\d+)\\s+(\\d+)\\s*(?:\\[.*\\])?\\s*$')")
old = """            else:
                hit = next((v for kk, v in keys.items() if kk.startswith(norm(m[k])[:6])), None)
                if hit:
                    m[k] = hit"""
new = """            else:
                hit = ALIAS.get(norm(m[k]))
                if hit:
                    m[k] = hit"""
assert old in s
s = s.replace(old, new, 1)
s = s.replace("def norm(n):", "ALIAS = {'eqguinea': 'Eq. Guinea', 'ivorycoast': 'IVORY COAST'}\n\n\ndef norm(n):")
open(p, 'w').write(s)
print('ok')
