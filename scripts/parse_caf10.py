import re, json, unicodedata

lines = open('/workspace/src/afcup2010.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith("Champions' League 2010"))
end = next(k for k, l in enumerate(lines) if k > start and l.strip().startswith('Confederation Cup 2010'))
seg = lines[start:end]

CODE = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')


def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 5:
        return None
    if CODE.match(f[1]) and CODE.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE.match(f[0][-3:]) and CODE.match(f[2]):
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    elif CODE.match(f[1]) and CODE.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    else:
        return None
    sc = SCORE.findall(' '.join(rest))
    if len(sc) < 2:
        return None
    while len(sc) < 3:
        sc.append('')
    return h, hc, a, ac, sc[0], sc[1], sc[2]


def sc_line(j):
    if j < len(seg) and seg[j].strip().startswith('['):
        txt = seg[j].strip()
        k = j + 1
        while (k < len(seg) and seg[k].startswith(' ') and seg[k].strip()
               and not seg[k].strip().startswith('[') and len(re.findall(r'\d+-\d+', seg[k])) < 2):
            txt += ' ' + seg[k].strip(); k += 1
        return txt.strip('[]').strip(), k
    return '', j


RND = re.compile(r'^(Preliminary Round|1/16 Finals|1/8 Finals|Quarter-Finals|Semifinals|Semi-Finals|Final)\s*(?:\((.*)\))?\s*$')
GRP = re.compile(r'^Group ([A-D])$')
TBL = re.compile(r'^\s*(\d)\.\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)[a-z*]?\s*$')

qual, groups, semis, final = [], [], [], []
cur, cur_group = None, None
i = 0
while i < len(seg):
    t = seg[i].strip()
    m = RND.match(t)
    if m:
        name = m.group(1)
        cur = {'name': name, 'meta': (m.group(2) or '').strip(), 'ties': []}
        if name in ('Semifinals', 'Semi-Finals'):
            semis.append(cur)
        elif name == 'Final':
            final.append(cur)
        else:
            qual.append(cur)
        cur_group = None
        i += 1
        continue
    g = GRP.match(t)
    if g:
        cur_group = {'name': g.group(1), 'matches': [], 'table': []}
        groups.append(cur_group); cur = None
        i += 1
        continue
    if cur_group is not None:
        gm = re.match(r'^([A-Z][a-z]{2})\s+(\d{1,2}):\s*(.+?)\s+(\d+)-(\d+)[a-z*]?\s*$', t)
        if gm:
            body = gm.group(3)
            cur_group['matches'].append({'date': gm.group(1) + ' ' + gm.group(2), 'raw': body,
                                         'h': '', 'a': '', 'hg': int(gm.group(4)), 'ag': int(gm.group(5)), 'sc': ''})
            i += 1
            continue
        tb = TBL.match(seg[i])
        if tb:
            cur_group['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                                       'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                                       'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
            i += 1
            continue
    if cur is not None and ' w/o' in t and re.search(r'\bw/o\b', t):
        f = re.split(r'\s{2,}', t.strip())
        if len(f) >= 4:
            cur['ties'].append({'h': f[0], 'hc': f[1], 'a': f[2], 'ac': f[3], 'l1': '', 'l2': '',
                                'agg': 'walkover', 'sc1': '', 'sc2': '',
                                'note': 'the source records this tie as a walkover; its footnote says Al-Tahrir withdrew before the first leg'})
            i += 1
            continue
    if cur is not None:
        tie = parse_tie(t)
        if tie:
            h, hc, a, ac, l1, l2, agg = tie
            s1, j = sc_line(i + 1)
            s2, j2 = sc_line(j)
            cur['ties'].append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2, 'agg': agg,
                                'sc1': s1, 'sc2': s2, 'note': ''})
            i = j2 if j2 > j else j
            continue
    i += 1


ALIAS = {'dynamo': 'Dynamos (Harare)'}


def norm(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z]', '', n.split('(')[0].lower())


# resolve match team names against the group tables (table comes after the matches in the source)
for g in groups:
    tn = [r['team'] for r in g['table']]
    keys = {norm(t2): t2 for t2 in tn}
    for short, full in ALIAS.items():
        if full in tn:
            keys[short] = full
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
            m['h'], m['a'] = body, '?'

out = {'qual': qual, 'groups': groups, 'semis': semis[0]['ties'] if semis else [], 'final': final[0]['ties'] if final else []}
json.dump(out, open('/workspace/site/data/cafcl2010.json', 'w'), indent=1, ensure_ascii=False)
print('qual:', [(r['name'], len(r['ties'])) for r in qual])
print('groups:', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('semis:', len(out['semis']), 'final:', out['final'])
for g in groups:
    calc = {}
    for m in g['matches']:
        for t, gf, ga in ((m['h'], m['hg'], m['ag']), (m['a'], m['ag'], m['hg'])):
            c = calc.setdefault(norm(t), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
    for r in g['table']:
        c = calc.get(norm(r['team']))
        ok = c and all(c[k] == r[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts'))
        if not ok:
            print('  MISMATCH', g['name'], r['team'], r, c)
