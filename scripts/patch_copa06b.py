p = 'build.py'
s = open(p).read()
start = s.index('def build_copa_2006():')
nxt = s.index('\ndef ', start + 10)
fn = s[start:nxt]
fn2 = fn.replace('t["date"]', 't.get("date", "")')
open(p, 'w').write(s[:start] + fn2 + s[nxt:])
print('patched', fn.count('t["date"]'))
