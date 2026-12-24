p = '/workspace/site/scripts/parse_afcon04.py'
s = open(p).read()
old1 = "start = next(k for k, l in enumerate(lines) if l.strip().startswith('Final Tournament (Tunisia)'))"
new1 = ("starts = [k for k, l in enumerate(lines) if l.strip().startswith('Final Tournament (Tunisia)')]\n"
        "start = starts[-1]")
old2 = "end = next(k for k, l in enumerate(lines) if 'Squad Lists' in l)"
new2 = ("ends = [k for k, l in enumerate(lines) if 'Squad Lists' in l]\n"
        "end = next(k for k in ends if k > start)")
assert old1 in s and old2 in s
s = s.replace(old1, new1, 1).replace(old2, new2, 1)
open(p, 'w').write(s)
print('ok')
