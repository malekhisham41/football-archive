p = 'scripts/parse_caf06b.py'
s = open(p).read()

old = """            body = gm.group(3)
            teams = [r['team'] for r in cur_group['table']]
            hh = aa = None
            for k2, ch in enumerate(body):
                if ch != '-':
                    continue
                left, right = body[:k2].strip(), body[k2 + 1:].strip()
                if left and right:
                    hh, aa = left, right
                    break
            if hh:
                cur_group['matches'].append({'date': gm.group(1) + ' ' + gm.group(2), 'h': hh, 'a': aa,
                                             'hg': int(gm.group(4)), 'ag': int(gm.group(5)), 'sc': ''})
                i += 1
                continue"""
new = """            body = gm.group(3)
            cur_group['matches'].append({'date': gm.group(1) + ' ' + gm.group(2), 'raw': body,
                                         'h': '', 'a': '', 'hg': int(gm.group(4)), 'ag': int(gm.group(5)), 'sc': ''})
            i += 1
            continue"""
assert old in s
s = s.replace(old, new, 1)

old2 = """ALIAS = {'CS Sfax': 'CS Sfaxien', 'Enyimba': 'Enyimba (Aba)', 'Asante Kotoko': 'Asante Kotoko (Kumasi)',
         'JS Kabylie': 'JS Kabylie (Tizi Ouzou)'}
for g in groups:
    for m in g['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
    tn = [r['team'] for r in g['table']]
    for m in g['matches']:
        for k2 in ('h', 'a'):
            hit = next((t2 for t2 in tn if norm(t2) == norm(m[k2]) or norm(t2).startswith(norm(m[k2])[:6])), None)
            if hit:
                m[k2] = hit"""
new2 = """for g in groups:
    tn = [r['team'] for r in g['table']]
    keys = {norm(t2): t2 for t2 in tn}
    for m in g['matches']:
        body = m.get('raw', '')
        best = None
        for k2, ch in enumerate(body):
            if ch != '-':
                continue
            left, right = body[:k2].strip(), body[k2 + 1:].strip()
            if not left or not right:
                continue
            lk, rk = norm(left), norm(right)
            if lk in keys and rk in keys:
                best = (keys[lk], keys[rk])
                break
        if best:
            m['h'], m['a'] = best
        else:
            m['h'], m['a'] = body, '?'"""
assert old2 in s
s = s.replace(old2, new2, 1)
open(p, 'w').write(s)
print('patched')
