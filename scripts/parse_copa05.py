import re, json

raw = open('/workspace/src/spancup05.txt', encoding='utf-8', errors='replace').read()
for a, b in [('\u2013', '-'), ('\u2014', '-'), ('\xa0', ' ')]:
    raw = raw.replace(a, b)
lines = raw.split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('Preliminary Round'))
end = next(k for k, l in enumerate(lines) if 'Copa Real Federación' in l)
seg = lines[start:end]

HDR = re.compile(r'^(Preliminary Round|1/32 Finals|Round 3|Round 4|Quarterfinals|Semifinals|Final)\b\s*(?:\[(.*)\])?\s*$')
DATE = re.compile(r'^\[([A-Z][a-z]{2}\s+\d{1,2})\]')
# two legs printed on one line: "Home 2-1 1-3 Away   [note]"
TIE2 = re.compile(r'^(.+?)\s{2,}(\d+-\d+)\s+(\d+-\d+)\s{2,}(.+?)\s*(?:\[(.*)\])?\s*$')
# single match: "Home 0-2 Away   [note]"
TIE1 = re.compile(r'^(.+?)\s+(\d+-\d+)\s{2,}(.+?)\s*(?:\[(.*)\])?\s*$')
# preliminary round: "Home (3) - Away (2B)   1-2, 2-2"
TIEP = re.compile(r'^(.+?)\s+-\s+(.+?)\s+(\d+-\d+),\s*(\d+-\d+)\s*$')

rounds, cur, date, pending, unmatched = [], None, '', None, []
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    m = HDR.match(t)
    if m:
        name = m.group(1)
        name = {'Quarterfinals': 'Quarterfinals', 'Semifinals': 'Semifinals'}.get(name, name)
        cur = {'name': name, 'ties': [], 'dates': (m.group(2) or '').strip()}
        rounds.append(cur); date = ''; pending = None
        continue
    if cur is None:
        continue
    d = DATE.match(t)
    if d and t.endswith(']'):
        date = d.group(1); continue
    if t.startswith('['):
        body = t.strip('[]').strip()
        if pending is not None:
            if pending.get('_leg') == 1:
                pending['sc1'] = (pending['sc1'] + ' ' + body).strip()
            else:
                pending['sc2'] = (pending['sc2'] + ' ' + body).strip()
        continue
    mp = TIEP.match(t)
    if mp and cur['name'] == 'Preliminary Round':
        cur['ties'].append({'h': mp.group(1).strip(), 'a': mp.group(2).strip(), 'l1': mp.group(3),
                            'l2': mp.group(4), 'note': '', 'sc1': '', 'sc2': '', 'date': date})
        pending = cur['ties'][-1]; pending['_leg'] = 2
        continue
    m2 = TIE2.match(t)
    if m2:
        tie = {'h': m2.group(1).strip(), 'a': m2.group(4).strip(), 'l1': m2.group(2), 'l2': m2.group(3),
               'note': (m2.group(5) or '').strip(), 'sc1': '', 'sc2': '', 'date': date}
        cur['ties'].append(tie); pending = tie; pending['_leg'] = 1
        continue
    m1 = TIE1.match(t)
    if m1:
        tie = {'h': m1.group(1).strip(), 'a': m1.group(3).strip(), 'l1': m1.group(2), 'l2': '',
               'note': (m1.group(4) or '').strip(), 'sc1': '', 'sc2': '', 'date': date}
        cur['ties'].append(tie); pending = tie; pending['_leg'] = 1
        continue
    if re.search(r'\d-\d', t):
        unmatched.append(t[:90])

for r in rounds:
    if r['name'] == 'Final':
        r['ties'] = r['ties'][:1]
    for t in r['ties']:
        t.pop('_leg', None)

json.dump(rounds, open('/workspace/site/data/copadelrey2005.json', 'w'), indent=1, ensure_ascii=False)
print([(r['name'], len(r['ties'])) for r in rounds])
print('total', sum(len(r['ties']) for r in rounds), 'unmatched', len(unmatched))
for u in unmatched[:8]:
    print('  !', u)
for r in rounds:
    if r['name'] in ('Quarterfinals', 'Semifinals', 'Final'):
        print('==', r['name'], r['dates'])
        for t in r['ties']:
            print('   ', t['h'], t['l1'], t['l2'], t['a'], '|', t['note'], '|', t['sc1'][:40], '||', t['sc2'][:40])
