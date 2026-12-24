import re
lines = open('/workspace/src/ec200506.txt', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(lines) if l.strip() == 'Group G')
e = next(i for i, l in enumerate(lines) if i > s and l.strip() == 'Group H')
for l in lines[s:e]:
    t = l.strip()
    if re.match(r'^[A-Z][a-z]{2}\s+\d+:', t):
        print(re.split(r'\s{2,}', t))
