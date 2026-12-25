p = '/workspace/site/build.py'
s = open(p).read()
assert 'SEASON24_COMPS' not in s
anchor = 'if __name__ == "__main__":'
block = '''
SEASON24_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2023-24.html"),
  ("Champions League", "Europe", "8 groups &#183; knockout from the last 16", "open", "c/champions-league-2023-24.html"),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2023-24.html"),
  ("Egyptian Premier League", "Egypt", "Final table", "open", "c/egyptian-premier-league-2023-24.html"),
  ("FA Cup", "England", "First round to the final", "open", "c/fa-cup-2023-24.html"),
  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2023-24.html"),
  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2023-24.html"),
  ("Europa League", "Europe", "Play-off round to the final", "open", "c/europa-league-2023-24.html"),
  ("CAF Champions League 2024", "Africa", "Source not yet found", "mapped", ""),
  ("Africa Cup of Nations 2023 finals", "Africa", "In build", "mapped", ""),
]


def build_season_2024():
    d2_season_page(dict(
        out='season-2023-24.html', page_title='Season 2023/24 — Anno Zero',
        season_label='2023/24', season_num='2023<em>/24</em>',
        sub='The twenty-fourth season &#183; every competition from the source',
        facts=[('Competitions open', '8 of 10'), ('Premier League', 'Manchester City &#183; 91 pts'),
               ('Opened', '11 August 2023'), ('Final day', '19 May 2024')],
        comps=SEASON24_COMPS, table_file='', club_prefix='pl2024-',
        stand='Eight of the ten competitions are open. The Premier League table carries two points deductions this season, which the page states. The Africa Cup of Nations for this season was played in early 2024 and is queued, and no RSSSF file was found for the 2024 CAF Champions League.',
        src=d2_src('2023/24'), foot_src=d2_src('2023/24')))


def build_pages_2024():
    import json as _j
    _d = _j.load(open(os.path.join(OUT, 'data', 'pl2024.json')))
    _r = _d['rounds'] if isinstance(_d, dict) else _d
    _j.dump(_r, open(os.path.join(OUT, 'data', 'pl2024_rounds.json'), 'w'), indent=1)
    build_pl_season('2023/24', 'pl2024_rounds.json', 'pl2024_table.json', 'premier-league-2023-24',
                    'season-2023-24.html', '11 August 2023', '19 May 2024', 'Manchester City',
                    extra_note=' Everton&#8217;s row carries an eight-point deduction and Nottingham Forest&#8217;s a four-point deduction: their results give 48 and 36 points, and the table prints 40 and 32.')
    build_la_liga_season('2023/24', 'es2023-24.json', 'la-liga-2023-24', 'season-2023-24.html',
                         'Real Madrid &#183; 95 pts', '11 August 2023 &#8212; 26 May 2024')
    d2_table_only(dict(
        file='eg2023-24.json', out='egyptian-premier-league-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Egyptian Premier League 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Domestic &#183; Egypt', title='Egyptian<br>Premier League',
        sub='Final table &#183; the source&#8217;s match list is short of a full season',
        facts=[('Clubs', '18'), ('Champion', 'Al-Ahly'), ('Season', '2023/24')],
        table_head='The final table', table_meta='As the source prints it',
        note='The final table as the RSSSF archive of the 2023/24 Egyptian season prints it. The match list in that file is short of a full season, so the table cannot be recomputed from it here and the page does not claim a round-by-round record; a fuller Egyptian source is queued for this season.',
        src='The final table from the RSSSF archive of the 2023/24 Egyptian season. Single source.'))
    d2_cup(dict(
        file='facup2024.json', out='fa-cup-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='FA Cup 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='England &#183; FA Cup', title='FA<br>Cup',
        sub='First round to the final &#183; 3 November 2023 &#8212; 25 May 2024',
        facts=[('Winner', 'Manchester United'), ('Final', '2&#8211;1 v Manchester City'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 May 2024')],
        final_meta='Wembley Stadium, London &#183; 25 May 2024',
        lede='Manchester United won the 2024 FA Cup 2&#8211;1 against Manchester City at Wembley, Alejandro Garnacho and Kobbie Mainoo scoring in the first half.',
        note='Every tie from the first round to the final, with replays, extra time and penalty shoot-outs as the source records them. The source carries no goalscorers for this season&#8217;s FA Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2023/24 English season. Single source.'))
    d2_cup(dict(
        file='leagcup2024.json', out='league-cup-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='League Cup 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='England &#183; League Cup', title='League<br>Cup',
        sub='First round to the final &#183; 8 August 2023 &#8212; 25 February 2024',
        facts=[('Winner', 'Liverpool'), ('Final', '1&#8211;0 v Chelsea'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '25 February 2024')],
        final_meta='Wembley Stadium, London &#183; 25 February 2024',
        lede='Liverpool won the 2024 League Cup 1&#8211;0 against Chelsea at Wembley, Virgil van Dijk heading the winner in extra time.',
        note='Every tie from the first round to the final, the semi-finals over two legs, with extra time and penalties as the source records them. The source carries no goalscorers for this season&#8217;s League Cup, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2023/24 English season. Single source.'))
    d2_cup(dict(
        file='copadelrey2023-24.json', out='copa-del-rey-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Copa del Rey 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Spain &#183; Copa del Rey', title='Copa<br>del Rey',
        sub='First round to the final &#183; 11 October 2023 &#8212; 6 April 2024',
        facts=[('Winner', 'Athletic Bilbao'), ('Final', '1&#8211;1 after extra time, won on penalties v RCD Mallorca'),
               ('Venue', 'Estadio La Cartuja, Sevilla'), ('Date', '6 April 2024')],
        final_meta='Estadio La Cartuja, Sevilla &#183; 6 April 2024',
        lede='Athletic Bilbao won the 2024 Copa del Rey on penalties after a 1&#8211;1 draw with Mallorca in Seville.',
        note='Every tie from the first round to the final, two legs from the last 16 on, with extra time and penalties as recorded. The source carries no goalscorers for this season&#8217;s Copa, so the match rows show scores only. Not carried: lineups, attendances and video.',
        src='Every result and date from the RSSSF archive of the 2023/24 Spanish season. Single source.'))
    d2_euro(dict(
        file='cl2024.json', out='champions-league-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Champions League 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Europe &#183; Champions League', title='Champions<br>League',
        sub='Qualifying rounds, eight groups and the knockout &#183; 27 June 2023 &#8212; 1 June 2024',
        facts=[('Winner', 'Real Madrid'), ('Final', '2&#8211;0 v Borussia Dortmund'),
               ('Venue', 'Wembley Stadium, London'), ('Date', '1 June 2024')],
        final_meta='Wembley Stadium, London &#183; 1 June 2024',
        lede='Real Madrid won the 2024 Champions League 2&#8211;0 against Borussia Dortmund at Wembley, Dani Carvajal and Vinicius Junior scoring late.',
        titles={'Preliminary Round': 'Preliminary round', 'Qualifying Phase 1': 'First qualifying round',
                'Qualifying Phase 2': 'Second qualifying round', 'Qualifying Phase 3': 'Third qualifying round',
                'Qualifying Phase 4': 'Play-off round',
                '1/8 Finals': 'Last 16', 'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['Preliminary Round', 'Qualifying Phase 1', 'Qualifying Phase 2', 'Qualifying Phase 3', 'Qualifying Phase 4', 'GROUP',
               '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie of the qualifying rounds and the knockout, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. This was the last season before UEFA replaced the group phase with a single league table. The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2023/24 European competitions. Single source.'))
    d2_euro(dict(
        file='europa2024.json', out='europa-league-2023-24.html', season_page='season-2023-24.html',
        season_label='2023/24', page_title='Europa League 2023/24 — Anno Zero', foot_src=d2_src('2023/24'),
        kicker='Europe &#183; Europa League', title='Europa<br>League',
        sub='Play-off round, eight groups and the knockout &#183; 24 August 2023 &#8212; 22 May 2024',
        facts=[('Winner', 'Atalanta'), ('Final', '3&#8211;0 v Bayer 04 Leverkusen'),
               ('Venue', 'Aviva Stadium, Dublin'), ('Date', '22 May 2024')],
        final_meta='Aviva Stadium, Dublin &#183; 22 May 2024',
        lede='Atalanta won the 2024 Europa League 3&#8211;0 against Bayer Leverkusen in Dublin, Ademola Lookman scoring all three.',
        titles={'First Round': 'Play-off round', 'Intermediate Round': 'Last 32', '1/8 Finals': 'Last 16',
                'Quarter-Finals': 'Quarter-finals', 'Semi-Finals': 'Semi-finals'},
        order=['First Round', 'GROUP', 'Intermediate Round', '1/8 Finals', 'Quarter-Finals', 'Semi-Finals'],
        note='Every tie the source carries for this season&#8217;s Europa League, both legs with the aggregate, plus the group phase: eight groups of four playing home and away, with the tables recomputed here from the results and compared with the source. Where a group table disagrees with its own results, the page says so on the group phase heading. The earliest qualifying rounds sit in the Conference League and are not claimed here. Not carried: lineups, attendances and video.',
        src='Every result, date and group table from the RSSSF archive of the 2023/24 European competitions. Single source.'))


build_season_2024(); build_pages_2024()
'''
s = s.replace(anchor, block + anchor, 1)
s = s.replace('OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022}', 'OPEN |= {2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023}')
open(p, 'w').write(s)
print('inserted 2023/24 block')
