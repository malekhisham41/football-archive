import json, re
w = json.load(open('/workspace/site/data/facup2010w.json'))
r = json.load(open('/workspace/site/data/facup2010.json'))

def norm(s):
    return re.sub(r'[^a-z]', '', s.lower())

wm, rm = {}, {}
for rnd in w:
    for m in rnd['matches']:
        wm[(norm(m['h']), norm(m['a']))] = m['score']
for rnd in r:
    for m in rnd['matches']:
        rm[(norm(m['h']), norm(m['a']))] = m['score']
common = set(wm) & set(rm)
print('wiki', len(wm), 'rsssf', len(rm), 'common', len(common))
diff = [(k, wm[k], rm[k]) for k in common if wm[k] != rm[k]]
print('score differences:', diff[:8])
print('rsssf only:', len(set(rm) - set(wm)), 'wiki only:', len(set(wm) - set(rm)))
print('rsssf only pairs:', sorted(set(rm) - set(wm))[:6])
