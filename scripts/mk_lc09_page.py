p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_league_cup_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_league_cup_2008():', 'def build_league_cup_2009():')
rep('"""League Cup 2007/08 - Tottenham beat Chelsea after extra time at Wembley."""',
    '"""League Cup 2008/09 - Manchester United beat Tottenham on penalties at Wembley."""')
rep('leagcup2008.json', 'leagcup2009.json')
rep('<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 24 February 2008</div>',
    '<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 1 March 2009</div>')
rep('<div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-t">{crest("Tottenham Hotspur", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>',
    '<div class="fc-t">{crest("Tottenham Hotspur", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>')
rep('<div class="fc-sub">After extra time &#183; Berbatov from the spot, Woodgate in the 94th</div>',
    '<div class="fc-sub">Goalless after extra time &#183; Manchester United won 4&#8211;1 on penalties</div>')
rep('<div class="fc-goals"><span>Drogba 39&#8242;</span><span>Berbatov 70&#8242; pen, Woodgate 94&#8242;</span></div>',
    '<div class="fc-goals"><span></span><span></span></div>')
rep('{cl_row(1, "Wembley Stadium, London &#183; 24 Feb", "Chelsea", "Tottenham Hotspur", 1, 2, "", "", *es_scorers("Drogba 39; Berbatov 70pen, Woodgate 94", 1, 2))}',
    '{cl_row(1, "Wembley Stadium, London &#183; 1 Mar", "Manchester United", "Tottenham Hotspur", 0, 0, "", "", "", "")}')
rep('facts = [("Winner", "Tottenham Hotspur"), ("Final", "2&#8211;1 v Chelsea, after extra time"),\n             ("Venue", "Wembley Stadium, London"), ("Final date", "24 February 2008"),',
    'facts = [("Winner", "Manchester United"), ("Final", "0&#8211;0, 4&#8211;1 on pens v Tottenham Hotspur"),\n             ("Venue", "Wembley Stadium, London"), ("Final date", "1 March 2009"),')
rep('&#183; 13 August 2007 &#8212; 24 February 2008', '&#183; 12 August 2008 &#8212; 1 March 2009')
rep('<div class="meta">Wembley Stadium, London &#183; 24 February 2008</div>',
    '<div class="meta">Wembley Stadium, London &#183; 1 March 2009</div>')
rep('Tottenham Hotspur won the 2008 League Cup 2&#8211;1 against Chelsea after extra time at Wembley. Didier Drogba put Chelsea ahead on 39 minutes, Dimitar Berbatov equalised from the penalty spot on 70, and Jonathan Woodgate scored the winner in the 94th minute.',
    'Manchester United won the 2009 League Cup by beating Tottenham Hotspur 4&#8211;1 on penalties after a goalless draw and extra time at Wembley. Ben Foster saved Jamie O&#8217;Hara&#8217;s kick and David Bentley missed; Ryan Giggs, Carlos Tevez, Cristiano Ronaldo and Anderson scored. The source gives the shoot-out separately and it is shown here as the final&#8217;s result rather than as a match.')
rep('RSSSF archive of the 2007/08 English season.', 'RSSSF archive of the 2008/09 English season.')
rep('season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2007/08</h3>', '<h3>Season 2008/09</h3>')
rep('"League Cup 2007/08 — Anno Zero"', '"League Cup 2008/09 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"league-cup-2007-08.html"', '"league-cup-2008-09.html"')
rep('print("league cup 2008 built:"', 'print("league cup 2009 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_league_cup_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_league_cup_2009(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("League Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2008-09.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_league_cup_2009')
