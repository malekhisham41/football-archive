p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_uefa_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_uefa_2008():', 'def build_uefa_2009():')
rep('"""UEFA Cup 2007/08 - Zenit Sankt-Peterburg beat Rangers in Manchester."""',
    '"""UEFA Cup 2008/09 - Shakhtar Donetsk beat Werder Bremen in Istanbul."""')
rep('uefa2008.json', 'uefa2009.json')
rep('<div class="fc-k">Final &#183; City of Manchester Stadium &#183; 14 May 2008</div>',
    '<div class="fc-k">Final &#183; S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May 2009</div>')
rep('<div class="fc-t"><span>Zenit Sankt-Peterburg</span>{crest("Zenit Sankt-Peterburg", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Shakhtar Donetsk</span>{crest("Shakhtar Donetsk", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">2&#8211;0</div>', '<div class="fc-sc">2&#8211;1</div>')
rep('<div class="fc-t">{crest("Rangers", root="../", cls="fc-cr")}<span>Rangers</span></div>',
    '<div class="fc-t">{crest("Werder Bremen", root="../", cls="fc-cr")}<span>Werder Bremen</span></div>')
rep('<div class="fc-sub">Denisov on 72 minutes and Zyrianov in stoppage time</div>',
    '<div class="fc-sub">After extra time &#183; Jadson won it on 97 minutes</div>')
rep('<div class="fc-goals"><span>Denisov 72&#8242;, Zyrianov 93&#8242;</span><span></span></div>',
    '<div class="fc-goals"><span>Luis Adriano 25&#8242;, Jadson 97&#8242;</span><span>Naldo 35&#8242;</span></div>')
rep('{cl_row(1, "City of Manchester Stadium &#183; 14 May", "Zenit Sankt-Peterburg", "Rangers", 2, 0, "", "", *es_scorers("Denisov 72, Zyrianov 93", 2, 0))}',
    '{cl_row(1, "S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May", "Shakhtar Donetsk", "Werder Bremen", 2, 1, "", "", *es_scorers("Luis Adriano 25, Jadson 97; Naldo 35", 2, 1))}')
rep('facts = [("Winner", "Zenit Sankt-Peterburg"), ("Final", "2&#8211;0 v Rangers"),\n             ("Venue", "City of Manchester Stadium"), ("Date", "14 May 2008"),',
    'facts = [("Winner", "Shakhtar Donetsk"), ("Final", "2&#8211;1 after extra time v Werder Bremen"),\n             ("Venue", "S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul"), ("Date", "20 May 2009"),')
rep('&#183; 20 September 2007 &#8212; 14 May 2008', '&#183; 17 July 2008 &#8212; 20 May 2009')
rep('<div class="meta">City of Manchester Stadium &#183; 14 May 2008</div>',
    '<div class="meta">S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May 2009</div>')
rep('Zenit Sankt-Peterburg won the 2008 UEFA Cup 2&#8211;0 against Rangers at the City of Manchester Stadium, Igor Denisov scoring on 72 minutes and Konstantin Zyrianov in stoppage time. Zenit had beaten Bayern M&#252;nchen 5&#8211;1 on aggregate in the semi-final; Rangers had knocked out Fiorentina on penalties.',
    'Shakhtar Donetsk won the 2009 UEFA Cup 2&#8211;1 against Werder Bremen after extra time in Istanbul, Luis Adriano scoring on 25 minutes, Naldo equalising on 35 and Jadson winning it on 97. Shakhtar had beaten Dynamo Kyiv in the semi-final; Werder had knocked out Hamburg on away goals.')
rep('Not carried: lineups, attendances, the two qualifying rounds before the first round, and video',
    'Not carried: lineups, attendances, and video')
rep('no verified footage of the 2008 final has been checked', 'no verified footage of the 2009 final has been checked')
rep('RSSSF archive of the 2007/08 European competitions.', 'RSSSF archive of the 2008/09 European competitions.')
rep('season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2007/08</h3>', '<h3>Season 2008/09</h3>')
rep('"UEFA Cup 2007/08 — Anno Zero"', '"UEFA Cup 2008/09 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"uefa-cup-2007-08.html"', '"uefa-cup-2008-09.html"')
rep('print("uefa 2008 built:"', 'print("uefa 2009 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_uefa_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_uefa_2009(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),'
new = '  ("UEFA Cup", "Europe", "139 ties &#183; 8 groups &#183; qualifying rounds to the final", "open", "c/uefa-cup-2008-09.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_uefa_2009')
