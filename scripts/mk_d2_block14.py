p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON14_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON14_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2013-14.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2013-14.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2013-14.html"),
  ("Egyptian Premier League", "Egypt", "Partial source", "open", "c/egyptian-premier-league-2013-14.html"),
  ("FA Cup", "England", "149 matches &#183; first round to the final", "open", "c/fa-cup-2013-14.html"),
  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2013-14.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2013-14.html"),
  ("Europa League", "Europe", "12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2013-14.html"),
  ("CAF Champions League 2014", "Africa", "In build", "mapped", ""),
  ("Africa Cup of Nations 2015 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2014():
    d2_season_page(dict(
        out='season-2013-14.html', page_title='Season 2013/14 — Anno Zero',
        season_label='2013/14', season_num='2013<em>/14</em>',
        sub='The fourteenth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 86 pts'),
               ('Opened', '17 August 2013'), ('Final day', '11 May 2014')],
        comps=SEASON14_COMPS, table_file='', club_prefix='pl2014-',
        stand='Eight of the ten competitions are open, with the full round-by-round record for the Premier League and La Liga. The Egyptian file for this season carries only part of the match list, so that page says what it holds rather than printing an incomplete table.',
        src=d2_src('2013/14'), foot_src=d2_src('2013/14')))


def build_pages_2014():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2014.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2014_rounds.json'), 'w'), indent=1)
    build_pl_season('2013/14', 'pl2014_rounds.json', 'pl2014_table.json', 'premier-league-2013-14',
                    'season-2013-14.html', '17 August 2013', '11 May 2014', 'Manchester City')
    build_la_liga_season('2013/14', 'es2013-14.json', 'la-liga-2013-14', 'season-2013-14.html',
                         'Atl&#233;tico Madrid &#183; 90 pts', '17 August 2013 &#8212; 18 May 2014')
    d2_gap_page(dict(
        out='egyptian-premier-league-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Egyptian Premier League 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Partial source &#183; the file carries part of the match list and an incomplete table',
        facts=[('Status', 'Partial source'), ('Matches in the source', '226'), ('Table', 'Not printed')],
        note='The RSSSF file for the 2013/14 Egyptian season carries part of the match list and a table with only two rows in it, so this page prints no table rather than an incomplete one. The results that are in the source are on the source page; a fuller Egyptian source is needed before this season can be shown properly.',
        src='RSSSF archive of the 2013/14 Egyptian season. Single source, and incomplete for this season.'))
    d2_cup(dict(
        file='facup2014.json', out='fa-cup-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='FA Cup 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='149 matches &#183; first round to the final &#183; 8 November 2013 &#8212; 17 May 2014',
        facts=[('Winner', 'Arsenal'), ('Final', '3&#8211;2 after extra time v Hull City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '17 May 2014'), ('Matches', '149')],
        final_meta='Wembley Stadium, London &#183; 17 May 2014',
        lede='Arsenal won the 2014 FA Cup 3&#8211;2 after extra time against Hull City at Wembley, coming back from two goals down inside the first nine minutes, Aaron Ramsey scoring the winner in the 109th minute.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2013/14 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2014.json', out='league-cup-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='League Cup 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='93 matches &#183; first round to the final &#183; 5 August 2013 &#8212; 2 March 2014',
        facts=[('Winner', 'Manchester City'), ('Final', '3&#8211;1 v Sunderland'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '2 March 2014'), ('Matches', '93')],
        final_meta='Wembley Stadium, London &#183; 2 March 2014',
        lede='Manchester City won the 2014 League Cup 3&#8211;1 against Sunderland at Wembley, coming from behind with goals from Yaya Toure, Aleksandar Kolarov and Jesus Navas.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2013/14 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2013-14.json', out='copa-del-rey-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Copa del Rey 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 4 September 2013 &#8212; 16 April 2014',
        facts=[('Winner', 'Real Madrid'), ('Final', '2&#8211;1 v Barcelona'),
               ('Venue', 'Estadio Mestalla, Valencia'), ('Date', '16 April 2014')],
        final_meta='Estadio Mestalla, Valencia &#183; 16 April 2014',
        lede='Real Madrid won the 2014 Copa del Rey 2&#8211;1 against Barcelona at Mestalla, Gareth Bale scoring the winner on 85 minutes.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2013/14 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2014.json', out='champions-league-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Champions League 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 2 July 2013 &#8212; 24 May 2014',
        facts=[('Winner', 'Real Madrid'), ('Final', '4&#8211;1 after extra time v Atl&#233;tico Madrid'),
               ('Venue', 'Est&#225;dio da Luz, Lisboa'), ('Date', '24 May 2014')],
        final_meta='Est&#225;dio da Luz, Lisboa &#183; 24 May 2014',
        lede='Real Madrid won the 2014 Champions League 4&#8211;1 after extra time against Atl&#233;tico Madrid in Lisbon, Sergio Ramos equalising in stoppage time before Bale, Marcelo and Ronaldo settled it.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2013/14 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2014.json', out='europa-league-2013-14.html', season_page='season-2013-14.html',
        season_label='2013/14', page_title='Europa League 2013/14 — Anno Zero', foot_src=d2_src('2013/14'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Qualifying rounds, twelve groups and the knockout &#183; 2 July 2013 &#8212; 14 May 2014',
        facts=[('Winner', 'Sevilla FC'), ('Final', '0&#8211;0, 4&#8211;2 on penalties v SL Benfica'),
               ('Venue', 'Juventus Stadium, Torino'), ('Date', '14 May 2014')],
        final_meta='Juventus Stadium, Torino &#183; 14 May 2014',
        lede='Sevilla won the 2014 Europa League on penalties after a goalless final with Benfica in Turin, the shoot-out finishing 4&#8211;2.',
        titles={'First Qualifying Phase': 'First qualifying round', 'Second Qualifying Phase': 'Second qualifying round',
                'Third Qualifying Phase': 'Third qualifying round', 'First Round': 'Play-off round',
                'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Qualifying Phase', 'Second Qualifying Phase', 'Third Qualifying Phase', 'First Round', 'GROUP',
               'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round, labelled that way here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2013/14 European competitions. Single source.'))


build_season_2014(); build_pages_2014()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012}', 'OPEN |= {2010, 2011, 2012, 2013}')
open(p, 'w').write(s)
print('inserted 2013/14 block')
