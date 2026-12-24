import re, subprocess, json

src = open('/workspace/src/eng05.txt', encoding='latin-1').read().split('\n')
# rounds run from "Round 1" to the final table that closes the Premier League section
start = next(i for i, l in enumerate(src) if l.strip() == 'Round 1')
end = next(i for i, l in enumerate(src) if i > start and l.strip() == 'Final Table:')
table = src[14:37]
open('/workspace/src/pl05.txt', 'w', encoding='latin-1').write('\n'.join(src[start:end] + [''] + table))

s = open('/workspace/site/scripts/parse_pl04.py').read()
s = s.replace('pl04.txt', 'pl05.txt').replace('pl2003.json', 'pl2005.json')
open('/workspace/site/scripts/parse_pl05.py', 'w').write(s)
print('written')
