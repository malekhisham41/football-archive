p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON12_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON12_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 380 results", "open", "c/premier-league-2011-12.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2011-12.html"),
  ("La Liga", "Spain", "20 clubs &#183; 380 results", "open", "c/la-liga-2011-12.html"),
  ("Egyptian Premier League", "Egypt", "Season abandoned in February 2012", "open", "c/egyptian-premier-league-2011-12.html"),
  ("FA Cup", "England", "151 matches &#183; first round to the final", "open", "c/fa-cup-2011-12.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2011-12.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2011-12.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2011-12.html"),
  ("CAF Champions League 2012", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2012 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2012():
    d2_season_page(dict(
        out='season-2011-12.html', page_title='Season 2011/12 — Anno Zero',
        season_label='2011/12', season_num='2011<em>/12</em>',
        sub='The twelfth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 89 pts'),
               ('Opened', '13 August 2011'), ('Final day', '13 May 2012')],
        comps=SEASON12_COMPS, table_file='', club_prefix='pl2012-',
        stand='Eight of the ten competitions are open. The Egyptian league of this season was abandoned in February 2012 after the Port Said disaster, so its page carries the table as it stood at abandonment and says so. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2011/12'), foot_src=d2_src('2011/12')))


def build_pages_2012():
    d2_pl_grid(dict(
        file='pl2012.json', out='premier-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Premier League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        sub='20 clubs &#183; 380 matches &#183; 13 August 2011 &#8212; 13 May 2012',
        facts=[('Clubs', '20'), ('Matches', '380, all present'), ('Champions', 'Manchester City &#183; 89 pts'),
               ('Opened', '13 August 2011'), ('Final day', '13 May 2012')],
        note='All 380 results and the final table, recomputed here from those results and equal to the RSSSF table. The RSSSF file for this season carries the table and the cups but no Premier League match list, so the results come from the football-data.co.uk season file; the two agree on the table. Match dates are in that file and are not carried here; scorers are not in it either. Not carried: attendances and watch links.',
        src='Final table from the RSSSF archive of the 2011/12 English season; results from the football-data.co.uk 2011/12 file. Two sources, and the table recomputed from the results matches the RSSSF table.'))
    d2_pl_grid(dict(
        file='es2011-12.json', out='la-liga-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='La Liga 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Domestic &#183; Spain', title='La<br>Liga',
        sub='20 clubs &#183; 380 matches &#183; 21 August 2011 &#8212; 13 May 2012',
        facts=[('Clubs', '20'), ('Matches', '380, all present'), ('Champions', 'Real Madrid &#183; 100 pts'),
               ('Opened', '21 August 2011'), ('Final day', '13 May 2012')],
        note='All 380 results and the final table, recomputed here from those results and equal to the RSSSF table. The RSSSF file for this season carries the table and the Copa del Rey but no La Liga match list, so the results come from the football-data.co.uk season file; the two agree on the table. Scorers are not in that file. Not carried: attendances and watch links.',
        src='Final table from the RSSSF archive of the 2011/12 Spanish season; results from the football-data.co.uk 2011/12 file. Two sources, and the table recomputed from the results matches the RSSSF table.'))
    d2_table_only(dict(
        file='eg2011-12.json', out='egyptian-premier-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Egyptian Premier League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Season abandoned in February 2012 &#183; table at abandonment',
        facts=[('Clubs', '19'), ('Status', 'Abandoned'), ('Leader', 'Haras al-Hodoud &#183; 37 pts'),
               ('Games played', '14 to 17, uneven')],
        table_head='The table at abandonment',
        table_meta='As the source prints it &#183; clubs had played between 14 and 17 matches',
        note='The 2011/12 Egyptian Premier League was abandoned in February 2012 after the Port Said stadium disaster, with the season barely half played. The source carries only this table, no match results, and the clubs had played an unequal number of games, so no champion is recorded and no result list is claimed. Nothing here is reconstructed.',
        src='The table at abandonment from the RSSSF archive of the 2011/12 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2012.json', out='fa-cup-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='FA Cup 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='151 matches &#183; first round to the final &#183; 11 November 2011 &#8212; 5 May 2012',
        facts=[('Winner', 'Chelsea'), ('Final', '2&#8211;1 v Liverpool'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '5 May 2012'), ('Matches', '151')],
        final_meta='Wembley Stadium, London &#183; 5 May 2012',
        lede='Chelsea won the 2012 FA Cup 2&#8211;1 against Liverpool at Wembley, Ramires and Didier Drogba scoring before Andy Carroll pulled one back.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2011/12 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2012.json', out='league-cup-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='League Cup 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 9 August 2011 &#8212; 26 February 2012',
        facts=[('Winner', 'Liverpool'), ('Final', '2&#8211;2 after extra time, 3&#8211;2 on penalties v Cardiff City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '26 February 2012'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 26 February 2012',
        lede='Liverpool won the 2012 League Cup on penalties after a 2&#8211;2 draw with Cardiff City at Wembley, the shoot-out finishing 3&#8211;2.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2011/12 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2011-12.json', out='copa-del-rey-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Copa del Rey 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 31 August 2011 &#8212; 25 May 2012',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Estadio Vicente Calder&#243;n, Madrid'), ('Date', '25 May 2012')],
        final_meta='Estadio Vicente Calder&#243;n, Madrid &#183; 25 May 2012',
        lede='Barcelona won the 2012 Copa del Rey 3&#8211;0 against Athletic Bilbao in Madrid, Pedro scoring twice and Lionel Messi once.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2011/12 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2012.json', out='champions-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Champions League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 28 June 2011 &#8212; 19 May 2012',
        facts=[('Winner', 'Chelsea'), ('Final', '1&#8211;1 after extra time, 4&#8211;3 on penalties v Bayern M&#252;nchen'),
               ('Venue', 'Allianz Arena, M&#252;nchen'), ('Date', '19 May 2012')],
        final_meta='Allianz Arena, M&#252;nchen &#183; 19 May 2012',
        lede='Chelsea won the 2012 Champions League on penalties after a 1&#8211;1 draw with Bayern M&#252;nchen in Munich, Didier Drogba equalising in the 89th minute and scoring the decisive penalty.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2011/12 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2012.json', out='europa-league-2011-12.html', season_page='season-2011-12.html',
        season_label='2011/12', page_title='Europa League 2011/12 — Anno Zero', foot_src=d2_src('2011/12'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 30 June 2011 &#8212; 9 May 2012',
        facts=[('Winner', 'Atl&#233;tico Madrid'), ('Final', '3&#8211;0 v Athletic Bilbao'),
               ('Venue', 'Arena Na&#539;ional&#259;, Bucure&#537;ti'), ('Date', '9 May 2012')],
        final_meta='Arena Na&#539;ional&#259;, Bucure&#537;ti &#183; 9 May 2012',
        lede='Atl&#233;tico Madrid won the 2012 Europa League 3&#8211;0 against Athletic Bilbao in Bucharest, Radamel Falcao scoring twice and Diego once.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2011/12 European competitions. Single source.'))


build_season_2012(); build_pages_2012()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010}', 'OPEN |= {2010, 2011}')
open(p, 'w').write(s)
print('inserted 2011/12 block')
