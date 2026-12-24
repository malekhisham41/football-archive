import re
lines = open('/workspace/src/afcup07.txt', encoding='utf-8').read().split('\n')
s = next(i for i, l in enumerate(lines) if l.strip().startswith('1/16 Finals'))
e = next(i for i, l in enumerate(lines) if i > s and l.strip().startswith('1/8 Finals'))
n = 0
for l in lines[s:e]:
    if len(re.findall(r'\d+-\d+', l)) >= 2 and not l.startswith(' '):
        n += 1
print('source tie lines', n)
for l in lines[s:e]:
    if len(re.findall(r'\d+-\d+', l)) >= 2 and not l.startswith(' '):
        print(repr(l[:95]))
