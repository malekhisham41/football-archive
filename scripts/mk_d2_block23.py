p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON23_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON23_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2022-23.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2022-23.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2022-23.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2022-23.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2022-23.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2022-23.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2022-23.html"),
  ("Europa League", "Europe", "Play-off round to the final", "open", "c/europa-league-2022-23.html"),
  ("CAF Champions League 2023", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations", "Africa", "No edition fell inside this season", "mapped", ""),
]


def build_season_2023():
    d2_season_page(dict(
        out='season-2022-23.html', page_title='Season 2022/23 — Anno Zero',
        season_label='2022/23', season_num='2022<em>/23</em>',
        sub='The twenty-third season &#183; a World Cup in the middle of it',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 89 pts'),
               ('Opened', '5 August 2022'), ('Final day', '28 May 2023')],
        comps=SEASON23_COMPS, table_file='', club_prefix='pl2023-',
        stand='Eight of the ten competitions are open. The league season broke for the World Cup in Qatar in November and December, which the source dates show. No Africa Cup of Nations fell inside this season: the 2021 edition had been played in early 2022 and the next is in early 2024.',
        src=d2_src('2022/23'), foot_src=d2_src('2022/23')))


def build_pages_2023():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2023.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2023_rounds.json'), 'w'), indent=1)
    build_pl_season('2022/23', 'pl2023_rounds.json', 'pl2023_table.json', 'premier-league-2022-23',
                    'season-2022-23.html', '5 August 2022', '28 May 2023', 'Manchester City')
    build_la_liga_season('2022/23', 'es2022-23.json', 'la-liga-2022-23', 'season-2022-23.html',
                         'Barcelona &#183; 88 pts', '12 August 2022 &#8212; 4 June 2023')
    d2_table_only(dict(
        file='eg2022-23.json', out='egyptian-premier-league-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Egyptian Premier League 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2022/23')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2022/23 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2022/23 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2023.json', out='fa-cup-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='FA Cup 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 4 November 2022 &#8212; 3 June 2023',
        facts=[('Winner', 'Manchester City'), ('Final', '2&#8211;1 v Manchester United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '3 June 2023')],
        final_meta='Wembley Stadium, London &#183; 3 June 2023',
        lede='Manchester City won the 2023 FA Cup 2&#8211;1 against Manchester United at Wembley, Ilkay Gundogan scoring after 12 seconds and again on 51 minutes.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2022/23 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2023.json', out='league-cup-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='League Cup 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 2 August 2022 &#8212; 26 February 2023',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;0 v Newcastle United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '26 February 2023')],
        final_meta='Wembley Stadium, London &#183; 26 February 2023',
        lede='Manchester United won the 2023 League Cup 2&#8211;0 against Newcastle United at Wembley, Casemiro and Marcus Rashford scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2022/23 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2022-23.json', out='copa-del-rey-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Copa del Rey 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 19 October 2022 &#8212; 6 May 2023',
        facts=[('Winner', 'Real Madrid'), ('Final', '2&#8211;1 v CA Osasuna'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '6 May 2023')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 6 May 2023',
        lede='Real Madrid won the 2023 Copa del Rey 2&#8211;1 against Osasuna in Seville, Rodrygo scoring twice.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2022/23 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2023.json', out='champions-league-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Champions League 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 21 June 2022 &#8212; 10 June 2023',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;0 v Internazionale'),
               ('Venue', 'Atat&#252;rk Olympic Stadium, Istanbul'), ('Date', '10 June 2023')],
        final_meta='Atat&#252;rk Olympic Stadium, Istanbul &#183; 10 June 2023',
        lede='Manchester City won the 2023 Champions League 1&#8211;0 against Internazionale in Istanbul, Rodri scoring on 68 minutes.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2022/23 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2023.json', out='europa-league-2022-23.html', season_page='season-2022-23.html',
        season_label='2022/23', page_title='Europa League 2022/23 — Anno Zero', foot_src=d2_src('2022/23'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Play-off round, eight groups and the knockout &#183; 18 August 2022 &#8212; 31 May 2023',
        facts=[('Winner', 'Sevilla FC'), ('Final', '1&#8211;1 after extra time, 4&#8211;1 on penalties v AS Roma'),
               ('Venue', 'Pusk&#225;s Ar&#233;na, Budapest'), ('Date', '31 May 2023')],
        final_meta='Pusk&#225;s Ar&#233;na, Budapest &#183; 31 May 2023',
        lede='Sevilla won the 2023 Europa League on penalties after a 1&#8211;1 draw with Roma in Budapest, the shoot-out finishing 4&#8211;1.',
        titles={'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie the source carries for this season&#8217;s Europa League, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. As in 2021/22 the earliest qualifying rounds sit in the Conference League, and the source&#8217;s Europa League section starts at the play-off round; those earlier rounds are not claimed here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2022/23 European competitions. Single source.'))


build_season_2023(); build_pages_2023()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022}')
open(p, 'w').write(s)
print('inserted 2022/23 block')
