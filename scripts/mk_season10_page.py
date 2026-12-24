p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')

# a source-note constant for the last season
old = ('SRC_2008 = """RSSSF archives for the 2008/09 season, beginning with the English season; each competition page\n'
       'carries its own source note."""')
new = old + ('\n\nSRC_2009 = """RSSSF archives for the 2009/10 season, beginning with the English season; each competition page\n'
             'carries its own source note."""')
assert old in src
src = src.replace(old, new, 1)
lines = src.split('\n')

st = next(i for i, l in enumerate(lines) if l.startswith('def build_season_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new)

rep('def build_season_2009():', 'def build_season_2010():')
rep('"""The 2008/09 season page, opened with the Premier League."""',
    '"""The 2009/10 season page, opened with the Premier League."""')
rep('pl2009_table.json', 'pl2010_table.json')
rep('pl2009-', 'pl2010-')
rep('CLUBGRID_2009', 'CLUBGRID_2010')
rep('SEASON9_COMPS', 'SEASON10_COMPS')
rep('<h1>2008<em>/09</em></h1>', '<h1>2009<em>/10</em></h1>')
rep('The seventh season &#183; England opens, the rest follow', 'The eighth season &#183; England opens, the rest follow')
rep('<div class="v">Manchester United &#183; 90 pts</div>', '<div class="v">Chelsea &#183; 86 pts</div>')
rep('<div class="k">Opened</div><div class="v">16 August 2008</div>', '<div class="k">Opened</div><div class="v">15 August 2009</div>')
rep('<div class="k">Final day</div><div class="v">24 May 2009</div>', '<div class="k">Final day</div><div class="v">9 May 2010</div>')
rep('"Season 2008/09 — Anno Zero"', '"Season 2009/10 — Anno Zero"')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09"',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10"')
rep('foot_season="Season 2008/09", foot_src=SRC_2008', 'foot_season="Season 2009/10", foot_src=SRC_2009')
rep('"season-2008-09.html"), "w"', '"season-2009-10.html"), "w"')
rep('print("season 2008/09 built:"', 'print("season 2009/10 built:"')
rep('the RSSSF archives of the 2008/09 English season', 'the RSSSF archives of the 2009/10 English season')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_season_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

comps = ('SEASON10_COMPS = [\n'
         '  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2009-10.html"),\n'
         '  ("Champions League", "Europe", "Not built yet", "mapped", ""),\n'
         '  ("La Liga", "Spain", "Not built yet", "mapped", ""),\n'
         '  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),\n'
         '  ("FA Cup", "England", "Not built yet", "mapped", ""),\n'
         '  ("League Cup", "England", "Not built yet", "mapped", ""),\n'
         '  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),\n'
         '  ("Europa League", "Europe", "Not built yet", "mapped", ""),\n'
         '  ("Africa Cup of Nations 2010 finals", "Africa", "Egypt won in Luanda", "open", "c/afcon-2010.html"),\n'
         '  ("CAF Champions League 2010", "Africa", "Not built yet", "mapped", ""),\n'
         ']\n\n')
anchor = 'def build_season_2010():'
assert anchor in src
src = src.replace(anchor, comps + anchor, 1)

call = ('build_pl_season("2009/10", "pl2010.json", "pl2010_table.json", "premier-league-2009-10", '
        '"season-2009-10.html", "15 August 2009", "9 May 2010", "Chelsea"); '
        'build_pl_club_pages_2002("pl2010.json", "pl2010_table.json", "pl2010_personnel.json", "pl2010-", '
        '"2009/10", "premier-league-2009-10.html", SRC_2009); ')
anchor2 = 'build_season_2008(); '
assert anchor2 in src
src = src.replace(anchor2, anchor2 + call, 1)
old = 'build_season_2008(); '
assert old in src
src = src.replace(old, 'build_season_2008(); build_season_2010(); ', 1)
open(p, 'w').write(src)
print('inserted build_season_2010')
