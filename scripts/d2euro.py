"""European competitions (Champions League, Europa League) parser for 2010/11 - 2019/20."""
import re
from d2parse import rd

RND_NAMES = (r'(Preliminary Round|Qualifying Phase \d|First Qualifying Phase|Second Qualifying Phase|'
             r'Third Qualifying Phase|Play-?off Round|First Round|Second Round|Third Round|'
             r'Intermediate Round|1/16 Finals|1/8 Finals|1/4 Finals|Quarter-Finals|Semi-Finals|'
             r'Round of 32|Round of 16|Final)')
RND = re.compile(r'^' + RND_NAMES + r'\s*(?:\((.*)\))?\s*$')
CODE3 = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')


def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 5:
        return None
    if CODE3.match(f[1]) and len(f) > 3 and CODE3.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE3.match(f[1]) and len(f) > 2 and CODE3.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    elif CODE3.match(f[0][-3:]):
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    else:
        return None
    sc = SCORE.findall(' '.join(rest))
    if len(sc) == 2:
        return h, hc, a, ac, sc[0], '', sc[1]
    if len(sc) < 3:
        return None
    return h, hc, a, ac, sc[0], sc[1], sc[2]


def ec_parse(name, start_re, stop_re, aliases=None):
    L = rd(name)
    start = next(k for k, l in enumerate(L) if re.match(start_re, l.strip()))
    stop = next((k for k, l in enumerate(L) if k > start and re.match(stop_re, l.strip())), len(L))
    seg = L[start:stop]
    rounds, groups, cur = [], [], None
    i = 0
    while i < len(seg):
        t = seg[i].strip()
        m = RND.match(t)
        if m and m.group(1) != 'Final':
            cur = {'name': m.group(1), 'meta': (m.group(2) or '').strip(), 'ties': []}
            rounds.append(cur)
            i += 1
            continue
        gm = re.match(r'^Group ([A-L])$', t)
        if gm:
            groups.append({'name': 'Group ' + gm.group(1), 'matches': [], 'table': []})
            cur = None
            i += 1
            continue
        if groups and cur is None:
            mm = re.match(r'^(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)(?:\s+\[.*\])?\s*(?:[A-Za-z].*)?$', t)
            if mm:
                groups[-1]['table'].append({'team': mm.group(1).strip(), 'p': int(mm.group(2)),
                                            'w': int(mm.group(3)), 'd': int(mm.group(4)),
                                            'l': int(mm.group(5)), 'gf': int(mm.group(6)),
                                            'ga': int(mm.group(7)), 'pts': int(mm.group(8))})
                i += 1
                continue
            mg = re.match(r'^([A-Z][a-z]{2}\s+\d{1,2}):\s*(\S.*?)\s+\((\d)\)\s+(\d+)\s+(\S.*?)\s+\((\d)\)\s+(\d+)[a-z*]?\s*$', t)
            if mg:
                groups[-1]['matches'].append({'date': mg.group(1).strip(), 'h': mg.group(2).strip(),
                                              'hs': int(mg.group(4)), 'a': mg.group(5).strip(),
                                              'as_': int(mg.group(7))})
                i += 1
                continue
        if cur is not None and len(re.findall(r'\d+-\d+', t)) >= 2:
            tie = parse_tie(t)
            if tie:
                h, hc, a, ac, l1, l2, agg = tie
                note = ''
                if 'aet' in t:
                    note = 'after extra time'
                if agg.endswith('x'):
                    note = (note + '; ' if note else '') + 'decided on the away goals rule'
                sc, j = [], i + 1
                while j < len(seg) and len(sc) < 2 and seg[j].strip().startswith('['):
                    sc.append(seg[j].strip())
                    j += 1
                if not l2:
                    note = (note + '; ' if note else '') + 'the source prints only two columns for this tie'
                cur['ties'].append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2,
                                    'agg': agg.strip('*'), 'note': note,
                                    'sc1': ' '.join(sc[:1]), 'sc2': ' '.join(sc[1:2])})
                i = j
                continue
        i += 1
    aliases = aliases or {}
    for g in groups:
        for m in g['matches']:
            m['h'] = aliases.get(m['h'], m['h'])
            m['a'] = aliases.get(m['a'], m['a'])
    return {'rounds': rounds, 'groups': groups}


def check_groups(groups):
    bad = []
    for g in groups:
        calc = {}
        for m in g['matches']:
            for team, gf, ga in ((m['h'], m['hs'], m['as_']), (m['a'], m['as_'], m['hs'])):
                c = calc.setdefault(team, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
                c['p'] += 1
                c['gf'] += gf
                c['ga'] += ga
                if gf > ga:
                    c['w'] += 1
                    c['pts'] += 3
                elif gf == ga:
                    c['d'] += 1
                    c['pts'] += 1
                else:
                    c['l'] += 1
        for row in g['table']:
            c = calc.get(row['team'])
            if not c:
                bad.append((g['name'], row['team'], 'no matches'))
                continue
            diff = {k: (c[k], row[k]) for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts') if c[k] != row[k]}
            if diff:
                bad.append((g['name'], row['team'], diff))
    return bad
