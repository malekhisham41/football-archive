s = open('/workspace/site/scripts/parse_pl08.py').read()
s = s.replace("data/pl2008.json", "data/pl2009.json")
open('/workspace/site/scripts/parse_pl09.py', 'w').write(s)
print('written')
