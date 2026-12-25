"""Build a season's league data from a football-data.co.uk results CSV.

Used where the RSSSF file carries only the final table and no match list
(2011/12 Premier League and La Liga). The final table stays the RSSSF one;
the results come from the CSV, and the table recomputed from them is compared
with the RSSSF table before anything is published.
"""
import csv, json, os, re, sys
import d2parse as P

SRC = '/workspace/src'
DATA = '/workspace/site/data'

ALIASES = {
    'Man City': 'Manchester City', 'Man United': 'Manchester United',
    'QPR': 'Queens Park Rangers', 'Wolves': 'Wolverhampton Wanderers',
    'Newcastle': 'Newcastle United', 'Norwich': 'Norwich City',
    'West Brom': 'West Bromwich Albion', 'West Ham': 'West Ham United',
    'Tottenham': 'Tottenham Hotspur', 'Stoke': 'Stoke City',
    'Swansea': 'Swansea City', 'Wigan': 'Wigan Athletic',
    'Bolton': 'Bolton Wanderers', 'Blackburn': 'Blackburn Rovers',
    'Ath Bilbao': 'Athletic de Bilbao', 'Ath Madrid': 'Atletico de Madrid',
    'Betis': 'Real Betis Balompie (Sevilla)', 'Espanol': 'RCD Espanyol (Barcelona)',
    'La Coruna': 'RC Deportivo (La Coruna)', 'Mallorca': 'RCD Mallorca (Palma de M.)',
    'Osasuna': 'CA Osasuna (Pamplona)', 'Sociedad': 'Real Sociedad (San Sebastian)',
    'Santander': 'Racing de Santander', 'Sevilla': 'Sevilla FC', 'Valencia': 'Valencia CF',
    'Villarreal': 'Villarreal CF', 'Zaragoza': 'Real Zaragoza', 'Granada': 'Granada CF',
    'Levante': 'Levante UD (Valencia)', 'Getafe': 'Getafe CF', 'Malaga': 'Malaga CF',
    'Barcelona': 'FC Barcelona', 'Sp Gijon': 'Sporting de Gijon',
    'Vallecano': 'Rayo Vallecano', 'Celta': 'Celta Vigo', 'Elche': 'Elche CF',    'Almeria': 'UD Almeria', 'Hercules': 'Hercules CF (Alicante)', 'Dep. La Coruna': 'RC Deportivo (La Coruna)',
}


def fold(s):
    import unicodedata
    s = unicodedata.normalize('NFKD', s)
    return ''.join(c for c in s if not unicodedata.combining(c))


def norm(s):
    return P.norm(s)


def build(csv_path, table, aliases_extra=None):
    aliases = dict(ALIASES)
    if aliases_extra:
        aliases.update(aliases_extra)
    names = [t['team'] for t in table]
    known = {}
    for n in names:
        known[norm(n)] = n
        known[fold(norm(n))] = n

    def resolve(raw):
        raw = aliases.get(raw, raw)
        k = norm(raw)
        if k in known:
            return known[k]
        if fold(k) in known:
            return known[fold(k)]
        cand = [n for n in names if k and (k in norm(n).split() or norm(n).startswith(k))]
        if len(cand) == 1:
            return cand[0]
        cand2 = [n for n in names if k and k.split()[0] in norm(n).split()]
        if len(cand2) == 1:
            return cand2[0]
        return raw

    rows = list(csv.DictReader(open(csv_path, encoding='utf-8-sig')))
    results, unmatched = [], set()
    for r in rows:
        h, a = resolve(r['HomeTeam']), resolve(r['AwayTeam'])
        for x, raw in ((h, r['HomeTeam']), (a, r['AwayTeam'])):
            if x not in names:
                unmatched.add(raw)
        results.append((h, a, int(r['FTHG']), int(r['FTAG']), r['Date']))
    teams = [t['team'] for t in table]
    grid = {'teams': teams, 'rows': []}
    for h in teams:
        row = []
        for a in teams:
            if a == h:
                continue
            m = next((x for x in results if x[0] == h and x[1] == a), None)
            row.append((m[2], m[3]) if m else (0, 0))
        grid['rows'].append(row)
    return results, grid, unmatched


def main(csv_name, table_json, out_json, aliases_extra=None):
    table = json.load(open(os.path.join(DATA, table_json)))
    if isinstance(table, dict):
        table = table['table']
    results, grid, unmatched = build(os.path.join(SRC, csv_name), table)
    calc, bad = P.check_table(table, [(h, a, hs, as_) for h, a, hs, as_, _ in results], 'x')
    print('results', len(results), 'unmatched names', sorted(unmatched))
    print('table mismatches', len(bad), bad[:4])
    json.dump({'table': table, 'rounds': [], 'grid': grid, 'results': results},
              open(os.path.join(DATA, out_json), 'w'), indent=1, ensure_ascii=False)
    print('wrote', out_json)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], sys.argv[3])
