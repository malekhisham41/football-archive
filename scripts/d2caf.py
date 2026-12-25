import re, json, os, sys, difflib

CODE = re.compile(r'^[A-Z][A-Za-z]{2}$')
HEAD = re.compile(r'^(Preliminary Round|First Round|Second Round|Third Round|Intermediate Round|'
                  r'Quarter-?[Ff]inals|Semi-?[Ff]inals|Final|Group [A-D])\s*(?:\((.*)\))?\s*$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')
TBL = re.compile(r'^\s*(\d)\.\s*(.+?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)')
MONTHS = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']


def clean_score(s):
    """'2-6h' -> ('2-6', noteletter) ; '*4-4' -> ('4-4', 'ag')"""
    note = ''
    if s.startswith('*'):
        note = 'ag'
        s = s[1:]
    m = re.match(r'^(\d+-\d+)([a-z*]*)$', s)
    if not m:
        return s, note
    sc, suf = m.group(1), m.group(2)
    if 'p' in suf:
        note = 'p'
    return sc, note


def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 3:
        return None
    h = hc = a = ac = None
    rest = []
    # name  code  name  code  rest...
    if len(f) >= 5 and CODE.match(f[1]) and CODE.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE.match(f[0][-3:]) and len(f) >= 4 and CODE.match(f[2]):
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    elif len(f) >= 4 and CODE.match(f[1]) and CODE.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    elif len(f) >= 4 and CODE.match(f[0][-3:]) and CODE.match(f[1]):
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    else:
        return None
    joined = ' '.join(rest)
    if re.search(r'\bbye\b', joined, re.I):
        return dict(h=h, hc=hc, a='', ac='', l1='', l2='', agg='bye', note='bye', sc1='', sc2='')
    scs = re.findall(r'\*?\d+-\d+[a-z*]*|\bw/o\b', joined)
    if not scs:
        return None
    agg = ''
    if len(scs) == 1:
        l1, n1 = clean_score(scs[0]) if scs[0] != 'w/o' else ('w/o', '')
        l2 = ''
    elif len(scs) == 2:
        l1, n1 = clean_score(scs[0]) if scs[0] != 'w/o' else ('w/o', '')
        l2, _ = clean_score(scs[1]) if scs[1] != 'w/o' else ('w/o', '')
    else:
        l1, n1 = clean_score(scs[0]) if scs[0] != 'w/o' else ('w/o', '')
        l2, _ = clean_score(scs[1]) if scs[1] != 'w/o' else ('w/o', '')
        agg, n2 = clean_score(scs[2]) if scs[2] != 'w/o' else ('w/o', '')
        if n2:
            n1 = n2
    note = {'p': 'won on penalties', 'ag': 'won on away goals'}.get(n1, '')
    if 'w/o' in joined:
        note = 'walkover'
    return dict(h=h, hc=hc, a=a, ac=ac, l1=l1, l2=l2, agg=agg, note=note, sc1='', sc2='')


def agg_from(ties):
    """recompute aggregates from the legs; return list of (tie, computed) mismatches"""
    bad = []
    for t in ties:
        if t['agg'] in ('bye', '') or not t['l1'] or not t['l2']:
            continue
        try:
            a = [int(x) for x in t['l1'].split('-')]
            b = [int(x) for x in t['l2'].split('-')]
        except ValueError:
            continue
        comp = f"{a[0] + b[0]}-{a[1] + b[1]}"
        src = re.sub(r'[a-z*]', '', t['agg']).strip()
        if 'p' in t['agg']:
            continue
        if comp != src:
            bad.append((t['h'], t['a'], src, comp))
    return bad


def parse(path, year):
    lines = open(path, encoding='utf-8').read().split('\n')
    hs = re.compile(r"^\s*Champions'? League (\d{4})(?:/\d{2,4})?\s*$")
    es = re.compile(r"^\s*Confederation Cup (\d{4})(?:/\d{2,4})?\s*$")
    start = next(k for k, l in enumerate(lines) if hs.match(l))
    end = next((k for k, l in enumerate(lines) if k > start and es.match(l)), len(lines))
    seg = lines[start:end]
    rounds, groups = [], []
    cur = None          # current knockout round dict
    curg = None         # current group dict
    i = 0
    pending_meta = ''
    while i < len(seg):
        t = seg[i].strip()
        if not t:
            i += 1
            continue
        m = HEAD.match(t)
        if m:
            name = m.group(1).replace('Quarterfinals', 'Quarter-Finals').replace('Quarterfinals', 'Quarter-Finals')
            meta = (m.group(2) or '').strip()
            if name.startswith('Group '):
                curg = dict(name=name.split()[1], table=[], matches=[], raw=[], meta=meta)
                groups.append(curg)
                cur = None
            else:
                if name in ('Semifinals', 'Semi-Finals'):
                    name = 'Semifinals'
                cur = dict(name=name, meta=meta, ties=[])
                rounds.append(cur)
                curg = None
            i += 1
            continue
        if t.startswith('(') and t.endswith(')') and cur and not cur['meta']:
            cur['meta'] = t[1:-1].strip()
            i += 1
            continue
        if curg is not None:
            mt = TBL.match(seg[i])
            if mt:
                curg['table'].append(dict(pos=int(mt.group(1)), team=mt.group(2).strip(), p=int(mt.group(3)),
                                          w=int(mt.group(4)), d=int(mt.group(5)), l=int(mt.group(6)),
                                          gf=int(mt.group(7)), ga=int(mt.group(8)), pts=int(mt.group(9))))
                i += 1
                continue
            ma = re.match(r'^([A-Z][a-z]{2}) ([ \d]\d): (.+?)\s+awd \[awarded (\d+)-(\d+)\]\s*$', t)
            if ma:
                mon, day, mid, hs, as_ = ma.groups()
                curg['raw'].append((f"{int(day)} {mon}", mid.strip(), int(hs), int(as_)))
                i += 1
                continue
            mm = re.match(r'^([A-Z][a-z]{2}) ([ \d]\d): (.+?)\s+(\d+)-(\d+)[a-z*]*\s*$', t)
            if mm:
                mon, day, mid, hs, as_ = mm.groups()
                curg['raw'].append((f"{int(day)} {mon}", mid.strip(), int(hs), int(as_)))
                i += 1
                continue
            i += 1
            continue
        if cur is not None:
            if cur['name'] == 'Final' and not cur.get('venue') and ',' in t and not SCORE.search(t) and len(t) < 140:
                cur['venue'] = t.strip()
                i += 1
                continue
            tie = parse_tie(t)
            if tie:
                cur['ties'].append(tie)
                i += 1
                continue
            if not cur['meta'] and len(t) < 80 and not re.search(r'\d', t):
                cur['meta'] = t
            i += 1
            continue
        i += 1
    # resolve group match home/away using the table's names
    for g in groups:
        tnames = [x['team'] for x in g['table']]

        def cands(tok):
            tok = tok.strip().strip('-').strip()
            if not tok:
                return []
            c = [t for t in tnames if tok.lower() == t.lower()]
            if not c:
                c = [t for t in tnames if tok.lower() in t.lower()]
            if not c:
                base = re.sub(r'\s*\(.*\)\s*$', '', tok).strip().lower()
                c = [t for t in tnames if base and base in t.lower()]
            if not c:
                low = {t.lower(): t for t in tnames}
                cm = difflib.get_close_matches(tok.lower(), list(low), n=1, cutoff=0.8)
                if cm:
                    c = [low[cm[0]]]
            return c

        out = []
        for date, mid, hs, as_ in g['raw']:
            h = a = None
            for k in range(1, len(mid) - 1):
                if mid[k] != '-':
                    continue
                left, right = mid[:k].strip(), mid[k + 1:].strip()
                cl, cr = cands(left), cands(right)
                if len(cl) == 1 and len(cr) == 1 and cl[0] != cr[0]:
                    h, a = cl[0], cr[0]
                    break
            if h is None:
                out.append(dict(date=date, h=mid, a='', hs=hs, as_=as_, unresolved=True))
            else:
                out.append(dict(date=date, h=h, a=a, hs=hs, as_=as_))
        g['matches'] = out
        del g['raw']
    return dict(rounds=rounds, groups=groups)


def check_group(g):
    bad = []
    for t in g['table']:
        p = w = d = l = gf = ga = pts = 0
        for m in g['matches']:
            if m.get('unresolved'):
                continue
            if t['team'] == m['h']:
                gf += m['hs']; ga += m['as_']
                if m['hs'] > m['as_']: w += 1; pts += 3
                elif m['hs'] == m['as_']: d += 1; pts += 1
                else: l += 1
                p += 1
            elif t['team'] == m['a']:
                gf += m['as_']; ga += m['hs']
                if m['as_'] > m['hs']: w += 1; pts += 3
                elif m['hs'] == m['as_']: d += 1; pts += 1
                else: l += 1
                p += 1
        got = dict(p=p, w=w, d=d, l=l, gf=gf, ga=ga, pts=pts)
        for k, v in got.items():
            if t[k] != v:
                bad.append((t['team'], k, t[k], v))
    return bad


if __name__ == '__main__':
    y = sys.argv[1]
    p = '/workspace/src/dl_afcup%s.txt' % y
    d = parse(p, int(y))
    out = '/workspace/site/data/cafcl%s.json' % y
    json.dump(d, open(out, 'w'), ensure_ascii=False, indent=1)
    print(y, 'rounds:', [(r['name'], len(r['ties'])) for r in d['rounds']])
    print('groups:', [(g['name'], len(g['matches']), len(g['table'])) for g in d['groups']])
    for r in d['rounds']:
        b = agg_from(r['ties'])
        if b:
            print('AGG MISMATCH', r['name'], b[:3])
    for g in d['groups']:
        bad = check_group(g)
        if bad:
            print('GROUP MISMATCH', g['name'], bad[:4])
