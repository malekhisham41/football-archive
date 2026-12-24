import json, re

_raw = open('/workspace/src/egy06.txt', encoding='latin-1').read()
_lines = _raw.split('\n')
_r1 = next(i for i, l in enumerate(_lines) if l.strip() == 'Round 1')
_ft = next(i for i, l in enumerate(_lines) if i > _r1 and l.strip() == 'Final Table:')
lines = '\n'.join(_lines[:_ft]).replace('\u00c2\x96', '-').replace('\u00c2\x97', '-').replace('\x96', '-').replace('\x97', '-').split('\n')
TBL = re.compile(r'^\s*(\d{1,2})\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(.*)$')
RND = re.compile(r'^Round (\d+)\s*(?:\[(.+?)\])?\s*$')
DATE = re.compile(r'^\[(.+?)\]\s*$')
MATCH = re.compile(r'^\s*(\S.{0,22}?)\s+(\d+)\s*[-\u2013\u2014\x96\x97]\s*(\d+)\s+(\S.+?)\s*$')

ALIAS = {
    'H Hodoud': 'Haras al-Hodoud', 'Haras al-Hodoud': 'Haras al-Hodoud',
    'Tersana': 'Al-Tersana', 'Masry': 'Al-Masry', 'Al-Masry': 'Al-Masry',
    'B Mehalla': 'Baladiyyat Al-Mehalla', 'M Mehalla': 'Ghazl Al-Mehalla',
    'G Mehalla': 'Ghazl Al-Mehalla', 'Ghazl Al-Mahalla': 'Ghazl Al-Mehalla',
    'Qanah': 'Qanat', 'Al-Qanah': 'Qanat', 'Al-Ahly': 'Al-Ahly', 'Al Ahly': 'Al-Ahly', 'Ahly': 'Al-Ahly',
    'Ittihad': 'Ittihad', 'Al-Ittihad': 'Ittihad',
    'Baladiyyat Mehalla': 'Baladiyyat Al-Mehalla', 'Baladiyat Al-Mehalla': 'Baladiyyat Al-Mehalla',
    'Koroum': 'Koroum', 'Al-Koroum': 'Koroum', 'ENPPE': 'ENPPI', 'ENBE': 'ENPPI',
    'ENPII': 'ENPPI', 'Jaish': 'Al-Jaish', 'Assiut Cement': 'Assiout Cement',
}

def nm(x):
    x = re.sub(r'\s*\[.*?\]\s*', '', x).strip()
    return ALIAS.get(x, x)

table, rounds, cur, date, last = [], [], None, '', None
for ln in lines:
    t = ln.strip()
    m = TBL.match(ln)
    if m and not RND.match(t) and len(table) < 14:
        name = re.sub(r'\s*\(.*?\)\s*', '', m.group(2)).strip()
        table.append({'pos': int(m.group(1)), 'team': name, 'p': int(m.group(3)), 'w': int(m.group(4)),
                      'd': int(m.group(5)), 'l': int(m.group(6)), 'gf': int(m.group(7)),
                      'ga': int(m.group(8)), 'pts': int(m.group(9))})
        continue
    if t.startswith('Cup 2003/04'):
        break
    r = RND.match(t)
    if r:
        n = int(r.group(1))
        cur = None if n > 26 else {'round': n, 'dates': [], 'matches': []}
        if cur: rounds.append(cur)
        date = (r.group(2) or '').strip(); last = None
        if date and cur: cur['dates'].append(date)
        continue
    if cur is None:
        continue
    d = DATE.match(t)
    if d:
        date = d.group(1); cur['dates'].append(date); continue
    mm = MATCH.match(ln.rstrip())
    if mm:
        h, hs, as_, a = mm.groups()
        last = {'h': nm(h), 'a': nm(a), 'hs': int(hs), 'as': int(as_), 'hg': int(hs), 'ag': int(as_), 'date': date, 'd': date,
                'sc': '', 'scorers': '', 'att': ''}
        cur['matches'].append(last)
        continue
    if last is not None and t.startswith('['):
        last['sc'] = (last['sc'] + ('; ' if last['sc'] else '') + t.strip('[]').strip()).strip()
        last['scorers'] = last['sc']

ALIAS = {'Mokawleen': 'Mokawloon al-Arab', 'Mokawloon': 'Mokawloon al-Arab'}
for r in rounds:
    for m in r['matches']:
        m['h'] = ALIAS.get(m['h'], m['h']); m['a'] = ALIAS.get(m['a'], m['a'])
json.dump({'rounds': rounds, 'table': table}, open('/workspace/site/data/eg2005-06.json', 'w'), indent=1)
print('rounds', len(rounds), 'matches', sum(len(r['matches']) for r in rounds), 'table', len(table))
names = sorted({m['h'] for r in rounds for m in r['matches']} | {m['a'] for r in rounds for m in r['matches']})
tn = [t['team'] for t in table]
print('names in rounds:', len(names), 'not in table:', [n for n in names if n not in tn])
print('table teams with no matches:', [t for t in tn if t not in names])
calc = {}
for r in rounds:
    for m in r['matches']:
        for t, gf, ga in ((m['h'], m['hs'], m['as']), (m['a'], m['as'], m['hs'])):
            c = calc.setdefault(t, {'p': 0, 'w': 0, 'd': 0, 'l': 0, 'gf': 0, 'ga': 0, 'pts': 0})
            c['p'] += 1; c['gf'] += gf; c['ga'] += ga
            if gf > ga: c['w'] += 1; c['pts'] += 3
            elif gf == ga: c['d'] += 1; c['pts'] += 1
            else: c['l'] += 1
bad = 0
for row in table:
    c = calc.get(row['team'])
    if not c or any(c[k] != row[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
        bad += 1; print('MISMATCH', row['team'], row, c)
print('mismatches', bad)
