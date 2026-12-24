s = open('/workspace/site/scripts/parse_es08.py').read()
s = s.replace('span08.txt', 'span09.txt').replace('es2007-08.json', 'es2008-09.json')
open('/workspace/site/scripts/parse_es09.py', 'w').write(s)
print('written')
