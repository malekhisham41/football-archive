s = open('/workspace/site/scripts/parse_facup08.py').read()
s = s.replace('engcup08.txt', 'engcup09.txt').replace('facup2008.json', 'facup2009.json')
open('/workspace/site/scripts/parse_facup09.py', 'w').write(s)
print('written')
