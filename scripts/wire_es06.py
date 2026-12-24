p = 'build.py'
s = open(p).read()
call = ('build_la_liga_season("2005/06", "es2005-06.json", "la-liga-2005-06", "season-2005-06.html", '
        '"Barcelona &#183; 82 pts", "27 August 2005 &#8212; 20 May 2006"); '
        'build_league_club_pages_2002("La Liga", "es2005-06.json", "es2005-06.json", "la-liga-2005-06.html", '
        '"La Liga", None, "es2005-", "2005/06", SRC_2005, "RSSSF archive of the 2005/06 Spanish season"); ')
anchor = 'build_season_2006(); '
assert anchor in s
if 'build_la_liga_season("2005/06"' not in s:
    s = s.replace(anchor, anchor + call, 1)
old = '  ("La Liga", "Spain", "Not built yet", "mapped", ""),'
new = '  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2005-06.html"),'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('wired')
