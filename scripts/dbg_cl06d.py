import re
lines = open('/workspace/src/ec200506.txt', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(lines) if l.strip() == 'Group E')
e = next(i for i, l in enumerate(lines) if i > s and l.strip() == 'Group F')
for l in lines[s:e]:
    t = l.strip()
    if re.match(r'^[A-Z][a-z]{2}\s+\d+:', t):
        t = re.sub(r'^([A-Z][a-z]{2})\s+(\d+):', r'\1 \2:', t)
        f = re.split(r'\s{2,}', t)
        if len(f) != 4:
            print('ODD', f)
        else:
            print('OK ', f)
