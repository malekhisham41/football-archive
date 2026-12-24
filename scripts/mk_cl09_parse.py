s = open('/workspace/site/scripts/parse_cl08.py').read()
s = s.replace('ec200708.txt', 'ec200809.txt').replace('cl2008.json', 'cl2009.json')
open('/workspace/site/scripts/parse_cl09.py', 'w').write(s)
print('written')
