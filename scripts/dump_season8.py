src = open('/workspace/site/build.py').read().split('\n')
st = next(i for i, l in enumerate(src) if l.startswith('SEASON8_COMPS'))
en = next(i for i, l in enumerate(src) if i > st and l.startswith('def build_season_2009'))
if en - st > 120:
    en = next(i for i, l in enumerate(src) if i > st and l.startswith('def build_season_2008'))
print('\n'.join(src[st:en]))
