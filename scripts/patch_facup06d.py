p = 'build.py'
s = open(p).read()
start = s.index('def build_fa_cup_2006():')
nxt = s.index('\ndef ', start + 10)
fn = s[start:nxt]
old = 'Not carried: the qualifying rounds before the first round'
new = ('The source lists 19 ties in the second round rather than 20, and prints no scorer list for the final; '
       'both are shown as the source gives them rather than filled in. Not carried: the qualifying rounds before the first round')
assert old in fn
fn2 = fn.replace(old, new, 1)
open(p, 'w').write(s[:start] + fn2 + s[nxt:])
print('note patched')
