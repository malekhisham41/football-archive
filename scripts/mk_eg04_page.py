p = '/workspace/site/build.py'
s = open(p).read()
call = ('build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2003-04.json", '
        '"egyptian-premier-league-2003-04", "season-2003-04.html", "2003/04", "Zamalek &#183; 68 pts", '
        '"August 2003 &#8212; July 2004", "All results, dates, scorers and the final table from the RSSSF archive of the '
        '2003/04 Egyptian season. Single source for this season. The table here reconciles exactly with the 182 results."); '
        'build_league_club_pages_2002("Egyptian Premier League", "eg2003-04.json", "eg2003-04.json", '
        '"egyptian-premier-league-2003-04.html", "Egyptian Premier League", None, "eg2003-", "2003/04", SRC_2003, '
        '"RSSSF archive of the 2003/04 Egyptian season"); ')
if 'egyptian-premier-league-2003-04' not in s:
    s = s.replace('build_cl_2003(); ', 'build_cl_2003(); ' + call, 1)
s = s.replace('  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),',
              '  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2003-04.html"),', 1)
open(p, 'w').write(s)
print('ok')
