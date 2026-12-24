p = 'scripts/parse_afconq08.py'
s = open(p).read()
s = s.replace("ALIAS = {'eqguinea': 'Eq. Guinea', 'equatorialguinea': 'Eq. Guinea',",
              "ALIAS = {'eqguinea': 'Eq. Guinea', 'equatorialguinea': 'Eq. Guinea', 'lybia': 'Libya',")
open(p, 'w').write(s)
print('ok')
