p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON15_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON15_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2014-15.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2014-15.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2014-15.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2014-15.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2014-15.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2014-15.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2014-15.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2014-15.html"),
  ("CAF Champions League 2015", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2015 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2015():
    d2_season_page(dict(
        out='season-2014-15.html', page_title='Season 2014/15 — Anno Zero',
        season_label='2014/15', season_num='2014<em>/15</em>',
        sub='The fifteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Chelsea &#183; 87 pts'),
               ('Opened', '16 August 2014'), ('Final day', '24 May 2015')],
        comps=SEASON15_COMPS, table_file='', club_prefix='pl2015-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The Egyptian page carries the source&#8217;s final table with a note on its match list.',
        src=d2_src('2014/15'), foot_src=d2_src('2014/15')))


def build_pages_2015():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2015.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2015_rounds.json'), 'w'), indent=1)
    build_pl_season('2014/15', 'pl2015_rounds.json', 'pl2015_table.json', 'premier-league-2014-15',
                    'season-2014-15.html', '16 August 2014', '24 May 2015', 'Chelsea')
    build_la_liga_season('2014/15', 'es2014-15.json', 'la-liga-2014-15', 'season-2014-15.html',
                         'Barcelona &#183; 94 pts', '23 August 2014 &#8212; 23 May 2015')
    d2_table_only(dict(
        file='eg2014-15.json', out='egyptian-premier-league-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Egyptian Premier League 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; 20 clubs &#183; the source&#8217;s match list is incomplete',
        facts=[('Clubs', '20'), ('Champion', 'Zamalek'), ('Season', '2014/15')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2014/15 Egyptian season prints it. That file&#8217;s match list is incomplete, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2014/15 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2015.json', out='fa-cup-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='FA Cup 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 7 November 2014 &#8212; 30 May 2015',
        facts=[('Winner', 'Arsenal'), ('Final', '4&#8211;0 v Aston Villa'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '30 May 2015')],
        final_meta='Wembley Stadium, London &#183; 30 May 2015',
        lede='Arsenal won the 2015 FA Cup 4&#8211;0 against Aston Villa at Wembley, Theo Walcott, Alexis Sanchez, Per Mertesacker and Olivier Giroud scoring.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2014/15 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2015.json', out='league-cup-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='League Cup 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 11 August 2014 &#8212; 1 March 2015',
        facts=[('Winner', 'Chelsea'), ('Final', '2&#8211;0 v Tottenham Hotspur'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 March 2015')],
        final_meta='Wembley Stadium, London &#183; 1 March 2015',
        lede='Chelsea won the 2015 League Cup 2&#8211;0 against Tottenham Hotspur at Wembley, John Terry and Diego Costa scoring.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2014/15 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2014-15.json', out='copa-del-rey-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Copa del Rey 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 3 September 2014 &#8212; 30 May 2015',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Athletic Bilbao'),
               ('Venue', 'Camp Nou, Barcelona'), ('Date', '30 May 2015')],
        final_meta='Camp Nou, Barcelona &#183; 30 May 2015',
        lede='Barcelona won the 2015 Copa del Rey 3&#8211;1 against Athletic Bilbao at the Camp Nou, Lionel Messi scoring twice and Neymar once.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2014/15 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2015.json', out='champions-league-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Champions League 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 1 July 2014 &#8212; 6 June 2015',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Juventus'),
               ('Venue', 'Olympiastadion, Berlin'), ('Date', '6 June 2015')],
        final_meta='Olympiastadion, Berlin &#183; 6 June 2015',
        lede='Barcelona won the 2015 Champions League 3&#8211;1 against Juventus in Berlin, Rakitic, Suarez and Neymar scoring.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2014/15 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2015.json', out='europa-league-2014-15.html', season_page='season-2014-15.html',
        season_label='2014/15', page_title='Europa League 2014/15 — Anno Zero', foot_src=d2_src('2014/15'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 1 July 2014 &#8212; 27 May 2015',
        facts=[('Winner', 'Sevilla FC'), ('Final', '3&#8211;2 v Dnipro Dnipropetrovsk'),
               ('Venue', 'Stadion Narodowy, Warszawa'), ('Date', '27 May 2015')],
        final_meta='Stadion Narodowy, Warszawa &#183; 27 May 2015',
        lede='Sevilla won the 2015 Europa League 3&#8211;2 against Dnipro Dnipropetrovsk in Warsaw, Carlos Bacca scoring twice.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2014/15 European competitions. Single source.'))


build_season_2015(); build_pages_2015()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013}', 'OPEN |= {2010, 2011, 2012, 2013, 2014}')
open(p, 'w').write(s)
print('inserted 2014/15 block')
