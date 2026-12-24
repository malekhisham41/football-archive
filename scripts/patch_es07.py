p = 'scripts/parse_es07.py'
s = open(p).read()
old = "                 'Zaragoza': 'Real Zaragoza', 'Atlético': 'Atlético de Madrid'}"
new = ("                 'Zaragoza': 'Real Zaragoza', 'Atlético': 'Atlético de Madrid',\n"
       "                 'Real': 'Real Madrid CF', 'Gimnástic': 'Club Gimnàstic de Tarragona',\n"
       "                 'Gimnàstic': 'Club Gimnàstic de Tarragona', 'Nàstic': 'Club Gimnàstic de Tarragona',\n"
       "                 'Nastic': 'Club Gimnàstic de Tarragona'}")
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('ok')
