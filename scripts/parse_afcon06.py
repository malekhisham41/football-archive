import re, json, unicodedata

lines = open('/workspace/src/afcon06.txt', encoding='utf-8').read().split('\n')
qs = [k for k, l in enumerate(lines) if l.strip() == 'Qualifying Round']
start = qs[-1]
end = next(k for k, l in enumerate(lines) if l.strip().startswith('Final Tournament (Egypt)'))
seg = lines[start:end]

DATE = re.compile(r'^\s*(\d{1,2})-\s*(\d{1,2})-(\d{2})\s+(.*)$')
TBL = re.compile(r'^\s*(\d)\.(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)(?:\s+\[.*\])?\s*$')
HDR = re.compile(r'^(First Legs|Second Legs|Group ([1-5]))\s*$')


def parse_match(t):
    m = DATE.match(t)
    if not m:
        return None
    d, mo, y, rest = m.group(1), m.group(2), m.group(3), m.group(4).strip()
    m2 = re.match(r'^(.*?)\s{2,}(.+?)\s+(\d+)-(\d+)\s+(.+)$', rest)
    if m2 and m2.group(2).strip():
        venue, home, hs, as_, away = m2.group(1).strip(), m2.group(2).strip(), m2.group(3), m2.group(4), m2.group(5)
    else:
        m3 = re.match(r'^(.+?)\s+(\d+)-(\d+)\s+(.+)$', rest)
        if not m3:
            return None
        venue, home, hs, as_, away = '', m3.group(1).strip(), m3.group(2), m3.group(3), m3.group(4)
    note = ''
    away = away.strip()
    if '[' in away:
        away, note = away.split('[', 1)
        note = note.strip().strip(']').strip()
    home = re.sub(r'\s*\[.*$', '', home).strip()
    return {'date': f'{d}-{mo}-{y}', 'venue': venue, 'h': home, 'a': away.strip(), 'hs': int(hs),
            'as_': int(as_), 'note': note}


pre = {'First Legs': [], 'Second Legs': []}
groups = []
cur, mode = None, None
i = 0
while i < len(seg):
    t = seg[i].strip()
    h = HDR.match(t)
    if h:
        if h.group(2):
            cur = {'name': 'Group ' + h.group(2), 'matches': [], 'table': []}
            groups.append(cur); mode = 'group'
        else:
            mode = h.group(1); cur = None
        i += 1
        continue
    if mode in ('First Legs', 'Second Legs'):
        mm = parse_match(seg[i])
        if mm:
            pre[mode].append(mm)
            i += 1
            continue
    if mode == 'group' and cur is not None:
        tb = TBL.match(seg[i])
        if tb:
            cur['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                                 'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                                 'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
            i += 1
            continue
        mm = parse_match(seg[i])
        if mm:
            cur['matches'].append(mm)
            i += 1
            continue
    i += 1

ALIAS = {'congobraz': 'congobrazzaville', 'congo': 'congobrazzaville', 'congobrazz': 'congobrazzaville',
         'congobrazzaville': 'congobrazzaville',
         'safrica': 'southafrica', 'southafrica': 'southafrica',
         'burkinaf': 'burkinafaso', 'burkinafaso': 'burkinafaso',
         'congok': 'congokinshasa', 'congokinsh': 'congokinshasa', 'congokinshasa': 'congokinshasa',
         'gbissau': 'guineabissau', 'guineabissau': 'guineabissau',
         'eqguinea': 'equatorialguinea', 'equatorialguinea': 'equatorialguinea',
         'saotomep': 'saotome', 'sotomep': 'saotome', 'sotome': 'saotome', 'sotomeprncipe': 'saotome',
         'saotome': 'saotome'}


def key(n):
    k = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    k = re.sub(r'[^a-z]', '', k)
    return ALIAS.get(k, k)


# pair the preliminary legs
ties = []
used = set()
for f in pre['First Legs']:
    kk = frozenset([key(f['h']), key(f['a'])])
    s2 = next((x for x in pre['Second Legs'] if frozenset([key(x['h']), key(x['a'])]) == kk), None)
    if s2 is not None:
        used.add(id(s2))
        agg = f"{f['hs'] + s2['as_']}-{f['as_'] + s2['hs']}"
        ties.append({'h': f['h'], 'a': f['a'], 'l1': f"{f['hs']}-{f['as_']}", 'l2': f"{s2['hs']}-{s2['as_']}",
                     'agg': agg, 'date1': f['date'], 'date2': s2['date'], 'venue1': f['venue'],
                     'venue2': s2['venue'], 'sc1': '', 'sc2': '', 'note': ''})
    else:
        ties.append({'h': f['h'], 'a': f['a'], 'l1': f"{f['hs']}-{f['as_']}", 'l2': '', 'agg': f"{f['hs']}-{f['as_']}",
                     'date1': f['date'], 'date2': '', 'venue1': f['venue'], 'venue2': '', 'sc1': '', 'sc2': '',
                     'note': 'the source gives only one leg for this tie'})
orphans = [x for x in pre['Second Legs'] if id(x) not in used]

out = {'ties': ties, 'groups': groups,
       'counts': {'first_legs': len(pre['First Legs']), 'second_legs': len(pre['Second Legs']),
                  'orphan_seconds': len(orphans)}}
json.dump(out, open('/workspace/site/data/afconq2006.json', 'w'), indent=1, ensure_ascii=False)
print('ties', len(ties), 'groups', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('counts', out['counts'])
for g in groups:
    calc = {}
    for m in g['matches']:
        for t, gf, ga in ((m['h'], m['hs'], m['as_']), (m['a'], m['as_'], m['hs'])):
            c = calc.setdefault(key(t), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
    for r in g['table']:
        c = calc.get(key(r['team']))
        ok = c and all(c[k] == r[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts'))
        if not ok:
            print('  MISMATCH', g['name'], r['team'], r, c)
    for t, c in calc.items():
        if not any(key(r['team']) == t for r in g['table']):
            print('  team missing from table:', g['name'], t, c)
