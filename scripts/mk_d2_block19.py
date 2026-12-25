p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON19_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON19_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2018-19.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2018-19.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2018-19.html"),
  ("Egyptian Premier League", "Egypt", "18 clubs &#183; 306 matches", "open", "c/egyptian-premier-league-2018-19.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2018-19.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2018-19.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2018-19.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2018-19.html"),
  ("CAF Champions League 2019", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2019 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2019():
    d2_season_page(dict(
        out='season-2018-19.html', page_title='Season 2018/19 — Anno Zero',
        season_label='2018/19', season_num='2018<em>/19</em>',
        sub='The nineteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 98 pts'),
               ('Opened', '10 August 2018'), ('Final day', '12 May 2019')],
        comps=SEASON19_COMPS, table_file='', club_prefix='pl2019-',
        stand='Eight of the ten competitions are open. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2018/19'), foot_src=d2_src('2018/19')))


def build_pages_2019():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2019.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2019_rounds.json'), 'w'), indent=1)
    build_pl_season('2018/19', 'pl2019_rounds.json', 'pl2019_table.json', 'premier-league-2018-19',
                    'season-2018-19.html', '10 August 2018', '12 May 2019', 'Manchester City')
    build_la_liga_season('2018/19', 'es2018-19.json', 'la-liga-2018-19', 'season-2018-19.html',
                         'Barcelona &#183; 87 pts', '17 August 2018 &#8212; 19 May 2019')
    _eg = _j.load(open(os.path.join(OUT, 'data', 'eg2018-19.json')))
    for _r2 in _eg['rounds']:
        for _m in _r2['matches']:
            _m['hg'] = _m.get('hg', _m.get('hs'))
            _m['ag'] = _m.get('ag', _m.get('as_'))
    _j.dump(_eg, open(os.path.join(OUT, 'data', 'eg2018-19b.json'), 'w'), indent=1, ensure_ascii=False)
    _ch = f"{_eg['table'][0]['team']} &#183; {_eg['table'][0]['pts']} pts"
    build_league_season('Egyptian<br>Premier League', 'Domestic &#183; Egypt', 'eg2018-19b.json',
                        'egyptian-premier-league-2018-19', 'season-2018-19.html', '2018/19',
                        _ch, 'August 2018 &#8212; May 2019',
                        'All 306 results and the final table from the RSSSF archive of the 2018/19 Egyptian season. One club in the source table, Nogoom al-Mostaqbal, has no matches in that file&#8217;s match list, so its row comes from the source table alone and the page says so. Single source for this season.')
    d2_cup(dict(
        file='facup2019.json', out='fa-cup-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='FA Cup 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 9 November 2018 &#8212; 18 May 2019',
        facts=[('Winner', 'Manchester City'), ('Final', '6&#8211;0 v Watford'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '18 May 2019')],
        final_meta='Wembley Stadium, London &#183; 18 May 2019',
        lede='Manchester City won the 2019 FA Cup 6&#8211;0 against Watford at Wembley, the joint biggest winning margin in a final, with two goals each from Raheem Sterling and Gabriel Jesus.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2018/19 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2019.json', out='league-cup-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='League Cup 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 14 August 2018 &#8212; 24 February 2019',
        facts=[('Winner', 'Manchester City'), ('Final', '0&#8211;0, won on penalties v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '24 February 2019')],
        final_meta='Wembley Stadium, London &#183; 24 February 2019',
        lede='Manchester City won the 2019 League Cup on penalties after a goalless final with Chelsea at Wembley.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2018/19 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2018-19.json', out='copa-del-rey-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='Copa del Rey 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 5 September 2018 &#8212; 25 May 2019',
        facts=[('Winner', 'Valencia CF'), ('Final', '2&#8211;1 v Barcelona'),
               ('Venue', 'Estadio Benito Villamar&#237;n, Sevilla'), ('Date', '25 May 2019')],
        final_meta='Estadio Benito Villamar&#237;n, Sevilla &#183; 25 May 2019',
        lede='Valencia won the 2019 Copa del Rey 2&#8211;1 against Barcelona in Seville, goals from Kevin Gameiro and Rodrigo.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2018/19 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2019.json', out='champions-league-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='Champions League 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 26 June 2018 &#8212; 1 June 2019',
        facts=[('Winner', 'Liverpool'), ('Final', '2&#8211;0 v Tottenham Hotspur'),
               ('Venue', 'Estadio Metropolitano, Madrid'), ('Date', '1 June 2019')],
        final_meta='Estadio Metropolitano, Madrid &#183; 1 June 2019',
        lede='Liverpool won the 2019 Champions League 2&#8211;0 against Tottenham Hotspur in Madrid, Mohamed Salah scoring a second-minute penalty and Divock Origi the second.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2018/19 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2019.json', out='europa-league-2018-19.html', season_page='season-2018-19.html',
        season_label='2018/19', page_title='Europa League 2018/19 — Anno Zero', foot_src=d2_src('2018/19'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 26 June 2018 &#8212; 29 May 2019',
        facts=[('Winner', 'Chelsea'), ('Final', '4&#8211;1 v Arsenal'),
               ('Venue', 'Baku Olympic Stadium, Baku'), ('Date', '29 May 2019')],
        final_meta='Baku Olympic Stadium, Baku &#183; 29 May 2019',
        lede='Chelsea won the 2019 Europa League 4&#8211;1 against Arsenal in Baku, Eden Hazard scoring twice.',
        titles={'Preliminary Round': 'Preliminary round', 'First Qualifying Phase': 'First qualifying round',
                'Second Qualifying Phase': 'Second qualifying round', 'Third Qualifying Phase': 'Third qualifying round',
                'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase',
               'First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2018/19 European competitions. Single source.'))


build_season_2019(); build_pages_2019()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018}')
open(p, 'w').write(s)
print('inserted 2018/19 block')
