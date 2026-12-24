import re, json

lines = open('/workspace/src/spancup04.txt', encoding='latin-1').read().replace('\xc2\x96', '-').replace('\x96', '-').split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().upper().startswith('FIRST ROUND'))
end = next(k for k, l in enumerate(lines) if 'Copa RFEF' in l)
seg = lines[start:end]
HDR = re.compile(r'^([A-Z][A-Z /0-9]{2,})$')
TIE = re.compile(r'^(.+?)\s+-\s+(.+?)\s{2,}(\d+-\d+)(?:,\s*(\d+-\d+))?\s*$')
rounds, cur = [], None
for ln in seg:
    t = ln.strip()
    if not t:
        continue
    m = HDR.match(t)
    if re.match(r'(?i)^(first|second|third) round$|^1/8 finals$|^quarterfinals$|^semifinals$|^final\b', t) and len(t) < 40:
        name = t.title().replace('1/8', '1/8')
        cur = {'name': name, 'ties': []}
        rounds.append(cur)
        continue
    if cur is None:
        continue
    mm = TIE.match(t)
    if mm:
        cur['ties'].append({'h': mm.group(1).strip(), 'a': mm.group(2).strip(), 'l1': mm.group(3),
                            'l2': mm.group(4) or '', 'agg': '', 'note': ''})
json.dump(rounds, open('/workspace/site/data/copadelrey2004.json', 'w'), indent=1)
print([(r['name'], len(r['ties'])) for r in rounds])
print('total', sum(len(r['ties']) for r in rounds))
for r in rounds[:2]:
    for x in r['ties'][:2]:
        print(' ', x)
