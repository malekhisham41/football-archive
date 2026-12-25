p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON13_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON13_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2012-13.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2012-13.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2012-13.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2012-13.html"),
  ("FA Cup", "England", "156 matches &#183; first round to the final", "open", "c/fa-cup-2012-13.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2012-13.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2012-13.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2012-13.html"),
  ("CAF Champions League 2013", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2013 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2013():
    d2_season_page(dict(
        out='season-2012-13.html', page_title='Season 2012/13 — Anno Zero',
        season_label='2012/13', season_num='2012<em>/13</em>',
        sub='The thirteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester United &#183; 89 pts'),
               ('Opened', '18 August 2012'), ('Final day', '19 May 2013')],
        comps=SEASON13_COMPS, table_file='', club_prefix='pl2013-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2012/13'), foot_src=d2_src('2012/13')))


def build_pages_2013():
    build_pl_season('2012/13', 'pl2013.json', 'pl2013_table.json', 'premier-league-2012-13',
                    'season-2012-13.html', '18 August 2012', '19 May 2013', 'Manchester United')
    build_la_liga_season('2012/13', 'es2012-13.json', 'la-liga-2012-13', 'season-2012-13.html',
                         'Barcelona &#183; 100 pts', '18 August 2012 &#8212; 1 June 2013')
    d2_table_only(dict(
        file='eg2012-13.json', out='egyptian-premier-league-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Egyptian Premier League 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source carries the table and part of the match list',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2012/13')],
        table_head='The final table', table_meta='As the source prints it',
        note='The source for this season carries the final table and only part of the match list, so the page shows the table and does not claim a complete round-by-round record. Where the match list is present it is on the source page.',
        src='The final table from the RSSSF archive of the 2012/13 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2013.json', out='fa-cup-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='FA Cup 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='156 matches &#183; first round to the final &#183; 2 November 2012 &#8212; 11 May 2013',
        facts=[('Winner', 'Wigan Athletic'), ('Final', '1&#8211;0 v Manchester City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '11 May 2013'), ('Matches', '156')],
        final_meta='Wembley Stadium, London &#183; 11 May 2013',
        lede='Wigan Athletic won the 2013 FA Cup 1&#8211;0 against Manchester City at Wembley, Ben Watson heading the winner in the 91st minute, days before the club was relegated.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2012/13 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2013.json', out='league-cup-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='League Cup 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 11 August 2012 &#8212; 24 February 2013',
        facts=[('Winner', 'Swansea City'), ('Final', '5&#8211;0 v Bradford City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '24 February 2013'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 24 February 2013',
        lede='Swansea City won the 2013 League Cup 5&#8211;0 against Bradford City at Wembley, the biggest final win in the competition&#8217;s history.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2012/13 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2012-13.json', out='copa-del-rey-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Copa del Rey 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 29 August 2012 &#8212; 17 May 2013',
        facts=[('Winner', 'Atl&#233;tico Madrid'), ('Final', '2&#8211;1 after extra time v Real Madrid'),
               ('Venue', 'Estadio Santiago Bernab&#233;u, Madrid'), ('Date', '17 May 2013')],
        final_meta='Estadio Santiago Bernab&#233;u, Madrid &#183; 17 May 2013',
        lede='Atl&#233;tico Madrid won the 2013 Copa del Rey 2&#8211;1 against Real Madrid after extra time at the Bernab&#233;u, Miranda scoring the winner in the 99th minute.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2012/13 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2013.json', out='champions-league-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Champions League 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 3 July 2012 &#8212; 25 May 2013',
        facts=[('Winner', 'Bayern M&#252;nchen'), ('Final', '2&#8211;1 v Borussia Dortmund'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 May 2013')],
        final_meta='Wembley Stadium, London &#183; 25 May 2013',
        lede='Bayern M&#252;nchen won the 2013 Champions League 2&#8211;1 against Borussia Dortmund at Wembley, Arjen Robben scoring the winner in the 89th minute.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2012/13 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2013.json', out='europa-league-2012-13.html', season_page='season-2012-13.html',
        season_label='2012/13', page_title='Europa League 2012/13 — Anno Zero', foot_src=d2_src('2012/13'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 3 July 2012 &#8212; 15 May 2013',
        facts=[('Winner', 'Chelsea'), ('Final', '2&#8211;1 v SL Benfica'),
               ('Venue', 'Amsterdam ArenA, Amsterdam'), ('Date', '15 May 2013')],
        final_meta='Amsterdam ArenA, Amsterdam &#183; 15 May 2013',
        lede='Chelsea won the 2013 Europa League 2&#8211;1 against Benfica in Amsterdam, Branislav Ivanovic heading the winner in the third minute of stoppage time.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2012/13 European competitions. Single source.'))


build_season_2013(); build_pages_2013()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011}', 'OPEN |= {2010, 2011, 2012}')
open(p, 'w').write(s)
print('inserted 2012/13 block')
