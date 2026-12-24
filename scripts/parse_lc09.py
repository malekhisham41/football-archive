import re, json
lines = [l.rstrip() for l in open('/workspace/src/lc09.txt', encoding='utf-8').read().split('\n')]
start = next(k for k, l in enumerate(lines) if l.strip().startswith('League Cup 2008/09'))
end = next(k for k, l in enumerate(lines) if k > start and 'Johnstone' in l)
seg = lines[start:end]
HDR = re.compile(r'^(Preliminary Round|First Round|Second Round|Third Round|Fourth Round|Quarterfinals|Quarter-finals|Semifinals|Semi-finals|Semi Finals|Final)\b\s*(?:\[(.*)\])?\s*$')
DATE = re.compile(r'^\[([^\]]+)\]\s*$')
MON = re.compile(r'(?i)\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b')
MATCH = re.compile(r'^([A-Za-z][^\[\]]*?)\s+(\d+-\d+)\s+(.+?)(?:\s{2,}\[(.+?)\])?\s*$')
rounds, cur, date, leg, pending = [], None, '', '', None
for ln in seg:
    t = ln.strip()
    if not t: continue
    m = HDR.match(t)
    if m:
        name = m.group(1).replace('Quarter-finals', 'Quarterfinals').replace('Semi-finals', 'Semifinals').replace('Semi Finals', 'Semifinals')
        cur = {'name': name, 'matches': [], 'venue': ''}
        rounds.append(cur); date = leg = ''
        if m.group(2):
            date = m.group(2).strip()
            if ';' in date and 'att' in date:
                cur['venue'], rest = date.split(';', 1)
                cur['venue'] = cur['venue'].strip()
                mm2 = re.search(r'att:\s*([\d,]+)', rest)
                cur['att'] = mm2.group(1) if mm2 else ''
                cur['date'] = cur['venue']
                date = ''
        pending = None
        continue
    if re.match(r'(?i)^(first|second) legs?$', t):
        leg = 'First Legs' if t.lower().startswith('first') else 'Second Legs'; continue
    if t.startswith('['):
        d = DATE.match(t)
        if d and MON.search(d.group(1)) and len(d.group(1)) < 40:
            date = d.group(1).strip(); continue
        if pending is not None and re.search(r'\d', t) and not re.search(r'(?i)manager|yellow card|man of the match|ref:|cards:', t) and not re.match(r'^\[[A-Z][a-z]+:', t):
            pending['sc'] = (pending['sc'] + ' ' + t.strip('[]').strip()).strip()
        continue
    if re.match(r'(?i)^red card', t) and pending is not None:
        pending['note'] = (pending['note'] + '; ' + t).strip('; '); continue
    mm = MATCH.match(t)
    if mm and cur is not None:
        h, score, a, note = mm.groups()
        hs, as_ = score.split('-')
        pending = {'h': h.strip(), 'a': a.strip(), 'hs': int(hs), 'as_': int(as_), 'note': (note or '').strip(),
                   'sc': '', 'date': date, 'leg': leg}
        cur['matches'].append(pending)
        continue
for r in rounds:
    if r['name'] == 'Final':
        r['matches'] = r['matches'][:1]

json.dump(rounds, open('/workspace/site/data/leagcup2009.json', 'w'), indent=1)
print([(r['name'], len(r['matches'])) for r in rounds], 'total', sum(len(r['matches']) for r in rounds))
for r in rounds:
    if r['name'] in ('Semifinals', 'Final', 'Quarterfinals'):
        print(' ', r['name'], r.get('venue', ''), r.get('att', ''))
        for m in r['matches']: print('   ', m['leg'], m['date'], m['h'], m['hs'], m['as_'], m['a'], '|', m['sc'][:70], '|', m['note'])
