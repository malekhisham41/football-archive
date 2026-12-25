"""Shared parsers for the 2010/11 - 2019/20 decade (RSSSF sources).

Every parser returns plain dicts/lists that the builders in build.py consume.
Nothing here writes HTML.
"""
import json, os, re, unicodedata

SRC = '/workspace/src'
DATA = '/workspace/site/data'

MON = r'(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)'
DATE_RE = re.compile(r'^' + MON)


def read(name, enc='latin-1'):
    p = os.path.join(SRC, name)
    return open(p, encoding=enc, errors='replace').read().split('\n')


def rd(name):
    if not name.endswith('.txt'):
        name += '.txt'
    return read('dl_' + name)


def norm(s):
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if not unicodedata.combining(c))
    s = s.replace('&', ' and ').lower()
    return re.sub(r'[^a-z0-9 ]', ' ', s).strip()


def save(obj, name):
    p = os.path.join(DATA, name)
    json.dump(obj, open(p, 'w'), indent=1)
    return p


# ---------------------------------------------------------------- tables
ROW = re.compile(r'^\s*(\d{1,2})\.\s*(.+?)\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d{1,2})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$')


def parse_table(lines, start):
    """Read a 'Final Table:' block beginning at or after index `start`."""
    out = []
    i = start
    while i < len(lines) and not (lines[i].strip().startswith('Final Table') or lines[i].strip().startswith('Table at abandonment')):
        i += 1
    i += 1
    while i < len(lines):
        t = lines[i].rstrip()
        if not t.strip():
            if out:
                break
            i += 1
            continue
        if t.strip().startswith('----'):
            i += 1
            continue
        m = ROW.match(t)
        if not m:
            if out:
                break
            i += 1
            continue
        pos, team, p, w, d, l, gf, ga, pts, note = m.groups()
        out.append({'pos': int(pos), 'team': team.strip(), 'p': int(p), 'w': int(w), 'd': int(d),
                    'l': int(l), 'gf': int(gf), 'ga': int(ga), 'pts': int(pts),
                    'note': re.sub(r'\[.*?\]', '', note).strip()})
        i += 1
    return out, i


def check_table(rows, results, label):
    """Recompute a league table from results and compare with the source table."""
    calc = {}
    for h, a, hs, as_ in results:
        for t, gf, ga in ((h, hs, as_), (a, as_, hs)):
            c = calc.setdefault(t, dict(p=0, w=0, d=0, l=0, gf=0, ga=0, pts=0))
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
    bad = []
    for r in rows:
        c = calc.get(r['team'])
        if not c:
            bad.append((r['team'], 'no results'))
            continue
        diff = {k: (c[k], r[k]) for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts') if c[k] != r[k]}
        if diff:
            bad.append((r['team'], diff))
    return calc, bad


# ---------------------------------------------------------------- Premier League
MATCH = re.compile(r'^(\S.{0,30}?)\s{2,}(\d+)-(\d+)\s+(\S.*?)\s*$')
MATCH2 = re.compile(r'^(\S[^0-9]{2,32}?)\s+(\d+)-(\d+)\s+(\S.*?)\s*$')
CROSS = re.compile(r'^(\S.*?)\s+((?:\d+-\d+\s+){18}\d+-\d+)\s*$')


def pl_parse(name, team_map=None):
    L = rd(name)
    table, _ = parse_table(L, 0)
    rounds, grid, teams = [], None, None
    # cross-table?
    xi = next((k for k, l in enumerate(L) if l.strip().startswith('Cross-Table')), None)
    if xi is not None:
        teams, rowscores = [], []
        for l in L[xi + 1:]:
            if not l.strip():
                if teams:
                    break
                continue
            m = CROSS.match(l.rstrip())
            if not m:
                if teams:
                    break
                continue
            teams.append(m.group(1).strip())
            rowscores.append([tuple(int(x) for x in s.split('-')) for s in m.group(2).split()])
        grid = {'teams': teams, 'rows': rowscores}
        tnames = [t['team'] for t in table]
        fixed = []
        for nm in teams:
            if nm in tnames:
                fixed.append(nm)
                continue
            cand = [t for t in tnames if norm(nm) and norm(nm) in norm(t)]
            fixed.append(sorted(cand, key=len)[0] if cand else nm)
        grid['teams'] = fixed
    # round blocks (may be partial)
    RND = re.compile(r'^Round (\d+)\s*$')
    cur, date, last = None, '', None
    started = False
    for ln in L:
        t = ln.strip()
        m = RND.match(t)
        if m:
            cur = {'round': int(m.group(1)), 'dates': [], 'matches': []}
            rounds.append(cur)
            date, last, started = '', None, True
            continue
        if not started:
            continue
        if t in ('Cup Tournaments', 'Final Table:', 'Cross-Table:') or t.startswith('Cross-Table'):
            break
        if not t:
            continue
        if t.startswith('[') and t.endswith(']'):
            txt = t.strip('[]').strip()
            if DATE_RE.match(txt):
                date = txt
                cur['dates'].append(txt)
            elif last is not None:
                last['sc'] = (last['sc'] + ' ' + txt).strip()
            continue
        mm = MATCH.match(ln.rstrip()) or MATCH2.match(ln.rstrip())
        if mm and not ln.startswith(' '):
            h, hs, as_, a = mm.groups()
            last = {'h': h.strip(), 'a': a.strip(), 'hs': int(hs), 'as': int(as_),
                    'date': date, 'sc': '', 'scorers': ''}
            cur['matches'].append(last)
            continue
        if last is not None and t.startswith('['):
            last['sc'] = (last['sc'] + ' ' + t.strip('[]').strip()).strip()
    for r in rounds:
        for m in r['matches']:
            m['scorers'] = m['sc']
    if team_map:
        for r in rounds:
            for m in r['matches']:
                m['h'] = team_map.get(m['h'], m['h'])
                m['a'] = team_map.get(m['a'], m['a'])
    return {'table': table, 'rounds': rounds, 'grid': grid}


def pl_results_from_grid(grid):
    out = []
    teams = grid['teams']
    for i, row in enumerate(grid['rows']):
        j = 0
        for k, (hs, as_) in enumerate(row):
            # columns run in the same order as teams, skipping the row's own team
            col = k if k < i else k + 1
            out.append((teams[i], teams[col], hs, as_))
    return out


def pl_results_from_rounds(rounds):
    return [(m['h'], m['a'], m['hs'], m['as']) for r in rounds for m in r['matches']]


# ---------------------------------------------------------------- La Liga
def es_parse(name, overrides=None):
    L = rd(name, ) if False else read(name if name.endswith('.txt') else 'dl_' + name + '.txt', 'utf-8')
    table, i = parse_table(L, 0)
    names = [t['team'] for t in table]
    overrides = overrides or {}

    def resolve(short):
        if short in overrides:
            return overrides[short]
        if short in names:
            return short
        cand = [n for n in names if norm(short) and norm(short) in norm(n)]
        if cand:
            return sorted(cand, key=lambda n: (len(norm(n).split()), len(n)))[0]
        fw = norm(short).split()[0] if norm(short) else ''
        cand = [n for n in names if fw and fw in norm(n).split()]
        if len(cand) == 1:
            return cand[0]
        return short
    rounds = []
    cur, date, last = None, '', None
    for ln in L:
        t = ln.strip()
        m = re.match(r'^Round (\d+)\s*$', t)
        if m:
            cur = {'round': int(m.group(1)), 'dates': [], 'matches': []}
            rounds.append(cur)
            date, last = '', None
            continue
        if cur is None:
            continue
        if t in ('Topscorers', 'Copa del Rey') or t.startswith('Topscorers'):
            break
        if not t:
            continue
        if t.startswith('[') and t.endswith(']'):
            txt = t.strip('[]').strip()
            if DATE_RE.match(txt):
                date = txt
                cur['dates'].append(txt)
            elif last is not None:
                last['sc'] = (last['sc'] + ' ' + txt).strip()
            continue
        mm = MATCH.match(ln.rstrip())
        if mm and not ln.startswith(' '):
            h, hg, ag, a = mm.groups()
            last = {'d': date, 'h': resolve(h.strip()), 'a': resolve(a.strip()),
                    'hg': int(hg), 'ag': int(ag), 'sc': '', 'raw_h': h.strip(), 'raw_a': a.strip()}
            cur['matches'].append(last)
            continue
        if last is not None and t.startswith('['):
            last['sc'] = (last['sc'] + ' ' + t.strip('[]').strip()).strip()
            continue
        if last is not None and ln.startswith('  ') and last['sc']:
            last['sc'] = (last['sc'] + ' ' + t.rstrip(']').strip()).strip()
            continue
    split = []
    for r in rounds:
        ms = r['matches']
        if len(ms) > 10:
            for k in range(0, len(ms), 10):
                split.append({'round': 0, 'dates': sorted({m['d'] for m in ms[k:k + 10] if m['d']}),
                              'matches': ms[k:k + 10]})
        else:
            split.append(r)
    for i, r in enumerate(split, 1):
        r['round'] = i
    return {'table': table, 'rounds': split}


# ---------------------------------------------------------------- Egypt
def eg_parse(name, overrides=None):
    L = rd(name)
    table, i = parse_table(L, 0)
    names = [t['team'] for t in table]
    overrides = overrides or {}

    def resolve(short):
        if short in overrides:
            return overrides[short]
        if short in names:
            return short
        cand = [n for n in names if norm(short) and norm(short) in norm(n)]
        if len(cand) == 1:
            return cand[0]
        fw = norm(short).split()[0] if norm(short) else ''
        cand = [n for n in names if fw and fw in norm(n).split()]
        if len(cand) == 1:
            return cand[0]
        return short
    rounds = []
    cur, date, last = None, '', None
    seen = False
    for ln in L:
        t = ln.strip()
        m = re.match(r'^Round (\d+)\s*$', t)
        if m:
            seen = True
            cur = {'round': int(m.group(1)), 'dates': [], 'matches': []}
            rounds.append(cur)
            date, last = '', None
            continue
        if seen and (t.startswith('Second Level') or t.startswith('Egypt Cup')):
            break
        if cur is None:
            continue
        if not t:
            continue
        if t.startswith('[') and t.endswith(']'):
            txt = t.strip('[]').strip()
            if DATE_RE.match(txt):
                date = txt
                cur['dates'].append(txt)
            elif last is not None:
                last['sc'] = (last['sc'] + ' ' + txt).strip()
            continue
        mm = MATCH.match(ln.rstrip())
        if mm:
            h, hs, as_, a = mm.groups()
            last = {'h': resolve(h.strip()), 'a': resolve(a.strip()), 'hs': int(hs), 'as_': int(as_),
                    'date': date, 'd': date, 'sc': '', 'scorers': '', 'att': ''}
            cur['matches'].append(last)
            continue
        if last is not None and t.startswith('['):
            last['sc'] = (last['sc'] + ' ' + t.strip('[]').strip()).strip()
    for r in rounds:
        for m in r['matches']:
            m['scorers'] = m['sc']
    return {'table': table, 'rounds': rounds}


# ---------------------------------------------------------------- cups (FA, League, Copa)
TIE = re.compile(r'^(\S.{0,30}?)\s{2,}(\d+)-(\d+)\s+(\S.*?)(?:\s{2,}\[(.*?)\])?\s*$')
TIE2 = re.compile(r'^(\S[^0-9]{2,40}?)\s+(\d+)-(\d+)\s+(\S.*?)(?:\s+\[(.*?)\])?\s*$')


def cup_parse(name, start_pat, stop_pats, enc='latin-1'):
    L = read(name if name.endswith('.txt') else 'dl_' + name + '.txt', enc)
    RH = (r'^(Round [\w ]+|Round \d+ Replays?|First Round|Second Round|Third Round|Fourth Round|Fifth Round|Sixth Round|'
          r'Preliminary Round|Qualifying Round[s]?|Intermediate Round|1/16 Finals|1/8 Finals|1/4 Finals|'
          r'Quarter[- ]?[Ff]inals|Semi[- ]?[Ff]inals|Semifinals|Final|First Legs|Second Legs|'
          r'Play-?offs?|Replays?|Round of \d+)(?:\s*\[(.*?)\])?\s*$')
    starts = [k for k, l in enumerate(L) if re.match(start_pat, l.strip())]
    si = None
    for k in starts:
        for l2 in L[k + 1:k + 8]:
            if l2.strip() and re.match(RH, l2.strip()):
                si = k
                break
        if si is not None:
            break
    if si is None:
        return []
    out, cur, date, last = [], None, '', None
    for ln in L[si:]:
        t = ln.strip()
        if any(re.match(p, t) for p in stop_pats):
            break
        m = re.match(r'^(Round [\w ]+|Round \d+ Replays?|First Round|Second Round|Third Round|Fourth Round|Fifth Round|Sixth Round|'
                     r'Preliminary Round|Qualifying Round[s]?|Intermediate Round|1/16 Finals|1/8 Finals|1/4 Finals|'
                     r'Quarter[- ]?[Ff]inals|Semi[- ]?[Ff]inals|Semifinals|Final|First Legs|Second Legs|'
                     r'Play-?offs?|Replays?|Round of \d+)(?:\s*\[(.*?)\])?\s*$', t)
        if m:
            nm = m.group(1).strip()
            cur = {'name': nm, 'dates': [], 'matches': []}
            out.append(cur)
            last = None
            if m.group(2):
                date = m.group(2)
                cur['dates'].append(date)
            continue
        if cur is None:
            continue
        if not t:
            continue
        if t.startswith('[') and t.endswith(']'):
            txt = t.strip('[]').strip()
            if DATE_RE.match(txt):
                date = txt
                cur['dates'].append(date)
            elif last is not None:
                last['sc'] = (last['sc'] + ' ' + txt).strip()
            continue
        mm = TIE.match(ln.rstrip()) or TIE2.match(ln.rstrip())
        if mm and not ln.startswith(' '):
            h, hs, as_, a, note = mm.groups()
            last = {'date': date, 'h': h.strip(), 'a': a.strip(),
                    'score': f'{hs}-{as_}', 'hs': int(hs), 'as_': int(as_),
                    'sc': '', 'note': (note or '').strip()}
            cur['matches'].append(last)
            continue
        if last is not None and ln.startswith('  ') and last['sc']:
            last['sc'] = (last['sc'] + ' ' + t.rstrip(']').strip()).strip()
    grouped, i = [], 0
    while i < len(out):
        r = out[i]
        if (not r['matches'] and i + 2 < len(out)
                and out[i + 1]['name'] == 'First Legs' and out[i + 2]['name'] == 'Second Legs'):
            grouped.append({'name': r['name'], 'dates': r['dates'],
                            'legs': [out[i + 1], out[i + 2]]})
            i += 3
            continue
        grouped.append(r)
        i += 1
    return grouped
