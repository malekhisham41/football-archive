p = 'build.py'
s = open(p).read()
start = s.index('def build_uefa_2007():')
nxt = s.index('\ndef ', start + 10)
fn = s[start:nxt]
fn = fn.replace('qualifying rounds to the final &#183; July 2006 &#8212; 16 May 2007',
                'first round to the final &#183; September 2006 &#8212; 16 May 2007')
fn = fn.replace('Every tie from the first qualifying round to the final',
                'Every tie from the first round to the final')
fn = fn.replace('the qualifying rounds before the first qualifying phase, and video',
                'the two qualifying rounds before the first round, and video')
open(p, 'w').write(s[:start] + fn + s[nxt:])
print('patched')
