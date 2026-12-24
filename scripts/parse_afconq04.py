import re, json
lines = open('/workspace/src/04a.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('Qualifying Tournament'))
end = next(k for k, l in enumerate(lines) if k > start and 'Final Tournament' in l)
seg = lines[start:end]
seg = [re.sub(r'^(\s*\d{1,2}-\s*\d{1,2}-\d{2})(\S)', r'\1 \2', l) for l in seg]
GRP = re.compile(r'^Group (\d{1,2})\s*$')
DATE = re.compile(r'^\s*(\d{1,2})-\s*(\d{1,2})-(\d{2})\s+(.*)$')
MATCH = re.compile(r'^(\d+)-(\d+)\s+(.+?)\s*$')
TBL = re.compile(r'^\s*(\d{1,2})\.\s*(\S.*?)\s{2,}(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*$')
ALIAS = {'Equat. Guinea': 'Equatorial Guinea', 'Central Africa': 'Central African Rep.',
         'Congo-Brazzav.': 'Congo-Brazzaville', 'Congo-Brazzav': 'Congo-Brazzaville',
         'Eq. Guinea': 'Equatorial Guinea', 'Central African Rep': 'Central African Rep.'}
groups, cur, i = [], None, 0
def scorers(j):
    if j < len(seg) and seg[j].strip().startswith('['):
        txt = seg[j].strip(); k = j + 1
        while (k < len(seg) and seg[k].startswith(' ') and seg[k].strip()
               and not seg[k].strip().startswith('[') and not DATE.match(seg[k])
               and not TBL.match(seg[k])):
            txt += ' ' + seg[k].strip(); k += 1
        return txt.strip('[]').strip(), k
    return '', j
while i < len(seg):
    t = seg[i].strip()
    g = GRP.match(t)
    if g:
        cur = {'name': g.group(1), 'matches': [], 'table': [], 'note': ''}
        groups.append(cur); i += 1; continue
    if cur is None:
        i += 1; continue
    d = DATE.match(seg[i])
    if d and len(seg[i]) > 40:
        ln = seg[i]
        venue = ln[9:23].strip()
        home = ln[23:38].strip()
        score = ln[38:41].strip()
        away = ln[42:].strip()
        note = ''
        if '[' in away:
            away, note = away.split('[', 1)
            note = note.strip('] ').strip(); away = away.strip()
        mm = MATCH.match(score + ' ' + away) if re.match(r'^\d+-\d+$', score) else None
        if mm is None:
            alt = re.match(r'^(.*?)\s+(\d+)-(\d+)\s+(.+?)\s*$', ln[9:])
            if alt and alt.group(1).strip():
                head = alt.group(1).strip()
                venue2, _, home2 = head.rpartition('  ')
                venue = venue2.strip() or venue
                home = home2.strip() or head
                mm = MATCH.match(alt.group(2) + '-' + alt.group(3) + ' ' + alt.group(4))
        if mm:
            sc, j = scorers(i + 1)
            cur['matches'].append({'date': f"{d.group(1)}-{d.group(2)}-{d.group(3)}", 'venue': venue,
                                   'h': ALIAS.get(home, home), 'a': ALIAS.get(mm.group(3).strip(), mm.group(3).strip()), 'hg': int(mm.group(1)),
                                   'ag': int(mm.group(2)), 'sc': sc, 'note': note})
            i = j; continue
        elif score and not re.match(r'^\d+-\d+$', score):
            cur['matches'].append({'date': f"{d.group(1)}-{d.group(2)}-{d.group(3)}", 'venue': venue,
                                   'h': home, 'a': away, 'hg': None, 'ag': None, 'sc': '', 'note': note or score})
            i += 1; continue
    tb = TBL.match(seg[i])
    if tb:
        cur['table'].append({'pos': int(tb.group(1)), 'team': tb.group(2).strip(), 'p': int(tb.group(3)),
                             'w': int(tb.group(4)), 'd': int(tb.group(5)), 'l': int(tb.group(6)),
                             'gf': int(tb.group(7)), 'ga': int(tb.group(8)), 'pts': int(tb.group(9))})
        i += 1; continue
    if t.upper().startswith('NB'):
        cur['note'] = t
        i += 1; continue
    i += 1
json.dump(groups, open('/workspace/site/data/afconq2004.json', 'w'), indent=1)
print('groups:', [(g['name'], len(g['matches']), len(g['table'])) for g in groups])
def key(n):
    return re.sub(r'[^a-z]', '', n.lower())[:5]
bad = 0
for g in groups:
    calc = {}
    for m in g['matches']:
        if m['hg'] is None:
            continue
        for t in (m['h'], m['a']):
            calc.setdefault(key(t), {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
        hh, aa = calc[key(m['h'])], calc[key(m['a'])]
        hh['p'] += 1; aa['p'] += 1
        hh['gf'] += m['hg']; hh['ga'] += m['ag']; aa['gf'] += m['ag']; aa['ga'] += m['hg']
        if m['hg'] > m['ag']: hh['w'] += 1; aa['l'] += 1; hh['pts'] += 3
        elif m['hg'] < m['ag']: aa['w'] += 1; hh['l'] += 1; aa['pts'] += 3
        else: hh['d'] += 1; aa['d'] += 1; hh['pts'] += 1; aa['pts'] += 1
    for r in g['table']:
        c = calc.get(key(r['team']))
        if not c or any(c[k] != r[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
            bad += 1
            print('  MISMATCH group', g['name'], r['team'], r, c)
    for k2, c in calc.items():
        if not any(key(r['team']) == k2 for r in g['table']):
            print('  team not in table: group', g['name'], k2, c)
print('mismatches:', bad)
print('winners:', [(g['name'], g['table'][0]['team'], g['table'][0]['pts']) for g in groups if g['table']])
