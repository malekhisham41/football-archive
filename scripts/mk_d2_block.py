p = '/workspace/site/build.py'
s = open(p).read()

anchor = 'if __name__ == "__main__":'
assert anchor in s
assert 'd2pages.py' not in s

block = '''
# ---------------------------------------------------------------- decade two (2010/11 - 2019/20)
exec(compile(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts', 'd2pages.py')).read(),
             'd2pages.py', 'exec'))

OPEN |= {2010}

SEASON11_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 380 results", "open", "c/premier-league-2010-11.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2010-11.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2010-11.html"),
  ("Egyptian Premier League", "Egypt", "16 clubs &#183; final table", "open", "c/egyptian-premier-league-2010-11.html"),
  ("FA Cup", "England", "150 matches &#183; first round to the final", "open", "c/fa-cup-2010-11.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2010-11.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2010-11.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2010-11.html"),
  ("CAF Champions League 2011", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2012 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2011():
    d2_season_page(dict(
        out='season-2010-11.html', page_title='Season 2010/11 — Anno Zero',
        season_label='2010/11', season_num='2010<em>/11</em>',
        sub='The eleventh season &#183; every competition from the source',
        facts=[('Competitions open', '9 of 10'), ('Premier League', 'Manchester United &#183; 80 pts'),
               ('Opened', '13 August 2010'), ('Final day', '22 May 2011')],
        comps=SEASON11_COMPS, table_file='pl2011_table.json', club_prefix='pl2011-',
        stand='Nine of the ten competitions are open: every result the sources carry, every table recomputed from those results. The CAF Champions League and the Africa Cup of Nations follow.',
        src=d2_src('2010/11'), foot_src=d2_src('2010/11')))


def build_pages_2011():
    d2_pl_grid(dict(
        file='pl2011.json', out='premier-league-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Premier League 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        sub='20 clubs &#183; 380 matches &#183; 13 August 2010 &#8212; 22 May 2011',
        facts=[('Clubs', '20'), ('Matches', '380, all present'), ('Champions', 'Manchester United &#183; 80 pts'),
               ('Opened', '13 August 2010'), ('Final day', '22 May 2011')],
        note='All 380 results and the final table, recomputed here from those results and equal to the source&#8217;s own table. The source prints this season as a results grid with only the first nine rounds in round-by-round form, so match dates and scorers are carried for those nine rounds and not for the rest; the grid gives every scoreline. Not carried: attendances and watch links.',
        src='Every result and the final table from the RSSSF archive of the 2010/11 English season. Single source.'))
    build_la_liga_season('2010/11', 'es2010-11.json', 'la-liga-2010-11', 'season-2010-11.html',
                         'Barcelona &#183; 96 pts', '28 August 2010 &#8212; 21 May 2011')
    build_league_season('Egyptian<br>Premier League', 'Domestic &#183; Egypt', 'eg2010-11.json',
                        'egyptian-premier-league-2010-11', 'season-2010-11.html', '2010/11',
                        'Al-Ahly &#183; 61 pts', 'August 2010 &#8212; July 2011',
                        'The final table from the RSSSF archive of the 2010/11 Egyptian season. The source carries no match results for this season, only the table, so the page shows the table and says so rather than inventing a round-by-round record.')
    d2_cup(dict(
        file='facup2011.json', out='fa-cup-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='FA Cup 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='150 matches &#183; first round to the final &#183; 6 November 2010 &#8212; 14 May 2011',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;0 v Stoke City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '14 May 2011'), ('Matches', '150')],
        final_meta='Wembley Stadium, London &#183; 14 May 2011',
        lede='Manchester City won the 2011 FA Cup 1&#8211;0 against Stoke City at Wembley, Yaya Tour&#233; scoring on 74 minutes. It was their first major trophy since 1976.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2010/11 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2011.json', out='league-cup-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='League Cup 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 9 August 2010 &#8212; 27 February 2011',
        facts=[('Winner', 'Birmingham City'), ('Final', '2&#8211;1 v Arsenal'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '27 February 2011'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 27 February 2011',
        lede='Birmingham City won the 2011 League Cup 2&#8211;1 against Arsenal at Wembley, Obafemi Martins scoring the winner in the 89th minute after Robin van Persie had equalised Nikola Zigic&#8217;s opener.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2010/11 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2010-11.json', out='copa-del-rey-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Copa del Rey 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 21 August 2010 &#8212; 20 April 2011',
        facts=[('Winner', 'Real Madrid'), ('Final', '1&#8211;0 after extra time v Barcelona'),
               ('Venue', 'Estadio Mestalla, Valencia'), ('Date', '20 April 2011')],
        final_meta='Estadio Mestalla, Valencia &#183; 20 April 2011',
        lede='Real Madrid won the 2011 Copa del Rey 1&#8211;0 against Barcelona after extra time at Mestalla, Cristiano Ronaldo heading the only goal on 102 minutes.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with scorers where the source gives them and extra time and penalties as recorded. Not carried: lineups except the final, attendances and video.',
        src='Every result, date and scorer from the RSSSF archive of the 2010/11 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2011.json', out='champions-league-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Champions League 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 29 June 2010 &#8212; 28 May 2011',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Manchester United'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '28 May 2011')],
        final_meta='Wembley Stadium, London &#183; 28 May 2011',
        lede='Barcelona won the 2011 Champions League 3&#8211;1 against Manchester United at Wembley, Pedro, Lionel Messi and David Villa scoring after Wayne Rooney had equalised.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2010/11 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2011.json', out='europa-league-2010-11.html', season_page='season-2010-11.html',
        season_label='2010/11', page_title='Europa League 2010/11 — Anno Zero', foot_src=d2_src('2010/11'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 1 July 2010 &#8212; 18 May 2011',
        facts=[('Winner', 'FC Porto'), ('Final', '1&#8211;0 v SC Braga'),
               ('Venue', 'Aviva Stadium, Dublin'), ('Date', '18 May 2011')],
        final_meta='Aviva Stadium, Dublin &#183; 18 May 2011',
        lede='FC Porto won the 2011 Europa League 1&#8211;0 against SC Braga in Dublin, Radamel Falcao heading the only goal on 44 minutes.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2010/11 European competitions. Single source.'))


build_season_2011(); build_pages_2011()
'''

s = s.replace(anchor, block + anchor, 1)
open(p, 'w').write(s)
print('inserted decade-two block')
