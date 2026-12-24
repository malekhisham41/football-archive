p = '/workspace/site/scripts/parse_cl05.py'
s = open(p).read()
start = s.index("        sc = ''\n        buf = []")
end = s.index("sc = ' '.join(buf)") + len("sc = ' '.join(buf)")
new = "        sc = ' '.join(x.strip() for x in fin['raw'][1:]).replace('[', '').replace(']', '').strip()"
s = s[:start] + new + s[end:]
open(p, 'w').write(s)
print('ok')
