import re, json
lines = open('/workspace/src/afcon08.txt', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(lines) if l.strip() == 'Group 2')
e = next(i for i, l in enumerate(lines) if i > s and l.strip() == 'Group 3')
MATCH = re.compile(r'^(\S.*?)\s{2,}(\d+)-(\d+)\s+(\S.*?)\s*$')
for l in lines[s:e]:
    if re.search(r'\d+-\d+', l) and not l.startswith(' ') and not re.match(r'^\s*\d\.', l):
        ok = bool(MATCH.match(l.rstrip()))
        print('OK ' if ok else 'BAD', repr(l[:80]))
