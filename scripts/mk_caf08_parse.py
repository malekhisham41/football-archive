s = open('/workspace/site/scripts/parse_caf07.py').read()
s = s.replace('afcup07.txt', 'afcup08.txt').replace('cafcl2007.json', 'cafcl2008.json')
old = "l.strip().startswith(\"Champions' Cup 2007\")"
new = "l.strip().startswith(\"Champions' League 2008\")"
assert old in s
s = s.replace(old, new)
old2 = "l.strip().startswith('Confederation Cup 2007')"
new2 = "l.strip().startswith('Confederation Cup 2008')"
assert old2 in s
s = s.replace(old2, new2)
open('/workspace/site/scripts/parse_caf08.py', 'w').write(s)
print('written')
