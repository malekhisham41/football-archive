import re, json
lines = open('/workspace/src/afcup04.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith("Champions' Cup 2004"))
end = next(k for k, l in enumerate(lines) if k > start and l.strip().startswith("Confederation Cup 2004"))
seg = lines[start:end]
CODE = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')
def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 5: return None
    if CODE.match(f[1]) and CODE.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE.match(f[1]) and not CODE.match(f[3]) and CODE.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    else:
        return None
    sc = SCORE.findall(' '.join(rest))
    if len(sc) < 3: return None
    return h, hc, a, ac, sc[0], sc[1], sc[2]
RND = re.compile(r'^(Preliminary Round|First Round|Second Round|Semifinals|Final)\s*(?:\((.*)\))?\s*$')
GRP = re.compile(r'^Group ([AB])$')
GM = re.compile(r'^([A-Z][a-z]{2})\s+(\d{1,2}):\s*(.+?)\s*-\s*(.+?)\s+(\d+)-(\d+)(?:\s+\(in (.+?)\))?\s*$')
TBL = re.compile(r'^\s*(\d)\.\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*$')
qual, groups, semis, final, cur, i = [], [], [], [], None, 0
def sc_line(j):
    if j < len(seg) and seg[j].strip().startswith('['):
        txt = seg[j].strip()
        k = j + 1
        while k < len(seg) and seg[k].startswith(' ') and not seg[k].strip().startswith('[') and seg[k].strip():
            txt += ' ' + seg[k].strip(); k += 1
        return txt.strip('[]').strip(), k
    return '', j
while i < len(seg):
    t = seg[i].strip()
    m = RND.match(t)
    if m and not t.startswith('('):
        name = m.group(1)
        cur = {'name': name, 'meta': t, 'ties': [], 'matches': []}
        if name in ('Semifinals',): semis.append(cur)
        elif name == 'Final': final.append(cur)
        else: qual.append(cur)
        i += 1; continue
    g = GRP.match(t)
    if g:
        cur = {'name': g.group(1), 'matches': [], 'table': []}
        groups.append(cur); i += 1; continue
    if cur is not None and 'ties' in cur and cur['name'] in ('Preliminary Round', 'First Round', 'Second Round', 'Semifinals', 'Final'):
        tie = parse_tie(t)
        if tie:
            h, hc, a, ac, l1, l2, agg = tie
            sc1, j = sc_line(i + 1)
            sc2, j2 = sc_line(j)
            cur['ties'].append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2, 'agg': agg,
                                'sc1': sc1, 'sc2': sc2, 'note': ''})
            i = j2 if j2 > j else j
            continue
    if cur is not None and 'table' in cur:
        gm = GM.match(t)
        if gm:
            d, h, a, hg, ag = gm.group(1) + ' ' + gm.group(2), gm.group(3), gm.group(4), gm.group(5), gm.group(6)
            ven = (gm.group(7) or '').strip()
            s, j = sc_line(i + 1)
            cur['matches'].append({'date': d, 'h': h, 'a': a, 'hg': int(hg), 'ag': int(ag), 'sc': s, 'venue': ven})
            i = j; continue
        tb = TBL.match(seg[i])
        if tb:
            cur['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                                 'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                                 'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
            i += 1; continue
    i += 1
out = {'qual': qual, 'groups': groups, 'semis': semis[0]['ties'] if semis else [], 'final': final[0]['ties'] if final else []}
json.dump(out, open('/workspace/site/data/cafcl2004.json', 'w'), indent=1)
print('qual:', [(r['name'], len(r['ties'])) for r in qual])
print('groups:', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('semis:', out['semis'] and len(out['semis']), 'final:', out['final'])
def key(n):
    return re.sub(r'[^a-z]', '', n.split('(')[0].lower())[:6]
for g in groups:
    calc = {}
    for m in g['matches']:
        for t in (m['h'], m['a']):
            calc.setdefault(key(t), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[key(m['h'])], calc[key(m['a'])]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hg']; hh['ga'] += m['ag']; aa['gf'] += m['ag']; aa['ga'] += m['hg']
        if m['hg'] > m['ag']: hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hg'] < m['ag']: aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else: hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
    print(' Group', g['name'], len(g['matches']), 'matches')
    for r in g['table']:
        c = calc.get(key(r['team']))
        ok = c and all(c[k] == r[k] for k in ('p','w','d','l','gf','ga','pts'))
        print('   ', r['pos'], r['team'], r['pts'], 'OK' if ok else f'MISMATCH {c}')
    for k2, c in calc.items():
        if not any(key(r['team']) == k2 for r in g['table']):
            print('    team missing from table:', k2, c)
