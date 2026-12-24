p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_fa_cup_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_fa_cup_2008():', 'def build_fa_cup_2009():')
rep('"""FA Cup 2007/08 - Portsmouth beat Cardiff City at Wembley."""',
    '"""FA Cup 2008/09 - Chelsea beat Everton at Wembley."""')
rep('facup2008.json', 'facup2009.json')
rep('<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 17 May 2008</div>',
    '<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 30 May 2009</div>')
rep('<div class="fc-t"><span>Portsmouth</span>{crest("Portsmouth", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Everton</span>{crest("Everton", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;0</div>', '<div class="fc-sc">1&#8211;2</div>')
rep('<div class="fc-t">{crest("Cardiff City", root="../", cls="fc-cr")}<span>Cardiff City</span></div>',
    '<div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>')
rep('<div class="fc-sub">Kanu on 37 minutes &#183; 1&#8211;0 at Wembley</div>',
    '<div class="fc-sub">Saha after 25 seconds, then Drogba and Lampard</div>')
rep('<div class="fc-goals"><span>Nwankwo Kanu 37&#8242;</span><span></span></div>',
    '<div class="fc-goals"><span>Saha 1&#8242;</span><span>Drogba 21&#8242;, Lampard 72&#8242;</span></div>')
rep('{cl_row(1, "Wembley Stadium, London &#183; 17 May", "Portsmouth", "Cardiff City", 1, 0, "", "", *es_scorers("Kanu 37", 1, 0))}',
    '{cl_row(1, "Wembley Stadium, London &#183; 30 May", "Everton", "Chelsea", 1, 2, "", "", *es_scorers("Saha 1; Drogba 21, Lampard 72", 1, 2))}')
rep('facts = [("Winner", "Portsmouth"), ("Final", "1&#8211;0 v Cardiff City"), ("Final date", "17 May 2008"),\n             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]',
    'facts = [("Winner", "Chelsea"), ("Final", "2&#8211;1 v Everton"), ("Final date", "30 May 2009"),\n             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]')
rep('&#183; 9 November 2007 &#8212; 17 May 2008', '&#183; 8 November 2008 &#8212; 30 May 2009')
rep('<div class="meta">Wembley Stadium, London &#183; 17 May 2008</div>',
    '<div class="meta">Wembley Stadium, London &#183; 30 May 2009</div>')
rep('Portsmouth won the 2008 FA Cup 1&#8211;0 against Cardiff City at Wembley, Nwankwo Kanu scoring on 37 minutes. Portsmouth had knocked Manchester United out at Old Trafford in the quarter-finals; Cardiff, from the Championship, had won at Middlesbrough in the last eight.',
    'Chelsea won the 2009 FA Cup 2&#8211;1 against Everton at Wembley. Louis Saha scored inside the first minute and Didier Drogba equalised on 21 minutes before Frank Lampard won it on 72. Chelsea had beaten Arsenal 2&#8211;1 in the semi-final; Everton had knocked out Manchester United on penalties after a goalless draw.')
rep('The source calls the fifth round the 1/8 finals; it is labelled Fifth Round here, as in the rest of this archive, and its ties are unchanged. It gives the scorer list for every match including the final.',
    'The source calls the fifth round the 1/8 finals; it is labelled Fifth Round here, as in the rest of this archive, and its ties are unchanged. It prints the second-round tie between Droylsden and Chesterfield as abandoned at 0-2 without a result, so that tie is not shown as a match here.')
rep('no verified footage of the 2008 final has been checked', 'no verified footage of the 2009 final has been checked')
rep('RSSSF archive of the 2007/08 FA Cup, prepared by Ian King.', 'RSSSF archive of the 2008/09 FA Cup.')
rep('season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2007/08</h3>', '<h3>Season 2008/09</h3>')
rep('"FA Cup 2007/08 — Anno Zero"', '"FA Cup 2008/09 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"fa-cup-2007-08.html"', '"fa-cup-2008-09.html"')
rep('print("fa cup 2008 built:"', 'print("fa cup 2009 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_fa_cup_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_fa_cup_2009(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("FA Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("FA Cup", "England", "164 matches &#183; first round to the final", "open", "c/fa-cup-2008-09.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_fa_cup_2009')
