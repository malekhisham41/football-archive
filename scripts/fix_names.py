"""Make match-row club names match the table's own club names, across every league file.

The old season parsers kept the short names the match lists use ("Mallorca", "Atlético",
"Madrid") while the tables use the full names ("RCD Mallorca (Palma de M.)",
"Atlético de Madrid", "Real Madrid CF"). That broke the club links and the crests on those
rows and left the tables unable to recompute. This maps every match-row name onto its
table name, and strips bracketed notes that leaked into a name.
"""
import json, glob, os, re, difflib
import d2parse as P

DATA = '/workspace/site/data'
OVERRIDES = {
    'Madrid': 'Real Madrid CF', 'Atlético': 'Atlético de Madrid', 'Atletico': 'Atlético de Madrid',
    'Mallorca': 'RCD Mallorca (Palma de M.)', 'Racing': 'Racing de Santander',
    'Recreativo': 'Recreativo Huelva', 'Espanyol': 'RCD Espanyol (Barcelona)',
    'Espanayol': 'RCD Espanyol (Barcelona)', 'Sevilla': 'Sevilla FC', 'Barcelona': 'FC Barcelona',
    'Athletic': 'Athletic de Bilbao', 'Sociedad': 'Real Sociedad (San Sebastián)',
    'Deportivo': 'RC Deportivo (La Coruña)', 'Sporting': 'Sporting de Gijón',
    'Osasuna': 'CA Osasuna (Pamplona)', 'Almería': 'UD Almería', 'Zaragoza': 'Real Zaragoza',
    'Valencia': 'Valencia CF', 'Villarreal': 'Villarreal CF', 'Málaga': 'Málaga CF',
    'Betis': 'Real Betis Balompié (Sevilla)', 'Albacete': 'Albacete Balompié',
    'Murcia': 'Real Murcia CF', 'Getafe': 'Getafe CF', 'Levante': 'Levante UD (Valencia)',
    'Celta': 'Celta Vigo', 'Numancia': 'CD Numancia (Soria)', 'Hércules': 'Hércules CF (Alicante)',
    'Tenerife': 'CD Tenerife', 'Xerez': 'Xerez CD', 'Valladolid': 'Real Valladolid',
    'Tottenham': 'Tottenham Hotspur', 'West Ham': 'West Ham United', 'Newcastle': 'Newcastle United',
    'Manchester C': 'Manchester City', 'Manchester U': 'Manchester United',
    'WBA': 'West Bromwich Albion', 'West Brom': 'West Bromwich Albion',
    'Wolverhampton': 'Wolverhampton Wanderers', 'Bolton': 'Bolton Wanderers',
    'Blackburn': 'Blackburn Rovers', 'Wigan': 'Wigan Athletic', 'Stoke': 'Stoke City',
    'Charlton': 'Charlton Athletic', 'Birmingham': 'Birmingham City', 'Sunderland': 'Sunderland',
    'Portsmouth': 'Portsmouth', 'Middlesbrough': 'Middlesbrough', 'Fulham': 'Fulham',
    'Ahly': 'Al-Ahly (Cairo)', 'Zamalek': 'Zamalek (Cairo)', 'Ismaily': 'Ismaily (Ismailiya)',
    'Masry': 'Al-Masry (Port Said)', 'ENPPI': 'ENPPI (Cairo)', 'Petrojet': 'Petrojet',
    'Ittihad': 'Ittihad (Alexandria)', 'Shorta': 'Ittihad Al-Shorta', 'Gouna': 'Al-Gouna',
    'Haras Hodoud': 'Haras al-Hodoud (Alexandria)', 'Mokawloon': 'Mokawloon al-Arab (Cairo)',
    'Jaish': 'Al-Jaish (Cairo)', 'Intag Harby': 'Intag Harby', 'Semouha': 'Semouha',
    'Wadi Degla': 'Wadi Degla', 'Mansoura': 'Mansoura', 'Tersana': 'Al-Tersana',
    'QPR': 'Queens Park Rangers', 'Man City': 'Manchester City', 'Man United': 'Manchester United',
    'Newcastle': 'Newcastle United', 'Norwich': 'Norwich City', 'Stoke': 'Stoke City',
    'Swansea': 'Swansea City', 'Tottenham': 'Tottenham Hotspur', 'West Ham': 'West Ham United',
    'West Brom': 'West Bromwich Albion', 'Wigan': 'Wigan Athletic', 'Bolton': 'Bolton Wanderers',
    'Blackburn': 'Blackburn Rovers', 'Cardiff': 'Cardiff City', 'Hull': 'Hull City',
    'Crystal Palace': 'Crystal Palace', 'Leicester': 'Leicester City',
}


def clean(name):
    return re.sub(r'\s*\[.*$', '', name or '').strip()


def main():
    changed = 0
    for fn in sorted(glob.glob(os.path.join(DATA, 'es2*.json')) + glob.glob(os.path.join(DATA, 'eg2*.json')) +
                     glob.glob(os.path.join(DATA, 'pl2*.json'))):
        base = os.path.basename(fn)
        if 'table' in base or 'personnel' in base:
            continue
        d = json.load(open(fn))
        if isinstance(d, dict) and 'grid' in d and 'table' not in d:
            continue
        rounds = d['rounds'] if isinstance(d, dict) else d
        table = d.get('table') if isinstance(d, dict) else None
        if not table:
            cand = fn.replace('.json', '_table.json')
            if os.path.exists(cand):
                t2 = json.load(open(cand))
                table = t2['table'] if isinstance(t2, dict) and 'table' in t2 else t2
        if not table:
            continue
        names = [t['team'] for t in table]
        norm = {P.norm(n): n for n in names}

        def resolve(raw):
            raw = clean(raw)
            if raw in names:
                return raw
            if raw in OVERRIDES and OVERRIDES[raw] in names:
                return OVERRIDES[raw]
            k = P.norm(raw)
            if k in norm:
                return norm[k]
            cand = [n for n in names if k and k in P.norm(n)]
            if cand:
                return sorted(cand, key=lambda n: (len(P.norm(n).split()), len(n)))[0]
            near = difflib.get_close_matches(raw, names, n=1, cutoff=0.55)
            if near:
                return near[0]
            return raw

        hit = 0
        for r in rounds:
            for m in (r.get('matches') or []):
                for k in ('h', 'a'):
                    if k in m and isinstance(m[k], str):
                        new = resolve(m[k])
                        if new != m[k]:
                            m[k] = new
                            hit += 1
        if hit:
            json.dump(d, open(fn, 'w'), indent=1, ensure_ascii=False)
            print(base, hit, 'names mapped')
            changed += hit
    print('total names mapped', changed)


if __name__ == '__main__':
    main()
