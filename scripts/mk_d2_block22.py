p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON22_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON22_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2021-22.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2021-22.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2021-22.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2021-22.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2021-22.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2021-22.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2021-22.html"),
  ("Europa League", "Europe", "12 groups &#183; play-off round to the final", "open", "c/europa-league-2021-22.html"),
  ("CAF Champions League 2022", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2021 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2022():
    d2_season_page(dict(
        out='season-2021-22.html', page_title='Season 2021/22 — Anno Zero',
        season_label='2021/22', season_num='2021<em>/22</em>',
        sub='The twenty-second season &#183; the season the Conference League began',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 93 pts'),
               ('Opened', '13 August 2021'), ('Final day', '22 May 2022')],
        comps=SEASON22_COMPS, table_file='', club_prefix='pl2022-',
        stand='Eight of the ten competitions are open. UEFA added the Conference League this season, which changed how the Europa League qualifying rounds are laid out in the source; the Europa League page says where its record starts.',
        src=d2_src('2021/22'), foot_src=d2_src('2021/22')))


def build_pages_2022():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2022.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2022_rounds.json'), 'w'), indent=1)
    build_pl_season('2021/22', 'pl2022_rounds.json', 'pl2022_table.json', 'premier-league-2021-22',
                    'season-2021-22.html', '13 August 2021', '22 May 2022', 'Manchester City')
    build_la_liga_season('2021/22', 'es2021-22.json', 'la-liga-2021-22', 'season-2021-22.html',
                         'Real Madrid &#183; 86 pts', '13 August 2021 &#8212; 22 May 2022')
    d2_table_only(dict(
        file='eg2021-22.json', out='egyptian-premier-league-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Egyptian Premier League 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Zamalek'), ('Season', '2021/22')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2021/22 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2021/22 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2022.json', out='fa-cup-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='FA Cup 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 5 November 2021 &#8212; 14 May 2022',
        facts=[('Winner', 'Liverpool'), ('Final', '0&#8211;0 after extra time, won on penalties v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '14 May 2022')],
        final_meta='Wembley Stadium, London &#183; 14 May 2022',
        lede='Liverpool won the 2022 FA Cup on penalties after a goalless final with Chelsea at Wembley.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2021/22 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2022.json', out='league-cup-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='League Cup 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 31 July 2021 &#8212; 27 February 2022',
        facts=[('Winner', 'Liverpool'), ('Final', '0&#8211;0 after extra time, won on penalties v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '27 February 2022')],
        final_meta='Wembley Stadium, London &#183; 27 February 2022',
        lede='Liverpool won the 2022 League Cup on penalties after a goalless final with Chelsea at Wembley, the shoot-out finishing 11&#8211;10.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2021/22 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2021-22.json', out='copa-del-rey-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Copa del Rey 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 17 November 2021 &#8212; 23 April 2022',
        facts=[('Winner', 'Real Betis'), ('Final', '1&#8211;1 after extra time, won on penalties v Valencia CF'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '23 April 2022')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 23 April 2022',
        lede='Real Betis won the 2022 Copa del Rey on penalties after a 1&#8211;1 draw with Valencia in Seville.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2021/22 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2022.json', out='champions-league-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Champions League 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 22 June 2021 &#8212; 28 May 2022',
        facts=[('Winner', 'Real Madrid'), ('Final', '1&#8211;0 v Liverpool'),
               ('Venue', 'Stade de France, Saint-Denis'), ('Date', '28 May 2022')],
        final_meta='Stade de France, Saint-Denis &#183; 28 May 2022',
        lede='Real Madrid won the 2022 Champions League 1&#8211;0 against Liverpool in Paris, Vinicius Junior scoring on 59 minutes.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2021/22 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2022.json', out='europa-league-2021-22.html', season_page='season-2021-22.html',
        season_label='2021/22', page_title='Europa League 2021/22 — Anno Zero', foot_src=d2_src('2021/22'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Play-off round, twelve groups and the knockout &#183; 19 August 2021 &#8212; 18 May 2022',
        facts=[('Winner', 'Eintracht Frankfurt'), ('Final', '1&#8211;1 after extra time, 5&#8211;4 on penalties v Rangers'),
               ('Venue', 'Estadio Ram&#243;n S&#225;nchez-Pizju&#225;n, Sevilla'), ('Date', '18 May 2022')],
        final_meta='Estadio Ram&#243;n S&#225;nchez-Pizju&#225;n, Sevilla &#183; 18 May 2022',
        lede='Eintracht Frankfurt won the 2022 Europa League on penalties after a 1&#8211;1 draw with Rangers in Seville, the shoot-out finishing 5&#8211;4.',
        titles={'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie the source carries for this season&#8217;s Europa League, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. From this season UEFA moved the earliest qualifying rounds into the new Conference League, and the source&#8217;s Europa League section starts at the play-off round; the earlier rounds are not in this file and are not claimed here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2021/22 European competitions. Single source.'))


build_season_2022(); build_pages_2022()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021}')
open(p, 'w').write(s)
print('inserted 2021/22 block')
