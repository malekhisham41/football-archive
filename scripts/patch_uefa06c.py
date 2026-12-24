p = 'scripts/parse_uefa06.py'
s = open(p).read()
s = s.replace("ALIAS = {'Hertha BSC': 'Hertha BSC (Berlin)'}",
              "ALIAS = {'Hertha BSC': 'Hertha BSC (Berlin)', 'Grasshopper Club': 'Grasshopper Club (Zürich)'}")
open(p, 'w').write(s)
print('ok')
