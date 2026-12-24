p = '/workspace/site/build.py'
s = open(p).read()
call = ('build_la_liga_season("2008/09", "es2008-09.json", "la-liga-2008-09", "season-2008-09.html", '
        '"Barcelona &#183; 87 pts", "30 August 2008 &#8212; 31 May 2009"); '
        'build_league_club_pages_2002("La Liga", "es2008-09.json", "es2008-09.json", "la-liga-2008-09.html", '
        '"La Liga", None, "es2008-", "2008/09", SRC_2008, "RSSSF archive of the 2008/09 Spanish season"); ')
anchor = 'build_season_2008(); '
assert anchor in s and 'la-liga-2008-09' not in s
s = s.replace(anchor, anchor + call, 1)
old = '  ("La Liga", "Spain", "Not built yet", "mapped", ""),'
new = '  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2008-09.html"),'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('wired')
