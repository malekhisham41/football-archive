import json, re
d = json.load(open('/workspace/site/data/eg2003-04.json'))
print([(r['round'], len(r['matches'])) for r in d['rounds']])
lines = open('/workspace/src/egy04.txt', encoding='latin-1').read().split('\n')
for i, l in enumerate(lines):
    if re.match(r'(?i)^(postponed|note|NB)', l.strip()):
        print(i, l.strip()[:80])
print('total lines', len(lines))
