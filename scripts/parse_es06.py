import json, re, unicodedata

NAMES = {
    "Madrid": "Real Madrid", "Sociedad": "Real Sociedad", "Athletic": "Athletic Bilbao",
    "Deportivo": "Deportivo La Coruña", "Celta": "Celta Vigo", "Betis": "Real Betis",
    "Alavés": "Deportivo Alavés", "Barcelona": "Barcelona", "Valencia": "Valencia",
    "Mallorca": "Mallorca", "Osasuna": "Osasuna", "Valladolid": "Real Valladolid",
    "Espanyol": "Espanyol", "Zaragoza": "Real Zaragoza", "Málaga": "Málaga",
    "Sevilla": "Sevilla", "Rayo": "Rayo Vallecano", "Villarreal": "Villarreal",
    "Tenerife": "Tenerife", "Getafe": "Getafe", "Cádiz": "Cádiz",
    "Racing": "Racing de Santander", "Atlético": "Atlético de Madrid",
    "Alavés": "Deportivo Alavés", "Recreativo": "Recreativo Huelva",
}

raw = open('/workspace/src/span06.txt', encoding='utf-8', errors='replace').read()
for a, b in [('\xc2\x96', '-'), ('\xc2\x97', '-'), ('\u2013', '-'), ('\u2014', '-'), ('\x96', '-'), ('\x97', '-')]:
    raw = raw.replace(a, b)
lines = raw.split('\n')

r1 = next(i for i, l in enumerate(lines) if l.strip() == 'Round 1')
ft = next(i for i, l in enumerate(lines) if i < r1 and l.strip() == 'Final Table:')
TBL = re.compile(r'^\s*(\d{1,2})\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)(?:\s+\[.*\])?\s*(.*)$')
table = []
for l in lines[ft:r1]:
    m = TBL.match(l)
    if m and len(table) < 20:
        table.append({'pos': int(m.group(1)), 'team': re.sub(r'\s*\(.*?\)\s*', '', m.group(2)).strip(),
                      'p': int(m.group(3)), 'w': int(m.group(4)), 'd': int(m.group(5)), 'l': int(m.group(6)),
                      'gf': int(m.group(7)), 'ga': int(m.group(8)), 'pts': int(m.group(9)),
                      'note': m.group(10).strip()})

RND = re.compile(r'^Round (\d+)\s*$')
DATE = re.compile(r'^\[(.+?)\]\s*$')
MATCH = re.compile(r'^(\S.{0,20}?)\s+(\d+)-(\d+)\s+(\S.+?)\s*$')
def k(n):
    n = re.sub(r'\s*\(.*?\)\s*', '', n)
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode()
    n = re.sub(r'^(FC|CF|CA|RC|RCD|CD|UD|SD)\s+', '', n.strip())
    return re.sub(r'[^a-z]', '', n.lower())


T2 = {}
for row in table:
    T2[k(row['team'])] = row['team']
seen38 = False
rounds, cur, date = [], None, ''
for ln in lines[r1:]:
    t = ln.strip()
    if not t:
        continue
    m = RND.match(t)
    if m:
        if int(m.group(1)) == 38:
            seen38 = True
        elif seen38:
            break
        cur = {'round': int(m.group(1)), 'dates': [], 'matches': []}
        rounds.append(cur); date = ''
        continue
    if cur is None:
        continue
    d = DATE.match(t)
    if d:
        date = d.group(1); cur['dates'].append(date); continue
    mm = MATCH.match(ln.rstrip())
    if mm and not ln.startswith(' '):
        h, hs, as_, a = mm.groups()
        hh = NAMES.get(h.strip(), h.strip()); aa = NAMES.get(a.strip(), a.strip())
        hh = T2.get(k(hh), hh); aa = T2.get(k(aa), aa)
        cur['matches'].append({'d': date, 'h': hh, 'a': aa,
                               'hg': int(hs), 'ag': int(as_), 'sc': ''})
        continue
    if cur['matches'] and t.startswith('['):
        cur['matches'][-1]['sc'] = (cur['matches'][-1]['sc'] + ' ' + t.strip('[]').strip()).strip()

# regroup: any block with more than ten matches is split into blocks of ten
split = []
for r in rounds:
    ms = r['matches']
    if len(ms) > 10:
        for i in range(0, len(ms), 10):
            chunk = ms[i:i + 10]
            split.append({'round': 0, 'dates': sorted({m['d'] for m in chunk if m['d']}), 'matches': chunk})
    else:
        split.append(r)
for i, r in enumerate(split, 1):
    r['round'] = i

json.dump({'rounds': split, 'table': table}, open('/workspace/site/data/es2005-06.json', 'w'), indent=1, ensure_ascii=False)
print('blocks', len(split), 'matches', sum(len(r['matches']) for r in split), 'table', len(table))

calc = {}
for r in split:
    for m in r['matches']:
        for t, gf, ga in ((m['h'], m['hg'], m['ag']), (m['a'], m['ag'], m['hg'])):
            c = calc.setdefault(t, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
bad = 0
for row in table:
    c = calc.get(row['team'])
    if not c or any(c[k] != row[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
        bad += 1
        print('MISMATCH', row['team'], row, c)
print('teams', len(calc), 'mismatches', bad)
