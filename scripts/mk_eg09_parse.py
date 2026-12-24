s = open('/workspace/site/scripts/parse_eg08.py').read()
s = s.replace('egy08.txt', 'egy09.txt').replace('eg2007-08.json', 'eg2008-09.json')
open('/workspace/site/scripts/parse_eg09.py', 'w').write(s)
print('written')
