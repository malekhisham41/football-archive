p = 'scripts/parse_cl06.py'
s = open(p).read()

old = """    mm = MATCH.match(t)
    if mm:
        d, h, hht, hs, a, aht, as_ = mm.group(1) + ' ' + mm.group(2), mm.group(3), mm.group(4), mm.group(5), mm.group(6), mm.group(7), mm.group(8)
        cur['matches'].append({'d': d, 'h': h.strip(), 'hht': hht or None, 'hs': int(hs),
                               'a': a.strip(), 'aht': aht or None, 'as_': int(as_), 'sc': ''})
        continue"""
new = """    if re.match(r'^[A-Z][a-z]{2}\\s+\\d+:', t):
        f = re.split(r'\\s{2,}', t)
        if len(f) >= 4:
            dm = re.match(r'^([A-Z][a-z]{2})\\s+(\\d+):\\s*(.+)$', f[0])
            s1 = re.match(r'^\\((\\d)\\)\\s*(\\d+)$', f[1])
            s2 = re.match(r'^\\((\\d)\\)\\s*(\\d+)$', f[-1])
            if dm and s1 and s2:
                cur['matches'].append({'d': dm.group(1) + ' ' + dm.group(2), 'h': dm.group(3).strip(),
                                       'hht': s1.group(1), 'hs': int(s1.group(2)),
                                       'a': f[2].strip(), 'aht': s2.group(1), 'as_': int(s2.group(2)), 'sc': ''})
                continue"""
assert old in s
s = s.replace(old, new, 1)

old2 = """out = {'g1': groups, 'g2': [], 'qf': qf, 'sf': sf, 'final': final, 'qual': []}"""
new2 = """ALIAS = {'SL Benfica': 'SL Benfica (Lisboa)', 'Rosenborg BK': 'Rosenborg BK (Trondheim)',
         'Olympiakos (Piraeus)': 'Olympiakos (Piraeus)', 'Schalke': 'Schalke 04'}
for g in groups:
    for m in g['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
if final:
    final['date'] = 'May 17 2006'
    final['venue'] = 'Stade de France, Saint-Denis'
out = {'g1': groups, 'g2': [], 'qf': qf, 'sf': sf, 'final': final, 'qual': []}"""
assert old2 in s
s = s.replace(old2, new2, 1)
open(p, 'w').write(s)
print('patched')
