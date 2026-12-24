s = open('/workspace/site/scripts/mk_pl08_table.py').read()
s = s.replace('pl08.txt', 'pl09.txt').replace('pl2008_table.json', 'pl2009_table.json')
open('/workspace/site/scripts/mk_pl09_table.py', 'w').write(s)
print('written')
