p = 'scripts/parse_es08.py'
s = open(p).read()
old = "                 'Real': 'Real Madrid CF', 'Gimnástic': 'Club Gimnàstic de Tarragona',"
new = ("                 'Real': 'Real Madrid CF', 'Murcia': 'Real Murcia', 'Real Murcia': 'Real Murcia',\n"
       "                 'Gimnástic': 'Club Gimnàstic de Tarragona',")
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
