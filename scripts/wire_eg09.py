p = '/workspace/site/build.py'
s = open(p).read()
call = ('build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2008-09.json", '
        '"egyptian-premier-league-2008-09", "season-2008-09.html", "2008/09", '
        '"Al Ahly &#183; 63 pts, then 1&#8211;0 in the play-off", "8 August 2008 &#8212; 24 May 2009", '
        '"All 240 results, their dates and the final table from the RSSSF archive of the 2008/09 Egyptian season. '
        'Single source for this season, and it carries no goalscorers beyond the play-off, so the match rows show scores only. '
        'The table reconciles exactly with the 240 results. Al Ahly and Ismaily finished level on 63 points and the title '
        'was settled by a championship play-off on 24 May 2009, which Al Ahly won 1&#8211;0 with a fifth-minute goal from '
        'Fl&#225;vio Amado; the source prints that match after the final table rather than inside the 30 rounds, so it is '
        'not part of the 240."); '
        'build_league_club_pages_2002("Egyptian Premier League", "eg2008-09.json", "eg2008-09.json", '
        '"egyptian-premier-league-2008-09.html", "Egyptian Premier League", None, "eg2008-", "2008/09", SRC_2008, '
        '"RSSSF archive of the 2008/09 Egyptian season"); ')
anchor = 'build_season_2008(); '
assert anchor in s and 'egyptian-premier-league-2008-09' not in s
s = s.replace(anchor, anchor + call, 1)
old = '  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),'
new = '  ("Egyptian Premier League", "Egypt", "16 clubs &#183; 30 rounds &#183; every result", "open", "c/egyptian-premier-league-2008-09.html"),'
assert old in s
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('wired')
