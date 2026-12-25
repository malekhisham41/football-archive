p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON16_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON16_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2015-16.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2015-16.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2015-16.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2015-16.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2015-16.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2015-16.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2015-16.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2015-16.html"),
  ("CAF Champions League 2016", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2017 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2016():
    d2_season_page(dict(
        out='season-2015-16.html', page_title='Season 2015/16 — Anno Zero',
        season_label='2015/16', season_num='2015<em>/16</em>',
        sub='The sixteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Leicester City &#183; 81 pts'),
               ('Opened', '8 August 2015'), ('Final day', '15 May 2016')],
        comps=SEASON16_COMPS, table_file='', club_prefix='pl2016-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The Egyptian page carries the source&#8217;s final table with a note on its match list.',
        src=d2_src('2015/16'), foot_src=d2_src('2015/16')))


def build_pages_2016():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2016.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2016_rounds.json'), 'w'), indent=1)
    build_pl_season('2015/16', 'pl2016_rounds.json', 'pl2016_table.json', 'premier-league-2015-16',
                    'season-2015-16.html', '8 August 2015', '15 May 2016', 'Leicester City')
    build_la_liga_season('2015/16', 'es2015-16.json', 'la-liga-2015-16', 'season-2015-16.html',
                         'Barcelona &#183; 91 pts', '21 August 2015 &#8212; 15 May 2016')
    d2_table_only(dict(
        file='eg2015-16.json', out='egyptian-premier-league-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Egyptian Premier League 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is one round short',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2015/16')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2015/16 Egyptian season prints it. The match list in that file is one round short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2015/16 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2016.json', out='fa-cup-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='FA Cup 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 6 November 2015 &#8212; 21 May 2016',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;1 after extra time v Crystal Palace'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '21 May 2016')],
        final_meta='Wembley Stadium, London &#183; 21 May 2016',
        lede='Manchester United won the 2016 FA Cup 2&#8211;1 after extra time against Crystal Palace at Wembley, Jesse Lingard scoring the winner in the 110th minute.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2015/16 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2016.json', out='league-cup-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='League Cup 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 11 August 2015 &#8212; 28 February 2016',
        facts=[('Winner', 'Manchester City'), ('Final', '1&#8211;1 after extra time, 3&#8211;1 on penalties v Liverpool'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '28 February 2016')],
        final_meta='Wembley Stadium, London &#183; 28 February 2016',
        lede='Manchester City won the 2016 League Cup on penalties after a 1&#8211;1 draw with Liverpool at Wembley, the shoot-out finishing 3&#8211;1.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2015/16 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2015-16.json', out='copa-del-rey-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Copa del Rey 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 2 September 2015 &#8212; 22 May 2016',
        facts=[('Winner', 'Barcelona'), ('Final', '2&#8211;0 after extra time v Sevilla FC'),
               ('Venue', 'Estadio Vicente Calder&#243;n, Madrid'), ('Date', '22 May 2016')],
        final_meta='Estadio Vicente Calder&#243;n, Madrid &#183; 22 May 2016',
        lede='Barcelona won the 2016 Copa del Rey 2&#8211;0 after extra time against Sevilla in Madrid, Jordi Alba and Neymar scoring in the second period of extra time.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2015/16 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2016.json', out='champions-league-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Champions League 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 30 June 2015 &#8212; 28 May 2016',
        facts=[('Winner', 'Real Madrid'), ('Final', '1&#8211;1 after extra time, 5&#8211;3 on penalties v Atl&#233;tico Madrid'),
               ('Venue', 'San Siro, Milano'), ('Date', '28 May 2016')],
        final_meta='San Siro, Milano &#183; 28 May 2016',
        lede='Real Madrid won the 2016 Champions League on penalties after a 1&#8211;1 draw with Atl&#233;tico Madrid in Milan, Cristiano Ronaldo scoring the decisive penalty.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. Where the source&#8217;s own table disagrees with its results, the page says so on the group phase heading rather than quietly correcting it. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2015/16 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2016.json', out='europa-league-2015-16.html', season_page='season-2015-16.html',
        season_label='2015/16', page_title='Europa League 2015/16 — Anno Zero', foot_src=d2_src('2015/16'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 30 June 2015 &#8212; 18 May 2016',
        facts=[('Winner', 'Sevilla FC'), ('Final', '3&#8211;1 v Liverpool'),
               ('Venue', 'Sankt Jakob Park, Basel'), ('Date', '18 May 2016')],
        final_meta='Sankt Jakob Park, Basel &#183; 18 May 2016',
        lede='Sevilla won the 2016 Europa League 3&#8211;1 against Liverpool in Basel, coming from behind with goals from Kevin Gameiro and two from Coke.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2015/16 European competitions. Single source.'))


build_season_2016(); build_pages_2016()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015}')
open(p, 'w').write(s)
print('inserted 2015/16 block')
