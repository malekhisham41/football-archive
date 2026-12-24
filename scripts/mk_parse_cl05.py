s = open('/workspace/site/scripts/parse_cl04.py').read()
s = s.replace('ec200304.txt', 'ec200405.txt').replace('cl2004.json', 'cl2005.json')
open('/workspace/site/scripts/parse_cl05.py', 'w').write(s)
print('ok')
