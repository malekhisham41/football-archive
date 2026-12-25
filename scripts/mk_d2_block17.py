p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON17_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON17_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2016-17.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2016-17.html"),
  ("La Liga", "Spain", "Club names in the source do not resolve yet", "mapped", ""),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2016-17.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2016-17.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2016-17.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2016-17.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2016-17.html"),
  ("CAF Champions League 2017", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2017 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2017():
    d2_season_page(dict(
        out='season-2016-17.html', page_title='Season 2016/17 — Anno Zero',
        season_label='2016/17', season_num='2016<em>/17</em>',
        sub='The seventeenth season &#183; every competition from the source',
        facts=[('Competitions open', '7 of 10'), ('Premier League', 'Chelsea &#183; 93 pts'),
               ('Opened', '13 August 2016'), ('Final day', '21 May 2017')],
        comps=SEASON17_COMPS, table_file='', club_prefix='pl2017-',
        stand='Seven of the ten competitions are open. La Liga for this season is held back: the source writes two different clubs with the same short name, so its table cannot be recomputed until that is resolved, and printing it now would put one club&#8217;s record on another.',
        src=d2_src('2016/17'), foot_src=d2_src('2016/17')))


def build_pages_2017():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2017.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2017_rounds.json'), 'w'), indent=1)
    build_pl_season('2016/17', 'pl2017_rounds.json', 'pl2017_table.json', 'premier-league-2016-17',
                    'season-2016-17.html', '13 August 2016', '21 May 2017', 'Chelsea')
    d2_table_only(dict(
        file='eg2016-17.json', out='egyptian-premier-league-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Egyptian Premier League 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is one round short',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2016/17')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2016/17 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2016/17 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2017.json', out='fa-cup-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='FA Cup 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 4 November 2016 &#8212; 27 May 2017',
        facts=[('Winner', 'Arsenal'), ('Final', '2&#8211;1 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '27 May 2017')],
        final_meta='Wembley Stadium, London &#183; 27 May 2017',
        lede='Arsenal won the 2017 FA Cup 2&#8211;1 against Chelsea at Wembley, Aaron Ramsey scoring the winner on 79 minutes.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2016/17 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2017.json', out='league-cup-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='League Cup 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 9 August 2016 &#8212; 26 February 2017',
        facts=[('Winner', 'Manchester United'), ('Final', '3&#8211;2 v Southampton'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '26 February 2017')],
        final_meta='Wembley Stadium, London &#183; 26 February 2017',
        lede='Manchester United won the 2017 League Cup 3&#8211;2 against Southampton at Wembley, Zlatan Ibrahimovic scoring the winner in the 87th minute.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2016/17 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2016-17.json', out='copa-del-rey-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Copa del Rey 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 31 August 2016 &#8212; 27 May 2017',
        facts=[('Winner', 'Barcelona'), ('Final', '3&#8211;1 v Deportivo Alav&#233;s'),
               ('Venue', 'Estadio Vicente Calder&#243;n, Madrid'), ('Date', '27 May 2017')],
        final_meta='Estadio Vicente Calder&#243;n, Madrid &#183; 27 May 2017',
        lede='Barcelona won the 2017 Copa del Rey 3&#8211;1 against Alav&#233;s in Madrid, Lionel Messi, Neymar and Paco Alcacer scoring.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2016/17 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2017.json', out='champions-league-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Champions League 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 28 June 2016 &#8212; 3 June 2017',
        facts=[('Winner', 'Real Madrid'), ('Final', '4&#8211;1 v Juventus'),
               ('Venue', 'Millennium Stadium, Cardiff'), ('Date', '3 June 2017')],
        final_meta='Millennium Stadium, Cardiff &#183; 3 June 2017',
        lede='Real Madrid won the 2017 Champions League 4&#8211;1 against Juventus in Cardiff, Cristiano Ronaldo scoring twice.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2016/17 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2017.json', out='europa-league-2016-17.html', season_page='season-2016-17.html',
        season_label='2016/17', page_title='Europa League 2016/17 — Anno Zero', foot_src=d2_src('2016/17'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 30 June 2016 &#8212; 24 May 2017',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;0 v Ajax'),
               ('Venue', 'Friends Arena, Solna'), ('Date', '24 May 2017')],
        final_meta='Friends Arena, Solna &#183; 24 May 2017',
        lede='Manchester United won the 2017 Europa League 2&#8211;0 against Ajax in Stockholm, Paul Pogba and Henrikh Mkhitaryan scoring.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and compared with the source. The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2016/17 European competitions. Single source.'))


build_season_2017(); build_pages_2017()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016}')
open(p, 'w').write(s)
print('inserted 2016/17 block')
