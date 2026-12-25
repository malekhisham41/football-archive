p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON20_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON20_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2019-20.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2019-20.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2019-20.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2019-20.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2019-20.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2019-20.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2019-20.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2019-20.html"),
  ("CAF Champions League 2020", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations", "Africa", "No edition fell inside this season", "mapped", ""),
]


def build_season_2020():
    d2_season_page(dict(
        out='season-2019-20.html', page_title='Season 2019/20 — Anno Zero',
        season_label='2019/20', season_num='2019<em>/20</em>',
        sub='The twentieth season &#183; the season the pandemic interrupted',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Liverpool &#183; 99 pts'),
               ('Opened', '9 August 2019'), ('Final day', '26 July 2020')],
        comps=SEASON20_COMPS, table_file='', club_prefix='pl2020-',
        stand='Eight of the ten competitions are open. The season was suspended in March 2020 and finished behind closed doors in the summer, which the source dates reflect. No Africa Cup of Nations fell inside it: the 2019 edition had finished before it began and the 2021 edition was pushed to 2022.',
        src=d2_src('2019/20'), foot_src=d2_src('2019/20')))


def build_pages_2020():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2020.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2020_rounds.json'), 'w'), indent=1)
    build_pl_season('2019/20', 'pl2020_rounds.json', 'pl2020_table.json', 'premier-league-2019-20',
                    'season-2019-20.html', '9 August 2019', '26 July 2020', 'Liverpool')
    build_la_liga_season('2019/20', 'es2019-20.json', 'la-liga-2019-20', 'season-2019-20.html',
                         'Real Madrid &#183; 87 pts', '16 August 2019 &#8212; 19 July 2020')
    d2_table_only(dict(
        file='eg2019-20.json', out='egyptian-premier-league-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Egyptian Premier League 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is one round short',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2019/20')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2019/20 Egyptian season prints it. The match list in that file is one round short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2019/20 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2020.json', out='fa-cup-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='FA Cup 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 8 November 2019 &#8212; 1 August 2020',
        facts=[('Winner', 'Arsenal'), ('Final', '2&#8211;1 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 August 2020')],
        final_meta='Wembley Stadium, London &#183; 1 August 2020',
        lede='Arsenal won the 2020 FA Cup 2&#8211;1 against Chelsea behind closed doors at Wembley, Pierre-Emerick Aubameyang scoring twice.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The competition was suspended in March 2020 and finished in the summer. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2019/20 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2020.json', out='league-cup-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='League Cup 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 6 August 2019 &#8212; 1 March 2020',
        facts=[('Winner', 'Manchester City'), ('Final', '2&#8211;1 v Aston Villa'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 March 2020')],
        final_meta='Wembley Stadium, London &#183; 1 March 2020',
        lede='Manchester City won the 2020 League Cup 2&#8211;1 against Aston Villa at Wembley, the last major English final played with a full crowd before the pandemic.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2019/20 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2019-20.json', out='copa-del-rey-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Copa del Rey 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 13 November 2019 &#8212; 3 April 2021',
        facts=[('Winner', 'Real Sociedad'), ('Final', '1&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '3 April 2021')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 3 April 2021',
        lede='Real Sociedad won the delayed 2020 Copa del Rey 1&#8211;0 against Athletic Bilbao in Seville, Mikel Oyarzabal scoring the only goal from the penalty spot.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The final was postponed by the pandemic and played in April 2021. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2019/20 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2020.json', out='champions-league-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Champions League 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and a knockout finished in Lisbon &#183; 25 June 2019 &#8212; 23 August 2020',
        facts=[('Winner', 'Bayern M&#252;nchen'), ('Final', '1&#8211;0 v Paris Saint-Germain'),
               ('Venue', 'Est&#225;dio da Luz, Lisboa'), ('Date', '23 August 2020')],
        final_meta='Est&#225;dio da Luz, Lisboa &#183; 23 August 2020',
        lede='Bayern M&#252;nchen won the 2020 Champions League 1&#8211;0 against Paris Saint-Germain in Lisbon, Kingsley Coman scoring on 59 minutes. The last eight were played as a single-venue knockout after the pandemic stopped the competition in March.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. From the quarter-finals on the ties were single matches in Lisbon, which the source records as one leg. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2019/20 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2020.json', out='europa-league-2019-20.html', season_page='season-2019-20.html',
        season_label='2019/20', page_title='Europa League 2019/20 — Anno Zero', foot_src=d2_src('2019/20'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and a knockout finished in Germany &#183; 27 June 2019 &#8212; 21 August 2020',
        facts=[('Winner', 'Sevilla FC'), ('Final', '3&#8211;2 v Internazionale'),
               ('Venue', 'RheinEnergieStadion, K&#246;ln'), ('Date', '21 August 2020')],
        final_meta='RheinEnergieStadion, K&#246;ln &#183; 21 August 2020',
        lede='Sevilla won the 2020 Europa League 3&#8211;2 against Internazionale in Cologne, Romelu Lukaku scoring the decisive own goal. The last eight were played as single matches in Germany.',
        titles={'Preliminary Round': 'Preliminary round', 'First Qualifying Phase': 'First qualifying round',
                'Second Qualifying Phase': 'Second qualifying round', 'Third Qualifying Phase': 'Third qualifying round',
                'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase',
               'First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. From the quarter-finals on the ties were single matches in Germany, which the source records as one leg. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2019/20 European competitions. Single source.'))


build_season_2020(); build_pages_2020()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019}')
open(p, 'w').write(s)
print('inserted 2019/20 block')
