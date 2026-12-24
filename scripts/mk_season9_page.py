p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')

# a source-note constant for the new season
old = ('SRC_2007 = """RSSSF archives for the 2007/08 season, beginning with the English season; each competition page\n'
       'carries its own source note."""')
new = old + ('\n\nSRC_2008 = """RSSSF archives for the 2008/09 season, beginning with the English season; each competition page\n'
             'carries its own source note."""')
assert old in src
src = src.replace(old, new, 1)
lines = src.split('\n')

# copy build_season_2008 into build_season_2009
st = next(i for i, l in enumerate(lines) if l.startswith('def build_season_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_season_2008():', 'def build_season_2009():')
rep('"""The 2007/08 season page, opened with the Premier League."""',
    '"""The 2008/09 season page, opened with the Premier League."""')
rep('pl2008_table.json', 'pl2009_table.json')
rep('pl2008-', 'pl2009-')
rep('CLUBGRID_2008', 'CLUBGRID_2009')
rep('SEASON8_COMPS', 'SEASON9_COMPS')
rep('<h1>2007<em>/08</em></h1>', '<h1>2008<em>/09</em></h1>')
rep('<div class="comp-sub">The sixth season &#183; England is open, Spain and Egypt follow</div>',
    '<div class="comp-sub">The seventh season &#183; England opens, the rest follow</div>')
rep('<div class="v">Manchester United &#183; 87 pts</div>', '<div class="v">Manchester United &#183; 90 pts</div>')
rep('<div class="k">Opened</div><div class="v">11 August 2007</div>', '<div class="k">Opened</div><div class="v">16 August 2008</div>')
rep('<div class="k">Final day</div><div class="v">11 May 2008</div>', '<div class="k">Final day</div><div class="v">24 May 2009</div>')
rep('"Season 2007/08 — Anno Zero"', '"Season 2008/09 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"season-2007-08.html"), "w"', '"season-2008-09.html"), "w"')
rep('print("season 2007/08 built:"', 'print("season 2008/09 built:"')
rep('the RSSSF archives of the 2007/08 English season', 'the RSSSF archives of the 2008/09 English season')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_season_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

# the new season's competition list, all ten to come
comps = ('SEASON9_COMPS = [\n'
         '  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2008-09.html"),\n'
         '  ("Champions League", "Europe", "Not built yet", "mapped", ""),\n'
         '  ("La Liga", "Spain", "Not built yet", "mapped", ""),\n'
         '  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),\n'
         '  ("FA Cup", "England", "Not built yet", "mapped", ""),\n'
         '  ("League Cup", "England", "Not built yet", "mapped", ""),\n'
         '  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),\n'
         '  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),\n'
         '  ("Africa Cup of Nations 2010 finals", "Africa", "Not built yet", "mapped", ""),\n'
         '  ("CAF Champions League 2009", "Africa", "Not built yet", "mapped", ""),\n'
         ']\n\n')
anchor = 'def build_season_2009():'
assert anchor in src
src = src.replace(anchor, comps + anchor, 1)

call = ('build_pl_season("2008/09", "pl2009.json", "pl2009_table.json", "premier-league-2008-09", '
        '"season-2008-09.html", "16 August 2008", "24 May 2009", "Manchester United"); '
        'build_pl_club_pages_2002("pl2009.json", "pl2009_table.json", "pl2009_personnel.json", "pl2009-", '
        '"2008/09", "premier-league-2008-09.html", SRC_2008); ')
anchor2 = 'build_season_2008(); '
assert anchor2 in src
src = src.replace(anchor2, anchor2 + call, 1)

# render the new season page too
old = 'build_season_2008(); build_pl_season("2008/09"'
assert old in src
src = src.replace(old, 'build_season_2008(); build_season_2009(); build_pl_season("2008/09"', 1)
open(p, 'w').write(src)
print('inserted build_season_2009')
