import re, json

raw = open('/workspace/src/04a.txt', encoding='utf-8').read()
for a, b in [('\u2013', '-'), ('\u2014', '-')]:
    raw = raw.replace(a, b)
lines = [re.sub(r'^(\s*\d{1,2}-\s*\d{1,2}-\d{2})(\S)', r'\1 \2', l) for l in raw.split('\n')]
starts = [k for k, l in enumerate(lines) if l.strip().startswith('Final Tournament (Tunisia)')]
start = starts[-1]
ends = [k for k, l in enumerate(lines) if 'Squad Lists' in l]
end = next(k for k in ends if k > start)
seg = lines[start:end]
GRP = re.compile(r'^Group ([A-D])$')
KN = re.compile(r'^(Quarterfinals|Quarter-finals|Semifinals|Semi-finals|Third Place Match|Final)$')
TBL = re.compile(r'^\s*(\d)\.\s*(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*$')
DATE = re.compile(r'^\s*(\d{1,2})-\s*(\d{1,2})-(\d{2})\s+(.*)$')

groups, ko, cur, date = [], {}, None, ''
i = 0
while i < len(seg):
    t = seg[i].strip()
    if not t:
        i += 1
        continue
    g = GRP.match(t)
    if g:
        cur = {'name': g.group(1), 'matches': [], 'table': []}
        groups.append(cur)
        i += 1
        continue
    k = KN.match(t)
    if k:
        name = k.group(1).replace('Quarter-finals', 'Quarterfinals').replace('Semi-finals', 'Semifinals')
        cur = {'name': name, 'matches': []}
        ko[name] = cur
        i += 1
        continue
    d = DATE.match(seg[i])
    if d and cur is not None and len(seg[i]) > 40:
        ln = seg[i]
        venue = ln[9:23].strip()
        home = ln[23:38].strip()
        score = ln[38:41].strip()
        away = ln[42:].strip()
        note = ''
        if '[' in away:
            away, note = away.split('[', 1)
            note = note.strip('] ').strip(); away = away.strip()
        if re.match(r'^\d+-\d+$', score):
            sc = ''
            j = i + 1
            if j < len(seg) and seg[j].strip().startswith('['):
                sc = seg[j].strip().strip('[]').strip()
            cur['matches'].append({'d': f"{d.group(1)}-{d.group(2)}-{d.group(3)}", 'venue': venue,
                                   'h': home, 'a': away, 'hg': int(score[0]), 'ag': int(score[-1]),
                                   'sc': sc, 'note': note})
            i = j + 1 if sc else i + 1
            continue
    tb = TBL.match(seg[i])
    if tb and cur is not None and 'table' in cur:
        cur['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                             'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                             'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
        i += 1
        continue
    i += 1

json.dump({'groups': groups, 'ko': ko}, open('/workspace/site/data/afcon2004.json', 'w'), indent=1)
print('groups', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
print('ko', {k: len(v['matches']) for k, v in ko.items()})
for k in ('Semifinals', 'Final', 'Third Place Match'):
    for m in ko.get(k, {}).get('matches', []):
        print(' ', k, m['h'], m['hg'], m['ag'], m['a'], '|', m['note'], '|', m['sc'][:40])
bad = 0
for g in groups:
    calc = {}
    for m in g['matches']:
        for t2 in (m['h'], m['a']):
            calc.setdefault(t2, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[m['h']], calc[m['a']]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hg']; hh['ga'] += m['ag']; aa['gf'] += m['ag']; aa['ga'] += m['hg']
        if m['hg'] > m['ag']:
            hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hg'] < m['ag']:
            aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else:
            hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
    for row in g['table']:
        c = calc.get(row['team'])
        if not c or any(c[x] != row[x] for x in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
            bad += 1
            print('  MISMATCH', g['name'], row['team'], row, c)
print('table mismatches', bad)
