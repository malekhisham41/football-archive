p = '/workspace/site/scripts/parse_eg05.py'
s = open(p).read()
old = "    'Koroum': 'Koroum', 'Al-Koroum': 'Koroum', 'ENPPE': 'ENPPI', 'ENBE': 'ENPPI',"
new = ("    'Koroum': 'Koroum', 'Al-Koroum': 'Koroum', 'ENPPE': 'ENPPI', 'ENBE': 'ENPPI',\n"
       "    'ENPII': 'ENPPI', 'Jaish': 'Al-Jaish', 'Assiut Cement': 'Assiout Cement',")
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('ok')
