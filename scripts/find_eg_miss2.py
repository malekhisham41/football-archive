import json, re
d = json.load(open('/workspace/site/data/eg2003-04.json'))
print('table:', [t['team'] for t in d['table']])
lines = open('/workspace/src/egy04.txt', encoding='latin-1').read().split('\n')
MATCH = re.compile(r'^(\S.{0,22}?)\s+(\d+)-(\d+)\s+(\S.+?)\s*$')
RND = re.compile(r'^Round (\d+)')
DATE = re.compile(r'^\[(.+?)\]\s*$')
TBL = re.compile(r'^\s*\d{1,2}\.')
n = 0
for ln in lines:
    t = ln.strip()
    if t.startswith('Cup 2003/04'):
        break
    if not t or RND.match(t) or DATE.match(t) or t.startswith('[') or TBL.match(ln):
        continue
    if re.search(r'\d-\d', t) and not MATCH.match(ln.rstrip()):
        n += 1
        if n <= 15:
            print(repr(ln[:70]))
print('unmatched', n)
