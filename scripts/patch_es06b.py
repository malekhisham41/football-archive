p = 'scripts/parse_es06.py'
s = open(p).read()
old = """        hh = canon(hh); aa = canon(aa)"""
new = """        ALIAS = {'Deportivo La Coruña': 'RC Deportivo', 'Deportivo': 'RC Deportivo',
                 'Alavés': 'Deportivo Alavés', 'Alaves': 'Deportivo Alavés',
                 'Racing': 'Racing de Santander', 'Athletic': 'Athletic de Bilbao',
                 'Betis': 'Real Betis Balompié', 'Real Betis': 'Real Betis Balompié',
                 'Cádiz': 'Cádiz CF', 'Málaga': 'Málaga CF', 'Celta': 'RC Celta',
                 'Espanyol': 'RCD Espanyol', 'Mallorca': 'RCD Mallorca',
                 'Sociedad': 'Real Sociedad', 'Madrid': 'Real Madrid CF',
                 'Barcelona': 'FC Barcelona', 'Valencia': 'Valencia CF',
                 'Sevilla': 'Sevilla FC', 'Osasuna': 'CA Osasuna',
                 'Villarreal': 'Villarreal CF', 'Getafe': 'Getafe CF',
                 'Zaragoza': 'Real Zaragoza', 'Atlético': 'Atlético de Madrid'}
        hh = ALIAS.get(hh, hh); aa = ALIAS.get(aa, aa)
        hh = canon(hh); aa = canon(aa)"""
assert old in s
open(p, 'w').write(s.replace(old, new, 1))
print('patched')
