import re
lines = open('/workspace/src/egy05.txt', encoding='latin-1').read().split('\n')
for i, l in enumerate(lines):
    t = l.strip()
    if re.match(r'(?i)^(round \d+|cup|super|egypt|final table)', t) and len(t) < 45:
        print(i, t[:50])
