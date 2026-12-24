import re
lines = open('/workspace/src/egy04.txt', encoding='latin-1').read().replace('\x96', '-').replace('\x97', '-').split('\n')
MATCH = re.compile(r'^\s*(\S.{0,22}?)\s+(\d+)\s*[-\u2013\u2014\x96\x97]\s*(\d+)\s+(\S.+?)\s*$')
for i in range(258, 315):
    l = lines[i]
    t = l.strip()
    if not t:
        continue
    print(i, bool(MATCH.match(l.rstrip())), repr(l[:60]))
