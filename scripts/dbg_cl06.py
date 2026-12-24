import re
lines = open('/workspace/src/ec200506.txt', encoding='utf-8').read().split('\n')
MATCH = re.compile(r'^([A-Z][a-z]{2})\s+(\d+):\s+(.+?)\s+(?:\((\d)\)\s+)?(\d+)\s+(.+?)\s+(?:\((\d)\)\s+)?(\d+)(?:\s*[a-z*]+)?\s*$')
gstart = {g: next(i for i, l in enumerate(lines) if l.strip() == 'Group ' + g) for g in 'ABCDEFGH'}
qs = next(i for i, l in enumerate(lines) if l.strip().startswith('Quarter-Finals'))
order = 'ABCDEFGH'
for gi, g in enumerate(order):
    s = gstart[g]
    e = gstart[order[gi + 1]] if gi + 1 < len(order) else qs
    bad = []
    for l in lines[s:e]:
        t = l.strip()
        if re.match(r'^[A-Z][a-z]{2}\s+\d+:', t) and not MATCH.match(t):
            bad.append(t[:110])
    if bad:
        print('Group', g, 'unparsed:')
        for b in bad:
            print('   ', b)
