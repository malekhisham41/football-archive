p = '/workspace/site/scripts/parse_cl05.py'
s = open(p).read()
old = """        sc = ''
        for l in fin['raw'][1:]:
            if l.startswith('['):
                sc = l.strip('[]').strip()
                break"""
new = """        sc = ''
        buf = []
        for l in fin['raw'][1:]:
            if l.startswith('[') or (buf and l.startswith(' ')):
                buf.append(l.strip().strip('[]').strip())
            elif buf:
                break
        sc = ' '.join(buf)"""
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('ok')
