import re, json

lines = open('/workspace/src/afcon2010.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('Final Tournament (Angola)'))
end = next((k for k, l in enumerate(lines) if k > start and 'overview file' in l), len(lines))
seg = lines[start:end]

GRP = re.compile(r'^Group ([A-D])\b')
KO = re.compile(r'^(Quarter-?finals|Semi-?finals|Third Place Match|Final)\b')
TBL = re.compile(r'^\s*(\d)\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(?:\[.*\])?\s*$')
MATCH = re.compile(r'^(\d{1,2})-\s*(\d{1,2})-(\d{2})\s+(.+?)\s+(\d+)-(\d+)\s+(.+?)(?:\s{2,}\[in (.+?)\])?\s*$')

groups, ko, cur, mode = [], {}, None, None
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    g = GRP.match(t)
    if g:
        cur = {'name': 'Group ' + g.group(1), 'venue': (t.split('[in ')[1].rstrip(']') if '[in ' in t else ''),
               'table': [], 'matches': []}
        groups.append(cur); mode = 'group'
        continue
    k = KO.match(t)
    if k:
        cur = {'name': k.group(1), 'matches': []}
        ko[k.group(1)] = cur; mode = 'ko'
        continue
    if cur is None:
        continue
    if mode == 'group':
        tb = TBL.match(ln)
        if tb:
            cur['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                                 'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                                 'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
            continue
    mm = MATCH.match(t)
    if mm:
        away = re.sub(r'\s*\[.*$', '', mm.group(7)).strip()
        note = ' '.join(re.findall(r'\[([^\]]+)\]', mm.group(7)))
        home_raw = mm.group(4).strip()
        venue = (mm.group(8) or '').strip()
        if re.search(r'\s{2,}', home_raw):
            bits = re.split(r'\s{2,}', home_raw)
            venue = bits[0].strip()
            home_raw = ' '.join(b.strip() for b in bits[1:])
        cur['matches'].append({'date': f"{mm.group(1)}-{mm.group(2)}-{mm.group(3)}", 'h': home_raw,
                               'hs': int(mm.group(5)), 'as_': int(mm.group(6)), 'a': away,
                               'venue': venue, 'note': note})

out = {'groups': groups, 'ko': ko}
for g in out['groups']:
    spell = {}
    for m in g['matches']:
        spell.setdefault(m['h'].lower(), m['h'])
        spell.setdefault(m['a'].lower(), m['a'])
    for row in g['table']:
        row['team'] = spell.get(row['team'].lower(), row['team'].title())

json.dump(out, open('/workspace/site/data/afcon2010.json', 'w'), indent=1, ensure_ascii=False)
print([(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print([(k, len(v['matches'])) for k, v in ko.items()])
bad = 0
for g in groups:
    calc = {}
    for m in g['matches']:
        for t, gf, ga in ((m['h'], m['hs'], m['as_']), (m['a'], m['as_'], m['hs'])):
            c = calc.setdefault(t.lower(), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
    for r in g['table']:
        c = calc.get(r['team']) or calc.get(r['team'].lower())
        ok = c and all(c[k] == r[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts'))
        if not ok:
            bad += 1
            print('  MISMATCH', g['name'], r['team'], r, c)
print('mismatches', bad)
for k, v in ko.items():
    for m in v['matches']:
        print(' ', k, m['date'], m['h'], m['hs'], m['as_'], m['a'], m['venue'])
