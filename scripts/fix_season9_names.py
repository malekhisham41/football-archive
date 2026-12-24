lines = open('/workspace/site/build.py').read().split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_season_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
n = 0
for j in range(st, en):
    for a, b in (('CLUBGRID_2008', 'CLUBGRID_2009'), ('pl2008-', 'pl2009-'),
                 ('pl2008_table.json', 'pl2009_table.json'), ('SEASON8_COMPS', 'SEASON9_COMPS')):
        if a in lines[j]:
            lines[j] = lines[j].replace(a, b)
            n += 1
print('fixed', n)
open('/workspace/site/build.py', 'w').write('\n'.join(lines))
