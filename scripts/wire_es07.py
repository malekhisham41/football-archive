p = 'build.py'
s = open(p).read()
call = ('build_la_liga_season("2006/07", "es2006-07.json", "la-liga-2006-07", "season-2006-07.html", '
        '"Real Madrid &#183; 76 pts", "26 August 2006 &#8212; 17 June 2007"); '
        'build_league_club_pages_2002("La Liga", "es2006-07.json", "es2006-07.json", "la-liga-2006-07.html", '
        '"La Liga", None, "es2006-", "2006/07", SRC_2006, "RSSSF archive of the 2006/07 Spanish season"); ')
anchor = 'build_season_2007(); '
assert anchor in s
if 'build_la_liga_season("2006/07"' not in s:
    s = s.replace(anchor, anchor + call, 1)
old = '  ("La Liga", "Spain", "Not built yet", "mapped", ""),\n  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),'
new = '  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2006-07.html"),\n  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('wired')
