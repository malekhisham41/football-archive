import re
lines = open('/workspace/src/ec200304.txt', encoding='utf-8').read().split('\n')
start = next(k for k, l in enumerate(lines) if l.strip().startswith('UEFA Cup 2003-04'))
seg = lines[start:]
i = next(k for k, l in enumerate(seg) if l.strip().startswith('First Round'))
j = next(k for k, l in enumerate(seg) if k > i and l.strip().startswith('Second Round'))
block = seg[i:j]
n = sum(1 for l in block if len(re.findall(r'\d+-\d+', l)) >= 3)
print('lines with 3+ scores in First Round block:', n)
for l in block:
    if re.search(r'\d+-\d+', l) and len(re.findall(r'\d+-\d+', l)) < 3:
        print('  short:', repr(l.strip()[:90]))
