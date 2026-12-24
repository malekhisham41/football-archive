p = 'scripts/parse_es06.py'
s = open(p).read()
old = """        hh = NAMES.get(h.strip(), h.strip()); aa = NAMES.get(a.strip(), a.strip())
        hh = T2.get(k(hh), hh); aa = T2.get(k(aa), aa)"""
new = """        hh = NAMES.get(h.strip(), h.strip()); aa = NAMES.get(a.strip(), a.strip())

        def canon(nm):
            if nm in table_names:
                return nm
            kk = k(nm)
            if kk in T2:
                return T2[kk]
            cands = [t for t in table_names if k(t)[:6] == kk[:6] or k(t).startswith(kk) or kk.startswith(k(t))]
            return cands[0] if len(cands) == 1 else nm

        hh = canon(hh); aa = canon(aa)"""
assert old in s
s = s.replace(old, new, 1)
s = s.replace("""T2 = {}""", """T2 = {}
table_names = {row['team'] for row in table}""", 1)
open(p, 'w').write(s)
print('patched')
