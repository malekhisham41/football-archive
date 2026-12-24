import re, json

lines = open('/workspace/src/ec200304.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('UEFA Cup 2003-04'))
seg = lines[start:]
RND = re.compile(r'^(Qualifying Phase|First Round|Second Round|Third Round|Fourth Round|Quarter-Finals|Semi-Finals|Final)\s*(?:\((.*)\))?\s*$')
CODE = re.compile(r'^[A-Za-z]{3}$')
SCORE = re.compile(r'\*?\d+-\d+[a-z*]*')

def parse_tie(t):
    f = re.split(r'\s{2,}', t.strip())
    if len(f) < 5:
        return None
    if CODE.match(f[1]) and CODE.match(f[3]):
        h, hc, a, ac, rest = f[0], f[1], f[2], f[3], f[4:]
    elif CODE.match(f[1]) and not CODE.match(f[3]) and CODE.match(f[2][-3:]):
        h, hc, a, ac, rest = f[0], f[1], f[2][:-3].strip(), f[2][-3:], f[3:]
    elif not CODE.match(f[1]) and CODE.match(f[0][-3:]):
        h, hc, a, ac, rest = f[0][:-3].strip(), f[0][-3:], f[1], f[2], f[3:]
    else:
        return None
    sc = SCORE.findall(' '.join(rest))
    if len(sc) < 3:
        return None
    return h, hc, a, ac, sc[0], sc[1], sc[2]

rounds, cur = [], None
i = 0
while i < len(seg):
    t = seg[i].strip()
    m = RND.match(t)
    if m and m.group(1) != 'Final':
        cur = {'name': m.group(1), 'meta': t, 'ties': []}
        rounds.append(cur)
        i += 1
        continue
    if cur is not None and len(re.findall(r'\d+-\d+', t)) >= 3:
        tie = parse_tie(t)
        if tie:
            h, hc, a, ac, l1, l2, agg = tie
            sc = []
            j = i + 1
            while j < len(seg) and len(sc) < 2 and seg[j].strip().startswith('['):
                sc.append(seg[j].strip()); j += 1
            cur['ties'].append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2, 'agg': agg,
                                'sc1': ' '.join(sc[:1]), 'sc2': ' '.join(sc[1:2])})
            i = j
            continue
    i += 1

json.dump(rounds, open('/workspace/site/data/uefa2004.json', 'w'), indent=1)
print([(r['name'], len(r['ties'])) for r in rounds], 'total', sum(len(r['ties']) for r in rounds))
