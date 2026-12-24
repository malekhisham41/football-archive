p = 'scripts/parse_cl06.py'
s = open(p).read()
start = s.index("    if re.match(r'^[A-Z][a-z]{2}\\s+\\d+:', t):")
end = s.index("    tb = TBL.match(ln)")
new = """    if re.match(r'^[A-Z][a-z]{2}\\s+\\d+:', t):
        t = re.sub(r'^([A-Z][a-z]{2})\\s+(\\d+):', r'\\1 \\2:', t)
        m2 = re.search(r'\\((\\d)\\)\\s+(\\d+)\\s*$', t)
        if m2:
            t1 = t[:m2.start()].rstrip()
            m1 = re.search(r'\\((\\d)\\)\\s+(\\d+)\\s+(\\S.*)$', t1)
            if m1:
                dm = re.match(r'^([A-Z][a-z]{2})\\s+(\\d+):\\s*(.+)$', t1[:m1.start()].strip())
                if dm:
                    cur['matches'].append({'d': dm.group(1) + ' ' + dm.group(2), 'h': dm.group(3).strip(),
                                           'hht': m1.group(1), 'hs': int(m1.group(2)),
                                           'a': m1.group(3).strip(), 'aht': m2.group(1),
                                           'as_': int(m2.group(2)), 'sc': ''})
                    continue
"""
s = s[:start] + new + s[end:]
open(p, 'w').write(s)
print('patched')
