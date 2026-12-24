p = 'build.py'
s = open(p).read()
call = ('build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2006-07.json", '
        '"egyptian-premier-league-2006-07", "season-2006-07.html", "2006/07", "Al Ahly &#183; 73 pts", '
        '"August 2006 &#8212; May 2007", "All results, dates, scorers and the final table from the RSSSF archive '
        'of the 2006/07 Egyptian season. Single source for this season. The table here reconciles exactly with the 240 results."); '
        'build_league_club_pages_2002("Egyptian Premier League", "eg2006-07.json", "eg2006-07.json", '
        '"egyptian-premier-league-2006-07.html", "Egyptian Premier League", None, "eg2006-", "2006/07", SRC_2006, '
        '"RSSSF archive of the 2006/07 Egyptian season"); ')
anchor = 'build_season_2007(); '
assert anchor in s
if 'build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2006-07.json"' not in s:
    s = s.replace(anchor, anchor + call, 1)
old = '  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),\n  ("FA Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("Egyptian Premier League", "Egypt", "16 clubs &#183; 30 rounds &#183; every result", "open", "c/egyptian-premier-league-2006-07.html"),\n  ("FA Cup", "England", "Not built yet", "mapped", ""),'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('wired')
