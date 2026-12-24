import re, json, unicodedata

lines = open('/workspace/src/afcon08.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip() == 'Group Stage')
end = next((k for k, l in enumerate(lines) if k > start and l.strip().startswith('Final Tournament')), len(lines))
seg = lines[start:end]

GRP = re.compile(r'^Group (\d+)$')
RND = re.compile(r'^Round (\d+)\s*(?:\[(.+?)\])?\s*$')
TBL = re.compile(r'^\s*(\d)\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(?:\[.*\])?\s*$')
WD = re.compile(r'^\s*-\.(.+?)\s+(withdrew.*)$')
MATCH = re.compile(r'^(\S.*?)\s{2,}(\d+)-(\d+)\s+(\S.*?)\s*$')

groups, cur = [], None
last = None
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    g = GRP.match(t)
    if g:
        cur = {'name': 'Group ' + g.group(1), 'table': [], 'matches': [], 'withdrawn': []}
        groups.append(cur); last = None
        continue
    if cur is None:
        continue
    m = RND.match(t)
    if m:
        last = None
        continue
    tb = TBL.match(ln)
    if tb:
        cur['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                             'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                             'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
        last = None
        continue
    wd = WD.match(ln)
    if wd:
        cur['withdrawn'].append({'team': wd.group(1).strip(), 'note': wd.group(2).strip()})
        last = None
        continue
    mm = MATCH.match(ln.rstrip())
    if mm and not ln.startswith(' '):
        hh = re.split(r'\s{2,}\[', mm.group(1))[0].strip()
        aa = re.split(r'\s{2,}\[', mm.group(4))[0].strip()
        note = ''
        if '[' in mm.group(4):
            note = mm.group(4).split('[', 1)[1].strip(' ]')
        last = {'h': hh, 'hs': int(mm.group(2)), 'as_': int(mm.group(3)), 'a': aa, 'sc': '', 'note': note}
        cur['matches'].append(last)
        continue
    if last is not None and t.startswith('['):
        last['sc'] = (last['sc'] + ' ' + t.strip('[]').strip()).strip()


ALIAS = {'eqguinea': 'Eq. Guinea', 'equatorialguinea': 'Eq. Guinea', 'lybia': 'Libya',
         'congokinshasa': 'Congo-Kinsh.', 'congokinsh': 'Congo-Kinsh.',
         'congobrazzaville': 'Congo-Brazz.', 'congobrazz': 'Congo-Brazz.'}


def norm(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z]', '', n.split('(')[0].lower())


for g in groups:
    keys = {norm(r['team']): r['team'] for r in g['table']}
    for m in g['matches']:
        for k in ('h', 'a'):
            if norm(m[k]) in keys:
                m[k] = keys[norm(m[k])]
            else:
                hit = ALIAS.get(norm(m[k]))
                if hit:
                    m[k] = hit

json.dump(groups, open('/workspace/site/data/afconq2008.json', 'w'), indent=1, ensure_ascii=False)
print([(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('total matches', sum(len(g['matches']) for g in groups))
bad = 0
for g in groups:
    calc = {}
    for m in g['matches']:
        for t, gf, ga in ((m['h'], m['hs'], m['as_']), (m['a'], m['as_'], m['hs'])):
            c = calc.setdefault(norm(t), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
    for r in g['table']:
        c = calc.get(norm(r['team']))
        if not c or any(c[k] != r[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
            bad += 1
            print('  MISMATCH', g['name'], r['team'], r, c)
print('mismatches', bad)
