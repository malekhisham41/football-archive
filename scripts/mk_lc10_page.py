p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_league_cup_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_league_cup_2009():', 'def build_league_cup_2010():')
rep('"""League Cup 2008/09 - Manchester United beat Tottenham on penalties at Wembley."""',
    '"""League Cup 2009/10 - Manchester United beat Aston Villa at Wembley."""')
rep('leagcup2009.json', 'leagcup2010.json')
rep('''    titles = [("First Round", "First round"), ("Second Round", "Second round"), ("Third Round", "Third round"),
              ("Fourth Round", "Fourth round"), ("Quarterfinals", "Quarter-finals")]''',
    '''    titles = [("Round 1", "First round"), ("Round 2", "Second round"), ("Round 3", "Third round"),
              ("1/8 Finals", "Fourth round"), ("Quarterfinals", "Quarter-finals")]''')
rep('<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 1 March 2009</div>',
    '<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 28 February 2010</div>')
rep('<div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Aston Villa</span>{crest("Aston Villa", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;2</div>', '<div class="fc-sc">1&#8211;2</div>')
rep('<div class="fc-t">{crest("Tottenham Hotspur", root="../", cls="fc-cr")}<span>Tottenham Hotspur</span></div>',
    '<div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>')
rep('<div class="fc-sub">Goalless after extra time &#183; Manchester United won 4&#8211;1 on penalties</div>',
    '<div class="fc-sub">Milner from the spot, then Owen and Rooney</div>')
rep('<div class="fc-goals"><span></span><span></span></div>',
    '<div class="fc-goals"><span>Milner 5&#8242; pen</span><span>Owen 12&#8242;, Rooney 74&#8242;</span></div>')
rep('{cl_row(1, "Wembley Stadium, London &#183; 1 Mar", "Manchester United", "Tottenham Hotspur", 0, 0, "", "", "", "")}',
    '{cl_row(1, "Wembley Stadium, London &#183; 28 Feb", "Aston Villa", "Manchester United", 1, 2, "", "", *es_scorers("Milner 5pen; Owen 12, Rooney 74", 1, 2))}')
rep('facts = [("Winner", "Manchester United"), ("Final", "0&#8211;0, 4&#8211;1 on pens v Tottenham Hotspur"),\n             ("Venue", "Wembley Stadium, London"), ("Final date", "1 March 2009"),',
    'facts = [("Winner", "Manchester United"), ("Final", "2&#8211;1 v Aston Villa"),\n             ("Venue", "Wembley Stadium, London"), ("Final date", "28 February 2010"),')
rep('&#183; 12 August 2008 &#8212; 1 March 2009', '&#183; 11 August 2009 &#8212; 28 February 2010')
rep('<div class="meta">Wembley Stadium, London &#183; 1 March 2009</div>',
    '<div class="meta">Wembley Stadium, London &#183; 28 February 2010</div>')
rep('Manchester United won the 2009 League Cup by beating Tottenham Hotspur 4&#8211;1 on penalties after a goalless draw and extra time at Wembley. Ben Foster saved Jamie O&#8217;Hara&#8217;s kick and David Bentley missed; Ryan Giggs, Carlos Tevez, Cristiano Ronaldo and Anderson scored. The source gives the shoot-out separately and it is shown here as the final&#8217;s result rather than as a match.',
    'Manchester United won the 2010 League Cup 2&#8211;1 against Aston Villa at Wembley, James Milner scoring a fifth-minute penalty and Michael Owen and Wayne Rooney replying. It was United&#8217;s third League Cup in four seasons. United had beaten Manchester City 4&#8211;3 on aggregate in a semi-final that went to the last minute of the second leg; Villa had beaten Blackburn 7&#8211;4.')
rep('RSSSF archive of the 2008/09 English season.', 'RSSSF archive of the 2009/10 English season.')
rep('season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>',
    'season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a>')
rep('<h3>Season 2008/09</h3>', '<h3>Season 2009/10</h3>')
rep('"League Cup 2008/09 — Anno Zero"', '"League Cup 2009/10 — Anno Zero"')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09"',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10"')
rep('foot_season="Season 2008/09", foot_src=SRC_2008', 'foot_season="Season 2009/10", foot_src=SRC_2009')
rep('"league-cup-2008-09.html"', '"league-cup-2009-10.html"')
rep('print("league cup 2009 built:"', 'print("league cup 2010 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_league_cup_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_league_cup_2010(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("League Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("League Cup", "England", "First round to the final", "open", "c/league-cup-2009-10.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_league_cup_2010')
