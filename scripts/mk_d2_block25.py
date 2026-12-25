p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON25_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON25_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2024-25.html"),
  ("Champions League", "Europe", "League phase &#183; knockout from the play-off round", "open", "c/champions-league-2024-25.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2024-25.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2024-25.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2024-25.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2024-25.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2024-25.html"),
  ("Europa League", "Europe", "League phase &#183; knockout from the play-off round", "open", "c/europa-league-2024-25.html"),
  ("CAF Champions League 2025", "Africa", "Source not yet found", "mapped", ""),
  ("Africa Cup of Nations", "Africa", "No edition fell inside this season", "mapped", ""),
]


def build_season_2025():
    d2_season_page(dict(
        out='season-2024-25.html', page_title='Season 2024/25 — Anno Zero',
        season_label='2024/25', season_num='2024<em>/25</em>',
        sub='The twenty-fifth season &#183; the first with UEFA&#8217;s league phase',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Liverpool &#183; 84 pts'),
               ('Opened', '16 August 2024'), ('Final day', '25 May 2025')],
        comps=SEASON25_COMPS, table_file='', club_prefix='pl2025-',
        stand='Eight of the ten competitions are open. UEFA replaced the Champions League and Europa League group phases with a single league table this season; the source lays the competition out round by round from the qualifying rounds to the final, and the European pages here follow it and say where the league phase sits.',
        src=d2_src('2024/25'), foot_src=d2_src('2024/25')))


def build_pages_2025():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2025.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2025_rounds.json'), 'w'), indent=1)
    build_pl_season('2024/25', 'pl2025_rounds.json', 'pl2025_table.json', 'premier-league-2024-25',
                    'season-2024-25.html', '16 August 2024', '25 May 2025', 'Liverpool')
    build_la_liga_season('2024/25', 'es2024-25.json', 'la-liga-2024-25', 'season-2024-25.html',
                         'Barcelona &#183; 88 pts', '15 August 2024 &#8212; 25 May 2025')
    d2_table_only(dict(
        file='eg2024-25.json', out='egyptian-premier-league-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Egyptian Premier League 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Pyramids FC'), ('Season', '2024/25')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2024/25 Egyptian season prints it. The match list in that file covers only part of the season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2024/25 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2025.json', out='fa-cup-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='FA Cup 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 1 November 2024 &#8212; 17 May 2025',
        facts=[('Winner', 'Crystal Palace'), ('Final', '1&#8211;0 v Manchester City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '17 May 2025')],
        final_meta='Wembley Stadium, London &#183; 17 May 2025',
        lede='Crystal Palace won the 2025 FA Cup 1&#8211;0 against Manchester City at Wembley, Eberechi Eze scoring on 16 minutes for the club&#8217;s first major trophy.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2025.json', out='league-cup-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='League Cup 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 13 August 2024 &#8212; 16 March 2025',
        facts=[('Winner', 'Newcastle United'), ('Final', '2&#8211;1 v Liverpool'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '16 March 2025')],
        final_meta='Wembley Stadium, London &#183; 16 March 2025',
        lede='Newcastle United won the 2025 League Cup 2&#8211;1 against Liverpool at Wembley, Dan Burn and Alexander Isak scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2024-25.json', out='copa-del-rey-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Copa del Rey 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 9 October 2024 &#8212; 26 April 2025',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;2 v Real Madrid'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '26 April 2025')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 26 April 2025',
        lede='Barcelona won the 2025 Copa del Rey 3&#8211;2 against Real Madrid in Seville, Jules Kounde scoring the winner in extra time.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2025.json', out='champions-league-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Champions League 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds and the knockout, the first season of the league phase &#183; 9 July 2024 &#8212; 31 May 2025',
        facts=[('Winner', 'Paris Saint-Germain'), ('Final', '5&#8211;0 v Internazionale'),
               ('Venue', 'Allianz Arena, M&#252;nchen'), ('Date', '31 May 2025')],
        final_meta='Allianz Arena, M&#252;nchen &#183; 31 May 2025',
        lede='Paris Saint-Germain won the 2025 Champions League 5&#8211;0 against Internazionale in Munich, the biggest winning margin in a final.',
        titles={'Qualifying Phase 1': 'First qualifying round', 'Qualifying Phase 2': 'Second qualifying round',
                'Qualifying Phase 3': 'Third qualifying round', 'Qualifying Phase 4': 'Play-off round',
                'Intermediate Round': 'Knockout play-off round', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, as the source records them. UEFA replaced the group phase with a single 36-club league table this season: the source does not print that table as a set of groups, so the page carries no group phase and does not invent one. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2025.json', out='europa-league-2024-25.html', season_page='season-2024-25.html',
        season_label='2024/25', page_title='Europa League 2024/25 — Anno Zero', foot_src=d2_src('2024/25'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds and the knockout, the first season of the league phase &#183; 11 July 2024 &#8212; 21 May 2025',
        facts=[('Winner', 'Tottenham Hotspur'), ('Final', '1&#8211;0 v Manchester United'),
               ('Venue', 'San Mam&#233;s, Bilbao'), ('Date', '21 May 2025')],
        final_meta='San Mam&#233;s, Bilbao &#183; 21 May 2025',
        lede='Tottenham Hotspur won the 2025 Europa League 1&#8211;0 against Manchester United in Bilbao, Brennan Johnson scoring on 42 minutes.',
        titles={'Qualifying Phase 1': 'First qualifying round', 'Qualifying Phase 2': 'Second qualifying round',
                'Qualifying Phase 3': 'Third qualifying round', 'Qualifying Phase 4': 'Play-off round',
                'Intermediate Round': 'Knockout play-off round', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, as the source records them. As in the Champions League, the group phase became a single league table this season and the source does not print it as groups, so the page carries none and does not invent one. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2024/25 European competitions. Single source.'))


build_season_2025(); build_pages_2025()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024}')
open(p, 'w').write(s)
print('inserted 2024/25 block')
