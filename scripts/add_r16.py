import re, json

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
    return h, hc, a, ac, sc[0], sc[1], sc[2], (sc[3] if len(sc) > 3 else '')

JOBS = [('/workspace/src/ec200304.txt', '/workspace/site/data/cl2004.json'),
        ('/workspace/src/ec200405.txt', '/workspace/site/data/cl2005.json'),
        ('/workspace/src/ec200506.txt', '/workspace/site/data/cl2006.json'),
        ('/workspace/src/ec200607.txt', '/workspace/site/data/cl2007.json')]

for src, js in JOBS:
    lines = open(src, encoding='utf-8').read().split('\n')
    k = next(i for i, l in enumerate(lines) if l.strip().startswith('1/8 Finals'))
    end = next(i for i, l in enumerate(lines) if i > k and l.strip().startswith('Quarter-Finals'))
    ties, i = [], k + 1
    while i < end:
        t = lines[i].strip()
        if re.search(r'\d-\d', t) and not t.startswith(('x ', 'y ')):
            tie = parse_tie(t)
            if tie:
                h, hc, a, ac, l1, l2, agg, pens = tie
                sc1 = sc2 = ''
                j = i + 1
                got = 0
                while j < len(lines) and got < 2 and lines[j].strip().startswith('['):
                    txt = lines[j].strip().strip('[]')
                    if got == 0:
                        sc1 = txt
                    else:
                        sc2 = txt
                    got += 1
                    j += 1
                ties.append({'h': h, 'hc': hc, 'a': a, 'ac': ac, 'l1': l1, 'l2': l2, 'agg': agg, 'pens': pens.rstrip('p*'),
                             'extra': '', 'sc1': sc1, 'sc2': sc2})
                i = j
                continue
        i += 1
    d = json.load(open(js))
    d['r16'] = ties
    json.dump(d, open(js, 'w'), indent=1)
    print(js, 'r16', len(ties), [t['h'] for t in ties][:3])
