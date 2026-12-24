import re

COMPS = '''SEASON7_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2006-07.html"),
  ("Champions League", "Europe", "Not built yet", "mapped", ""),
  ("La Liga", "Spain", "Not built yet", "mapped", ""),
  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),
  ("FA Cup", "England", "Not built yet", "mapped", ""),
  ("League Cup", "England", "Not built yet", "mapped", ""),
  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),
  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),
  ("Africa Cup of Nations 2008 finals", "Africa", "Not built yet", "mapped", ""),
  ("CAF Champions League 2007", "Africa", "Not built yet", "mapped", ""),
]

'''

b = open('build.py').read()
start = b.index('def build_season_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_season_2006():', 'def build_season_2007():')
new = new.replace('"""The 2005/06 season page, opened with the Premier League."""',
                  '"""The 2006/07 season page, opened with the Premier League."""')
new = new.replace('pl2006_table.json', 'pl2007_table.json')
new = new.replace('CLUBGRID_2006', 'CLUBGRID_2007').replace('pl2006-', 'pl2007-')
new = new.replace('SEASON6_COMPS', 'SEASON7_COMPS')
new = new.replace('2005/06', '2006/07')
new = new.replace('2005<em>/06</em>', '2006<em>/07</em>')
new = new.replace('Chelsea &#183; 91 pts', 'Manchester United &#183; 89 pts')
new = new.replace('13 August 2005', '19 August 2006').replace('7 May 2006', '13 May 2007')
new = new.replace('the 2005/06 English season', 'the 2006/07 English season')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('SRC_2005', 'SRC_2006')

b = b[:nxt] + '\n' + COMPS + new + b[nxt + 1:]
b = b.replace('SRC_2005 = """RSSSF archives for the 2005/06 season, beginning with the English season; each competition page\ncarries its own source note."""',
              'SRC_2005 = """RSSSF archives for the 2005/06 season, beginning with the English season; each competition page\ncarries its own source note."""\n\nSRC_2006 = """RSSSF archives for the 2006/07 season, beginning with the English season; each competition page\ncarries its own source note."""', 1)
b = b.replace('OPEN = {2000, 2001, 2002, 2003, 2004, 2005}', 'OPEN = {2000, 2001, 2002, 2003, 2004, 2005, 2006}', 1)

call = ('build_season_2007(); build_pl_season("2006/07", "pl2007.json", "pl2007_table.json", "premier-league-2006-07", '
        '"season-2006-07.html", "19 August 2006", "13 May 2007", "Manchester United"); '
        'build_pl_club_pages_2002("pl2007.json", "pl2007_table.json", "pl2007_personnel.json", "pl2007-", "2006/07", '
        '"premier-league-2006-07.html", SRC_2006); ')
anchor = 'build_season_2006(); '
assert anchor in b
b = b.replace(anchor, anchor + call, 1)
open('build.py', 'w').write(b)
print('season 2007 added')
