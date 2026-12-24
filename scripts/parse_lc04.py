import re, html, json
s = open('/workspace/src/eng04.html', encoding='latin-1').read()
s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
s = re.sub(r'(?i)<br\s*/?>', '\n', s)
s = re.sub(r'(?i)</(p|tr|div|h\d|pre)>', '\n', s)
s = re.sub(r'(?i)</t[dh]>', '  ', s)
s = re.sub(r'<[^>]+>', '', s)
s = html.unescape(s).replace('\x96', '-')
lines = [l.rstrip() for l in s.split('\n')]
start = next(k for k, l in enumerate(lines) if 'Carling Cup 2003/04' in l)
end = next(k for k, l in enumerate(lines) if 'LDV Vans Trophy' in l and k > start)
seg = lines[start:end]
HDR = re.compile(r'^(Preliminary Round|First Round|Second Round|Third Round|Fourth Round|Quarterfinals|Quarter-finals|Semifinals|Semi-finals|Final)\b\s*(?:\[(.*)\])?\s*$')
DATE = re.compile(r'^\[([^\]]+)\]\s*$')
MON = re.compile(r'(?i)\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b')
MATCH = re.compile(r'^([A-Za-z][^\[\]]*?)\s+(\d+-\d+)\s+(.+?)(?:\s{2,}\[(.+?)\])?\s*$')
rounds, cur, date, leg, pending = [], None, '', '', None
for ln in seg:
    t = ln.strip()
    if not t: continue
    m = HDR.match(t)
    if m:
        name = m.group(1).replace('Quarter-finals', 'Quarterfinals').replace('Semi-finals', 'Semifinals')
        cur = {'name': name, 'matches': []}; rounds.append(cur); date = leg = ''
        if m.group(2): date = m.group(2).strip()
        pending = None
        continue
    if re.match(r'(?i)^(first|second) legs?$', t):
        leg = 'First Legs' if t.lower().startswith('first') else 'Second Legs'; continue
    if t.startswith('['):
        d = DATE.match(t)
        if d and MON.search(d.group(1)) and len(d.group(1)) < 24:
            date = d.group(1).strip(); continue
        if pending is not None:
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
json.dump(rounds, open('/workspace/site/data/leagcup2004.json', 'w'), indent=1)
print([(r['name'], len(r['matches'])) for r in rounds], 'total', sum(len(r['matches']) for r in rounds))
for r in rounds:
    if r['name'] in ('Semifinals', 'Final', 'Quarterfinals'):
        for m in r['matches']: print(' ', r['name'], m['leg'], m['date'], m['h'], m['hs'], m['as_'], m['a'], '|', m['sc'][:55], '|', m['note'])
