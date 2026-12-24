import re, json

raw = open('/workspace/src/copa10.txt', encoding='utf-8', errors='replace').read()
for a, b in [('\u2013', '-'), ('\u2014', '-'), ('\xa0', ' '), ('\x96', '-'), ('\x97', '-'),
             ('\u0096', '-'), ('\u0097', '-')]:
    raw = raw.replace(a, b)
lines = raw.split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('Primera Eliminatoria'))
end = next((k for k, l in enumerate(lines) if k > start and l.strip().startswith('Segunda Divisi')), len(lines))
seg = lines[start:end]

HDR = re.compile(r'^(Round [1-4]|Primera Eliminatoria|Segunda Eliminatoria|Tercera Eliminatoria|First Elimination Round|Second Elimination Round|Third Elimination Round|1/16 Finals|1/8 Finals|Quarterfinals|Semifinals|Final)\b\s*(?:\[(.*)\])?\s*$')
LEG = re.compile(r'^(First|Second) Legs?\b\s*(?:\[.*\])?\s*$', re.I)
MATCH = re.compile(r'^(\S.*?)\s{2,}(\d+)-(\d+)\s+(\S.*?)\s*$')

rounds, cur, leg, last = [], None, '', None
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    m = HDR.match(t)
    if m:
        cur = {'name': m.group(1), 'meta': (m.group(2) or '').strip(), 'ties': []}
        rounds.append(cur); leg = ''; last = None
        continue
    if cur is None:
        continue
    g = LEG.match(t)
    if g:
        leg = g.group(1).lower(); last = None
        continue
    mm = MATCH.match(ln.rstrip())
    if mm and not ln.startswith(' '):
        h, hs, as_, a = mm.groups()
        last = {'h': h.strip(), 'a': a.strip(), 'hs': int(hs), 'as_': int(as_), 'leg': leg, 'sc': ''}
        cur['ties'].append(last)
        continue
    if last is not None and t.startswith('['):
        last['sc'] = (last['sc'] + ' ' + t.strip('[]').strip()).strip()

for r in rounds:
    ms = r['ties']
    if not any(x['leg'] for x in ms):
        for x in ms:
            x['l1'] = f"{x['hs']}-{x['as_']}"; x['l2'] = ''; x['agg'] = x['l1']
            x['sc1'] = x['sc']; x['sc2'] = ''
        continue
    first = [x for x in ms if x['leg'] == 'first']
    second = [x for x in ms if x['leg'] == 'second']
    ties = []
    for f in first:
        s2 = next((x for x in second if {x['h'], x['a']} == {f['h'], f['a']}), None)
        if s2:
            ties.append({'h': f['h'], 'a': f['a'], 'l1': f"{f['hs']}-{f['as_']}", 'l2': f"{s2['hs']}-{s2['as_']}",
                         'agg': f"{f['hs'] + s2['as_']}-{f['as_'] + s2['hs']}",
                         'sc1': f['sc'], 'sc2': s2['sc'], 'note': ''})
        else:
            ties.append({'h': f['h'], 'a': f['a'], 'l1': f"{f['hs']}-{f['as_']}", 'l2': '', 'agg': f"{f['hs']}-{f['as_']}",
                         'sc1': f['sc'], 'sc2': '', 'note': 'the source gives only one leg for this tie'})
    r['ties'] = ties

json.dump(rounds, open('/workspace/site/data/copadelrey2009-10.json', 'w'), indent=1, ensure_ascii=False)
print([(r['name'], len(r['ties'])) for r in rounds])
print('total', sum(len(r['ties']) for r in rounds))
for r in rounds:
    if r['name'] in ('Semifinals', 'Final', 'Quarterfinals'):
        for t in r['ties']:
            print('  ', r['name'], t['h'], t['l1'], t['l2'], t['a'], '|', t['agg'])
