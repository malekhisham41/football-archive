import re, json
txt = open('/workspace/src/spancup03.txt', encoding='utf-8').read()
for a, b in [('\x96','-'), ('\x92',"'"), ('\x93','"'), ('\x94','"')]:
    txt = txt.replace(a, b)
lines = [l.rstrip() for l in txt.split('\n')]
start = next(k for k, l in enumerate(lines) if l.startswith('Preliminary Round'))
end = next(k for k, l in enumerate(lines) if 'Copa RFEF' in l)
seg = lines[start:end]
HDR = re.compile(r'^(Preliminary Round|First Round|Second Round|1/8 Finals|Quarterfinals|Semifinals|Final)\b\s*(?:\[(.*)\])?\s*$')
DATE = re.compile(r'^\[([A-Z][a-z]{2} \d{1,2})\]')
MATCH = re.compile(r'^(.+?)\s{2,}(\d+-\d+)(?:\s+(\d+-\d+))?\s+(.+?)(?:\s{2,}\[(.+)\])?\s*$')
rounds, cur, date, pending = [], None, '', None
for ln in seg:
    t = ln.strip()
    if not t: continue
    m = HDR.match(t)
    if m:
        cur = {'name': m.group(1), 'matches': []}; rounds.append(cur); date = ''
        if m.group(2): date = m.group(2).strip()
        pending = None
        continue
    d = DATE.match(t)
    if d and cur is not None and len(t) < 30:
        date = d.group(1).strip(); continue
    if cur is None: continue
    mm = MATCH.match(t)
    if mm and re.search(r'\d-\d', mm.group(2)):
        h, l1, l2, a, note = mm.groups()
        pending = {'h': h.strip(), 'hd': '', 'a': a.strip(), 'ad': '', 'l1': l1, 'l2': l2 or '',
                   'note': (note or '').strip(), 'date': date}
        cur['matches'].append(pending)
        continue
    if pending is not None and not re.match(r'(?i)^(played at|goals|referee)', t):
        if pending['note']:
            pending['note'] += ' ' + t
json.dump(rounds, open('/workspace/site/data/copadelrey2003.json','w'), indent=1)
print([(r['name'], len(r['matches'])) for r in rounds], 'total', sum(len(r['matches']) for r in rounds))
for r in rounds:
    if r['name'] in ('Semifinals','1/8 Finals'):
        for m in r['matches']: print(' ', r['name'], m['date'], m['h'], m['l1'], m['l2'], m['a'], '|', m['note'][:40])
