"""Parse the RSSSF England 2003/04 Premier League block layout into pl JSON."""
import json, re, sys

src = sys.argv[1]
lines = open(src, encoding='latin-1').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('Round 1'))
RND = re.compile(r'^Round (\d+)\s*$')
DATE = re.compile(r'^\[(.+?)\]\s*$')
MATCH = re.compile(r'^(\S.{0,25}?)\s+(\d+)-(\d+)\s+(\S.+?)\s*$')
rounds, cur, date, last = [], None, '', None
for ln in lines[start:]:
    t = ln.strip()
    if not t:
        continue
    m = RND.match(t)
    if m:
        cur = {'round': int(m.group(1)), 'dates': [], 'matches': []}
        rounds.append(cur); date = ''; last = None
        continue
    if cur is None:
        continue
    d = DATE.match(t)
    if d:
        date = d.group(1); cur['dates'].append(date); continue
    mm = MATCH.match(ln.rstrip())
    if mm and not ln.startswith(' '):
        h, hs, as_, a = mm.groups()
        last = {'h': h.strip(), 'a': a.strip(), 'hs': int(hs), 'as': int(as_), 'date': date,
                'sc': '', 'scorers': '', 'att': '', 'ht': '', 'ko': ''}
        cur['matches'].append(last)
        continue
    if last is not None and t.startswith('['):
        txt = t.strip('[]').strip()
        if txt.lower().startswith(('red card', 'sent off')) or 'miss pen' in txt.lower():
            last['sc'] = (last['sc'] + ('; ' if last['sc'] else '') + txt).strip()
        else:
            last['sc'] = (last['sc'] + (' ' if last['sc'] else '') + txt).strip()
        last['scorers'] = last['sc']
        continue
# a block carrying two matchdays at once is split into two rounds of ten
split = []
for r in rounds:
    ms = r['matches']
    if len(ms) > 10:
        for i in range(0, len(ms), 10):
            chunk = ms[i:i + 10]
            split.append({'round': 0, 'dates': sorted({m['date'] for m in chunk if m['date']}), 'matches': chunk})
    else:
        split.append(r)
for i, r in enumerate(split, 1):
    r['round'] = i
rounds = split
ALIAS = {'Wigan': 'Wigan Athletic', 'Wigan Ahletic': 'Wigan Athletic', 'Wigan Atletic': 'Wigan Athletic', 'Charlton Ahletic': 'Charlton Athletic', 'Blackburn Rovers': 'Blackburn Rovers'}
for r in rounds:
    for m in r['matches']:
        for k in ('h', 'a'):
            nm = m[k]
            nm = re.sub(r'\[.*$', '', nm)
            nm = nm.replace('\t', ' ')
            nm = re.split(r'\s{2,}', nm)[0].strip()
            m[k] = ALIAS.get(nm, nm)
json.dump(rounds, open('/workspace/site/data/pl2010.json', 'w'), indent=1)
print('rounds', len(rounds), 'matches', sum(len(r['matches']) for r in rounds))
bad = [(r['round'], len(r['matches'])) for r in rounds if len(r['matches']) != 20]
print('rounds not 20:', bad)
