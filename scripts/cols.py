import re, collections
lines = open('/workspace/src/04a.txt', encoding='utf-8').read().split('\n')
DATE = re.compile(r'^\s*(\d{1,2})-\s*(\d{1,2})-(\d{2})\s+')
pos = collections.Counter()
samples = []
for ln in lines:
    m = DATE.match(ln)
    if not m:
        continue
    sm = re.search(r'\s(\d+)-(\d+)\s', ln[10:])
    if sm:
        pos[10 + sm.start()] += 1
        if len(samples) < 8:
            samples.append((ln, 10 + sm.start()))
print(sorted(pos.items()))
for s, p in samples:
    print(p, repr(s[:70]))
