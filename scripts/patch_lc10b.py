import json, re
p = '/workspace/site/data/leagcup2010.json'
d = json.load(open(p))
ALIAS = {
 'Accrington': 'Accrington Stanley', 'Aldershot': 'Aldershot Town', 'Birmingham': 'Birmingham City',
 'Bolton': 'Bolton Wanderers', 'Bradford': 'Bradford City', 'Brighton': 'Brighton & Hove Albion',
 'Bristol C': 'Bristol City', 'Bristol R': 'Bristol Rovers', 'Burton': 'Burton Albion',
 'Cardiff': 'Cardiff City', 'Carlisle': 'Carlisle United', 'Charlton': 'Charlton Athletic',
 'Cheltenham': 'Cheltenham Town', 'Colchester': 'Colchester United', 'Coventry': 'Coventry City',
 'Crewe': 'Crewe Alexandra', 'Crystal P': 'Crystal Palace', 'Dagenham & R': 'Dagenham & Redbridge',
 'Derby': 'Derby County', 'Doncaster': 'Doncaster Rovers', 'Exeter': 'Exeter City',
 'Grimsby': 'Grimsby Town', 'Hartlepool': 'Hartlepool United', 'Hereford': 'Hereford United',
 'Huddersfield': 'Huddersfield Town', 'Hull': 'Hull City', 'Ipswich': 'Ipswich Town',
 'Leeds': 'Leeds United', 'Leicester': 'Leicester City', 'Leyton': 'Leyton Orient',
 'Lincoln': 'Lincoln City', 'Macclesfield': 'Macclesfield Town', 'Milton Keynes': 'Milton Keynes Dons',
 'Newcastle': 'Newcastle United', 'Northampton': 'Northampton Town', 'Norwich': 'Norwich City',
 'Nottingham': 'Nottingham Forest', 'Notts C': 'Notts County', 'Oldham': 'Oldham Athletic',
 'Peterborough': 'Peterborough United', 'Plymouth': 'Plymouth Argyle', 'Preston': 'Preston North End',
 'QPR': 'Queens Park Rangers', 'Rotherham': 'Rotherham United', 'Scunthorpe': 'Scunthorpe United',
 'Sheffield U': 'Sheffield United', 'Sheffield W': 'Sheffield Wednesday', 'Shrewsbury': 'Shrewsbury Town',
 'Southend': 'Southend United', 'Stockport': 'Stockport County', 'Stoke': 'Stoke City',
 'Swansea': 'Swansea City', 'Swindon': 'Swindon Town', 'Torquay': 'Torquay United',
 'Tottenham': 'Tottenham Hotspur', 'Tranmere': 'Tranmere Rovers', 'WBA': 'West Bromwich Albion',
 'West Ham': 'West Ham United', 'Wigan': 'Wigan Athletic', 'Wolverhampton': 'Wolverhampton Wanderers',
 'Wycombe': 'Wycombe Wanderers', 'Yeovil': 'Yeovil Town', 'Manchester U': 'Manchester United',
 'Manchester C': 'Manchester City', 'Blackburn': 'Blackburn Rovers',
}
for r in d:
    for m in r['matches']:
        for k in ('h', 'a'):
            nm = re.sub(r'\s*\[.*$', '', m[k]).strip()
            m[k] = ALIAS.get(nm, nm)
json.dump(d, open(p, 'w'), indent=1)
names = sorted({m[k] for r in d for m in r['matches'] for k in ('h', 'a')})
print(len(names))
print([n for n in names if len(n) < 8])
