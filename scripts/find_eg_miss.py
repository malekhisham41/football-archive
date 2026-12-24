import re
lines = open('/workspace/src/egy04.txt', encoding='latin-1').read().split('\n')
MATCH = re.compile(r'^(\S.{0,22}?)\s{2,}(\d+)-(\d+)\s+(\S.+?)\s*$')
RND = re.compile(r'^Round (\d+)')
DATE = re.compile(r'^\[(.+?)\]\s*$')
n = 0
for ln in lines:
    t = ln.strip()
    if t.startswith('Cup 2003/04'):
        break
    if not t or RND.match(t) or DATE.match(t) or t.startswith('['):
        continue
    if re.search(r'\d-\d', t) and not MATCH.match(ln.rstrip()):
        n += 1
        if n <= 20:
            print(repr(ln[:70]))
print('unmatched', n)
