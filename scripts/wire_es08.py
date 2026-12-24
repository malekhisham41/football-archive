p = 'build.py'
s = open(p).read()
call = ('build_la_liga_season("2007/08", "es2007-08.json", "la-liga-2007-08", "season-2007-08.html", '
        '"Real Madrid &#183; 85 pts", "25 August 2007 &#8212; 18 May 2008"); '
        'build_league_club_pages_2002("La Liga", "es2007-08.json", "es2007-08.json", "la-liga-2007-08.html", '
        '"La Liga", None, "es2007-", "2007/08", SRC_2007, "RSSSF archive of the 2007/08 Spanish season"); ')
anchor = 'build_season_2008(); '
assert anchor in s
if 'build_la_liga_season("2007/08"' not in s:
    s = s.replace(anchor, anchor + call, 1)
old = '  ("La Liga", "Spain", "Not built yet", "mapped", ""),\n  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),'
new = '  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2007-08.html"),\n  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('wired')
