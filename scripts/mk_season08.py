import re

COMPS = '''SEASON8_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2007-08.html"),
  ("Champions League", "Europe", "Not built yet", "mapped", ""),
  ("La Liga", "Spain", "Not built yet", "mapped", ""),
  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),
  ("FA Cup", "England", "Not built yet", "mapped", ""),
  ("League Cup", "England", "Not built yet", "mapped", ""),
  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),
  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),
  ("Africa Cup of Nations 2008 finals", "Africa", "Egypt won in Accra", "open", "c/afcon-2008.html"),
  ("CAF Champions League 2008", "Africa", "Not built yet", "mapped", ""),
]

'''

b = open('build.py').read()
start = b.index('def build_season_2007():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_season_2007():', 'def build_season_2008():')
new = new.replace('"""The 2006/07 season page, opened with the Premier League."""',
                  '"""The 2007/08 season page, opened with the Premier League."""')
new = new.replace('pl2007_table.json', 'pl2008_table.json')
new = new.replace('CLUBGRID_2007', 'CLUBGRID_2008').replace('pl2007-', 'pl2008-')
new = new.replace('SEASON7_COMPS', 'SEASON8_COMPS')
new = new.replace('2006/07', '2007/08')
new = new.replace('2006<em>/07</em>', '2007<em>/08</em>')
new = new.replace('Manchester United &#183; 89 pts', 'Manchester United &#183; 87 pts')
new = new.replace('19 August 2006', '11 August 2007').replace('13 May 2007', '11 May 2008')
new = new.replace('the 2006/07 English season', 'the 2007/08 English season')
new = new.replace('season-2006-07.html', 'season-2007-08.html')
new = new.replace('SRC_2006', 'SRC_2007')

b = b[:nxt] + '\n' + COMPS + new + b[nxt + 1:]
b = b.replace('SRC_2006 = """RSSSF archives for the 2006/07 season, beginning with the English season; each competition page\ncarries its own source note."""',
              'SRC_2006 = """RSSSF archives for the 2006/07 season, beginning with the English season; each competition page\ncarries its own source note."""\n\nSRC_2007 = """RSSSF archives for the 2007/08 season, beginning with the English season; each competition page\ncarries its own source note."""', 1)
b = b.replace('OPEN = {2000, 2001, 2002, 2003, 2004, 2005, 2006}', 'OPEN = {2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007}', 1)

call = ('build_season_2008(); build_pl_season("2007/08", "pl2008.json", "pl2008_table.json", "premier-league-2007-08", '
        '"season-2007-08.html", "11 August 2007", "11 May 2008", "Manchester United"); '
        'build_pl_club_pages_2002("pl2008.json", "pl2008_table.json", "pl2008_personnel.json", "pl2008-", "2007/08", '
        '"premier-league-2007-08.html", SRC_2007); ')
anchor = 'build_season_2007(); '
assert anchor in b
b = b.replace(anchor, anchor + call, 1)
open('build.py', 'w').write(b)
print('season 2008 added')
