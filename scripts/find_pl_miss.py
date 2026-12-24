import re
lines = open('/workspace/src/pl04.txt', encoding='latin-1').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('Round 1'))
MATCH = re.compile(r'^(\S.{0,25}?)\s{2,}(\d+)-(\d+)\s+(\S.+?)\s*$')
DATE = re.compile(r'^\[(.+?)\]\s*$')
RND = re.compile(r'^Round (\d+)\s*$')
n = 0
for ln in lines[start:]:
    t = ln.strip()
    if not t or RND.match(t) or DATE.match(t) or t.startswith('['):
        continue
    if re.search(r'\d-\d', t) and not MATCH.match(ln.rstrip()) and not ln.startswith(' '):
        n += 1
        if n <= 12:
            print(repr(ln[:80]))
print('unmatched candidates', n)
