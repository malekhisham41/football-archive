import json
for f in ('pl2002.json', 'pl2003.json'):
    d = json.load(open('/workspace/site/data/' + f))
    ms = [m for r in d for m in r['matches']]
    zero = [m for m in ms if m.get('hs') == 0 and m.get('as') == 0]
    print(f, 'matches', len(ms), 'zero-zero', len(zero), 'scorers filled', sum(1 for m in ms if m.get('scorers')))
    print('  first:', {k: ms[0][k] for k in ('h', 'a', 'hs', 'as', 'date')})
