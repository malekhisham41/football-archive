p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON18_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON18_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2017-18.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2017-18.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2017-18.html"),
  ("Egyptian Premier League", "Egypt", "18 clubs &#183; 306 matches &#183; every result", "open", "c/egyptian-premier-league-2017-18.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2017-18.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2017-18.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2017-18.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2017-18.html"),
  ("CAF Champions League 2018", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2019 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2018():
    d2_season_page(dict(
        out='season-2017-18.html', page_title='Season 2017/18 — Anno Zero',
        season_label='2017/18', season_num='2017<em>/18</em>',
        sub='The eighteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 100 pts'),
               ('Opened', '11 August 2017'), ('Final day', '13 May 2018')],
        comps=SEASON18_COMPS, table_file='', club_prefix='pl2018-',
        stand='Eight of the ten competitions are open. The Egyptian league is open with all 306 results and its table recomputed from them. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2017/18'), foot_src=d2_src('2017/18')))


def build_pages_2018():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2018.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2018_rounds.json'), 'w'), indent=1)
    build_pl_season('2017/18', 'pl2018_rounds.json', 'pl2018_table.json', 'premier-league-2017-18',
                    'season-2017-18.html', '11 August 2017', '13 May 2018', 'Manchester City')
    build_la_liga_season('2017/18', 'es2017-18.json', 'la-liga-2017-18', 'season-2017-18.html',
                         'Barcelona &#183; 93 pts', '18 August 2017 &#8212; 20 May 2018')
    _eg = _j.load(open(os.path.join(OUT, 'data', 'eg2017-18.json')))
    _ch = f"{_eg['table'][0]['team']} &#183; {_eg['table'][0]['pts']} pts"
    build_league_season('Egyptian<br>Premier League', 'Domestic &#183; Egypt', 'eg2017-18.json',
                        'egyptian-premier-league-2017-18', 'season-2017-18.html', '2017/18',
                        _ch, 'September 2017 &#8212; May 2018',
                        'All 306 results, their dates and the final table from the RSSSF archive of the 2017/18 Egyptian season. The table here reconciles exactly with those results. Single source for this season.')
    d2_cup(dict(
        file='facup2018.json', out='fa-cup-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='FA Cup 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 3 November 2017 &#8212; 19 May 2018',
        facts=[('Winner', 'Chelsea'), ('Final', '1&#8211;0 v Manchester United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '19 May 2018')],
        final_meta='Wembley Stadium, London &#183; 19 May 2018',
        lede='Chelsea won the 2018 FA Cup 1&#8211;0 against Manchester United at Wembley, Eden Hazard scoring from the penalty spot on 22 minutes.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2017/18 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2018.json', out='league-cup-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='League Cup 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 8 August 2017 &#8212; 25 February 2018',
        facts=[('Winner', 'Manchester City'), ('Final', '3&#8211;0 v Arsenal'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 February 2018')],
        final_meta='Wembley Stadium, London &#183; 25 February 2018',
        lede='Manchester City won the 2018 League Cup 3&#8211;0 against Arsenal at Wembley, Sergio Aguero, Vincent Kompany and David Silva scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2017/18 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2017-18.json', out='copa-del-rey-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='Copa del Rey 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 30 August 2017 &#8212; 21 April 2018',
        facts=[('Winner', 'Barcelona'), ('Final', '5&#8211;0 v Sevilla FC'),
               ('Venue', 'Estadio Metropolitano, Madrid'), ('Date', '21 April 2018')],
        final_meta='Estadio Metropolitano, Madrid &#183; 21 April 2018',
        lede='Barcelona won the 2018 Copa del Rey 5&#8211;0 against Sevilla in Madrid, Luis Suarez scoring twice and Lionel Messi, Andres Iniesta and Philippe Coutinho once each.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2017/18 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2018.json', out='champions-league-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='Champions League 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 27 June 2017 &#8212; 26 May 2018',
        facts=[('Winner', 'Real Madrid'), ('Final', '3&#8211;1 v Liverpool'),
               ('Venue', 'Olimpiyskiy Stadium, Kyiv'), ('Date', '26 May 2018')],
        final_meta='Olimpiyskiy Stadium, Kyiv &#183; 26 May 2018',
        lede='Real Madrid won the 2018 Champions League 3&#8211;1 against Liverpool in Kyiv, Gareth Bale scoring twice after coming on as a substitute.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2017/18 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2018.json', out='europa-league-2017-18.html', season_page='season-2017-18.html',
        season_label='2017/18', page_title='Europa League 2017/18 — Anno Zero', foot_src=d2_src('2017/18'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 29 June 2017 &#8212; 16 May 2018',
        facts=[('Winner', 'Atl&#233;tico Madrid'), ('Final', '3&#8211;0 v Olympique Marseille'),
               ('Venue', 'Parc Olympique Lyonnais, Lyon'), ('Date', '16 May 2018')],
        final_meta='Parc Olympique Lyonnais, Lyon &#183; 16 May 2018',
        lede='Atl&#233;tico Madrid won the 2018 Europa League 3&#8211;0 against Marseille in Lyon, Antoine Griezmann scoring twice and Gabi once.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2017/18 European competitions. Single source.'))


build_season_2018(); build_pages_2018()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017}')
open(p, 'w').write(s)
print('inserted 2017/18 block')
