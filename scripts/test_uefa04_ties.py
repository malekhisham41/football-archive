import re, sys
sys.path.insert(0, '/workspace/site/scripts')
src = open('/workspace/site/scripts/parse_uefa04.py').read()
ns = {}
exec(src.split("rounds, cur, i = ")[0], ns)
parse_tie = ns['parse_tie']
lines = open('/workspace/src/ec200304.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('UEFA Cup 2003-04'))
seg = lines[start:]
i = next(k for k, l in enumerate(seg) if l.strip().startswith('First Round'))
j = next(k for k, l in enumerate(seg) if k > i and l.strip().startswith('Second Round'))
n = 0
for l in seg[i:j]:
    if len(re.findall(r'\d+-\d+', l)) >= 3:
        n += 1
        if parse_tie(l.strip()) is None:
            print('FAILS:', repr(l.strip()[:95]))
print('total', n)
