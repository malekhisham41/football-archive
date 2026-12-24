p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_league_cup_2007('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_league_cup_2007():', 'def build_league_cup_2008():')
rep('"""League Cup 2006/07 - Chelsea beat Arsenal in Cardiff."""',
    '"""League Cup 2007/08 - Tottenham beat Chelsea after extra time at Wembley."""')
rep('leagcup2007.json', 'leagcup2008.json')
rep('<div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 25 February 2007</div>',
    '<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 24 February 2008</div>')
rep('<div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;2</div>', '<div class="fc-sc">1&#8211;2</div>')
rep('<div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>',
    '<div class="fc-t">{crest("Tottenham Hotspur", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>')
rep('<div class="fc-sub">Didier Drogba twice after Theo Walcott had given Arsenal the lead</div>',
    '<div class="fc-sub">After extra time &#183; Berbatov from the spot, Woodgate in the 94th</div>')
rep('<div class="fc-goals"><span>Walcott 12&#8242;</span><span>Drogba 20&#8242;, 84&#8242;</span></div>',
    '<div class="fc-goals"><span>Drogba 39&#8242;</span><span>Berbatov 70&#8242; pen, Woodgate 94&#8242;</span></div>')
rep('{cl_row(1, "Millennium Stadium, Cardiff &#183; 25 Feb", "Arsenal", "Chelsea", 1, 2, "", "", *es_scorers("Walcott 12; Drogba 20, 84", 1, 2))}',
    '{cl_row(1, "Wembley Stadium, London &#183; 24 Feb", "Chelsea", "Tottenham Hotspur", 1, 2, "", "", *es_scorers("Drogba 39; Berbatov 70pen, Woodgate 94", 1, 2))}')
rep('facts = [("Winner", "Chelsea"), ("Final", "2&#8211;1 v Arsenal"),\n             ("Venue", "Millennium Stadium, Cardiff"), ("Final date", "25 February 2007"),',
    'facts = [("Winner", "Tottenham Hotspur"), ("Final", "2&#8211;1 v Chelsea, after extra time"),\n             ("Venue", "Wembley Stadium, London"), ("Final date", "24 February 2008"),')
rep('{total} matches &#183; first round to the final &#183; August 2006 &#8212; 25 February 2007',
    '{total} matches &#183; first round to the final &#183; 13 August 2007 &#8212; 24 February 2008')
rep('<div class="meta">25 February 2007</div>', '<div class="meta">Wembley Stadium, London &#183; 24 February 2008</div>')
rep('Chelsea won the 2007 League Cup 2&#8211;1 against Arsenal in Cardiff, Theo Walcott scoring early for Arsenal and Didier Drogba equalising and then winning it six minutes from time. Arsenal finished with ten men after Kolo Toure was sent off late on.',
    'Tottenham Hotspur won the 2008 League Cup 2&#8211;1 against Chelsea after extra time at Wembley. Didier Drogba put Chelsea ahead on 39 minutes, Dimitar Berbatov equalised from the penalty spot on 70, and Jonathan Woodgate scored the winner in the 94th minute.')
rep('RSSSF archive of the 2006/07 English season.', 'RSSSF archive of the 2007/08 English season.')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2007/08</h3>')
rep('"League Cup 2006/07 — Anno Zero"', '"League Cup 2007/08 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2007-08.html", nav_label="Season 2007/08"')
rep('foot_season="Season 2006/07", foot_src=SRC_2006', 'foot_season="Season 2007/08", foot_src=SRC_2007')
rep('"league-cup-2006-07.html"', '"league-cup-2007-08.html"')
rep('print("league cup 2007 built:"', 'print("league cup 2008 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_league_cup_2007('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_league_cup_2008(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("League Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2007-08.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_league_cup_2008')
