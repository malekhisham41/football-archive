import re, json

raw = open('/workspace/src/spancup04.txt', encoding='utf-8', errors='replace').read()
for a, b in [('\u2013', '-'), ('\u2014', '-'), ('\xa0', ' ')]:
    raw = raw.replace(a, b)
lines = raw.split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().upper().startswith('FIRST ROUND'))
end = next(k for k, l in enumerate(lines) if 'Copa RFEF' in l)
seg = lines[start:end]
HDR = re.compile(r'(?i)^(first|second|third|fourth)\s+round\b|^1/8\s+finals$|^quarter\s*finals?$|^semi\s*finals?$|^final\b')
TIE = re.compile(r'^(.+?)\s+-\s+(.+?)\s+(\d+-\d+)(?:\s*aet)?(?:\s*,\s*(\d+-\d+)(?:\s*pen)?)?\s*(?:\(([^)]*)\))?\s*(?:aet|agg)?\s*$')
ABD = re.compile(r'^(.+?)\s+-\s+(.+?)\s{2,}(abd|n/p|susp|w/o)\b.*$', re.I)
rounds, cur, unmatched = [], None, []
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    if HDR.match(t) and len(t) < 45:
        low = t.lower()
        name = ('First Round' if low.startswith('first') else 'Second Round' if low.startswith('second')
                else 'Third Round' if low.startswith('third') else '1/8 Finals' if low.startswith('1/8')
                else 'Quarterfinals' if low.startswith('quarter') else 'Semifinals' if low.startswith('semi') else 'Final')
        cur = {'name': name, 'ties': []}
        rounds.append(cur)
        continue
    if cur is None:
        continue
    mm = TIE.match(t)
    if mm:
        cur['ties'].append({'h': mm.group(1).strip(), 'a': mm.group(2).strip(), 'l1': mm.group(3),
                            'l2': mm.group(4) or '', 'agg': '', 'note': (mm.group(5) or '').strip()})
        continue
    ab = ABD.match(t)
    if ab:
        cur['ties'].append({'h': ab.group(1).strip(), 'a': ab.group(2).strip(), 'l1': ab.group(3),
                            'l2': '', 'agg': '', 'note': t[len(ab.group(2)):].strip(' -')})
        continue
    if ' - ' in t:
        unmatched.append(t[:90])

for r in rounds:
    ts = r['ties']
    if r['name'] in ('1/8 Finals', 'Quarterfinals', 'Semifinals') and ts and all(not x['l2'] for x in ts) and len(ts) % 2 == 0:
        paired = []
        for i in range(0, len(ts), 2):
            f, s = ts[i], ts[i + 1]
            paired.append({'h': f['h'], 'a': f['a'], 'l1': f['l1'], 'l2': s['l1'], 'agg': '',
                           'note': '; '.join(x for x in (f['note'], s['note']) if x)})
        r['ties'] = paired

json.dump(rounds, open('/workspace/site/data/copadelrey2004.json', 'w'), indent=1)
print([(r['name'], len(r['ties'])) for r in rounds])
print('total', sum(len(r['ties']) for r in rounds), 'unmatched', len(unmatched))
for u in unmatched[:10]:
    print('  !', u)
