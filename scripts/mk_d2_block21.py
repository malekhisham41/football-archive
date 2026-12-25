p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON21_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON21_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2020-21.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2020-21.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2020-21.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2020-21.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2020-21.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2020-21.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2020-21.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2020-21.html"),
  ("CAF Champions League 2021", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2021 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2021():
    d2_season_page(dict(
        out='season-2020-21.html', page_title='Season 2020/21 — Anno Zero',
        season_label='2020/21', season_num='2020<em>/21</em>',
        sub='The twenty-first season &#183; almost all of it behind closed doors',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 86 pts'),
               ('Opened', '12 September 2020'), ('Final day', '23 May 2021')],
        comps=SEASON21_COMPS, table_file='', club_prefix='pl2021-',
        stand='Eight of the ten competitions are open. Most of this season was played without crowds, and the European qualifying rounds were single matches rather than two legs, which the European pages show as the source records them.',
        src=d2_src('2020/21'), foot_src=d2_src('2020/21')))


def build_pages_2021():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2021.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2021_rounds.json'), 'w'), indent=1)
    build_pl_season('2020/21', 'pl2021_rounds.json', 'pl2021_table.json', 'premier-league-2020-21',
                    'season-2020-21.html', '12 September 2020', '23 May 2021', 'Manchester City')
    build_la_liga_season('2020/21', 'es2020-21.json', 'la-liga-2020-21', 'season-2020-21.html',
                         'Atl&#233;tico Madrid &#183; 86 pts', '12 September 2020 &#8212; 23 May 2021')
    d2_table_only(dict(
        file='eg2020-21.json', out='egyptian-premier-league-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Egyptian Premier League 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Zamalek'), ('Season', '2020/21')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2020/21 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2020/21 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2021.json', out='fa-cup-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='FA Cup 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='123 matches &#183; first round to the final &#183; 6 November 2020 &#8212; 15 May 2021',
        facts=[('Winner', 'Leicester City'), ('Final', '1&#8211;0 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '15 May 2021'), ('Matches', '123')],
        final_meta='Wembley Stadium, London &#183; 15 May 2021',
        lede='Leicester City won the 2021 FA Cup 1&#8211;0 against Chelsea at Wembley, Youri Tielemans scoring on 63 minutes in front of a reduced crowd.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2020/21 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2021.json', out='league-cup-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='League Cup 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='90 matches &#183; first round to the final &#183; 29 August 2020 &#8212; 25 April 2021',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;0 v Tottenham Hotspur'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 April 2021'), ('Matches', '90')],
        final_meta='Wembley Stadium, London &#183; 25 April 2021',
        lede='Manchester City won the 2021 League Cup 1&#8211;0 against Tottenham Hotspur at Wembley, Aymeric Laporte heading the only goal on 82 minutes.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2020/21 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2020-21.json', out='copa-del-rey-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Copa del Rey 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 11 November 2020 &#8212; 17 April 2021',
        facts=[('Winner', 'Barcelona'), ('Final', '4&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '17 April 2021')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 17 April 2021',
        lede='Barcelona won the 2021 Copa del Rey 4&#8211;0 against Athletic Bilbao in Seville, Lionel Messi scoring twice.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2020/21 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2021.json', out='champions-league-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Champions League 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 8 August 2020 &#8212; 29 May 2021',
        facts=[('Winner', 'Chelsea'), ('Final', '1&#8211;0 v Manchester City'),
               ('Venue', 'Est&#225;dio do Drag&#227;o, Porto'), ('Date', '29 May 2021')],
        final_meta='Est&#225;dio do Drag&#227;o, Porto &#183; 29 May 2021',
        lede='Chelsea won the 2021 Champions League 1&#8211;0 against Manchester City in Porto, Kai Havertz scoring on 42 minutes.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The qualifying rounds in this season were single matches, which the source records as one leg. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2020/21 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2021.json', out='europa-league-2020-21.html', season_page='season-2020-21.html',
        season_label='2020/21', page_title='Europa League 2020/21 — Anno Zero', foot_src=d2_src('2020/21'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 18 August 2020 &#8212; 26 May 2021',
        facts=[('Winner', 'Villarreal CF'), ('Final', '1&#8211;1 after extra time, 11&#8211;10 on penalties v Manchester United'),
               ('Venue', 'Stadion Energa, Gda&#324;sk'), ('Date', '26 May 2021')],
        final_meta='Stadion Energa, Gda&#324;sk &#183; 26 May 2021',
        lede='Villarreal won the 2021 Europa League on penalties after a 1&#8211;1 draw with Manchester United in Gdansk, the shoot-out finishing 11&#8211;10.',
        titles={'Preliminary Round': 'Preliminary round', 'First Qualifying Phase': 'First qualifying round',
                'Second Qualifying Phase': 'Second qualifying round', 'Third Qualifying Phase': 'Third qualifying round',
                'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase',
               'First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The qualifying rounds in this season were single matches, which the source records as one leg. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2020/21 European competitions. Single source.'))


build_season_2021(); build_pages_2021()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020}')
open(p, 'w').write(s)
print('inserted 2020/21 block')
