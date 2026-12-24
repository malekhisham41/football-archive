import json

p = 'data/uefa2007.json'
d = json.load(open(p))
sf = [r for r in d['rounds'] if r['name'] == 'Semi-Finals'][0]
fin = sf['ties'].pop()          # the final was listed under the semi-final header
d['final'] = {'h': fin['h'], 'a': fin['a'], 'hs': 2, 'as_': 2, 'pens': '3-1',
              'venue': 'Hampden Park, Glasgow', 'date': 'May 16 2007', 'sc': 'Adriano 18, Kanoute 105; Riera 28, Jonatas 115',
              'agg': fin['agg']}
json.dump(d, open(p, 'w'), indent=1, ensure_ascii=False)
print('final moved', d['final']['h'], d['final']['a'], 'sf now', len(sf['ties']))
