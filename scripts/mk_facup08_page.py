p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_fa_cup_2007('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_fa_cup_2007():', 'def build_fa_cup_2008():')
rep('"""FA Cup 2006/07 - Chelsea beat Manchester United at Wembley."""',
    '"""FA Cup 2007/08 - Portsmouth beat Cardiff City at Wembley."""')
rep('facup2007.json', 'facup2008.json')
rep('<div class="fc-k">Final &#183; Wembley &#183; 19 May 2007</div>',
    '<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 17 May 2008</div>')
rep('<div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Portsmouth</span>{crest("Portsmouth", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">0&#8211;1</div>', '<div class="fc-sc">1&#8211;0</div>')
rep('<div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>',
    '<div class="fc-t">{crest("Cardiff City", root="../", cls="fc-cr")}<span>Cardiff City</span></div>')
rep('<div class="fc-sub">After extra time &#183; the first final at the rebuilt Wembley</div>',
    '<div class="fc-sub">Kanu on 37 minutes &#183; 1&#8211;0 at Wembley</div>')
rep('<div class="fc-goals"><span></span><span>Didier Drogba 116&#8242;</span></div>',
    '<div class="fc-goals"><span>Nwankwo Kanu 37&#8242;</span><span></span></div>')
rep('{cl_row(1, "Wembley &#183; 19 May", "Manchester United", "Chelsea", 0, 1, "", "", "", "")}',
    '{cl_row(1, "Wembley Stadium, London &#183; 17 May", "Portsmouth", "Cardiff City", 1, 0, "", "", *es_scorers("Kanu 37", 1, 0))}')
rep('facts = [("Winner", "Chelsea"), ("Final", "1&#8211;0 v Manchester United, after extra time"), ("Final date", "19 May 2007"),\n             ("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]',
    'facts = [("Winner", "Portsmouth"), ("Final", "1&#8211;0 v Cardiff City"), ("Final date", "17 May 2008"),\n             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]')
rep('{total} matches &#183; first round to the final &#183; November 2004 &#8212; 21 May 2005',
    '{total} matches &#183; first round to the final &#183; 9 November 2007 &#8212; 17 May 2008')
rep('<div class="meta">Millennium Stadium, Cardiff &#183; 22 May 2004</div>',
    '<div class="meta">Wembley Stadium, London &#183; 17 May 2008</div>')
rep('Chelsea won the 2007 FA Cup 1&#8211;0 against Manchester United at Wembley, Didier Drogba scoring in the 116th minute of extra time. It was the first final at the rebuilt Wembley and Chelsea&#8217;s fourth FA Cup.',
    'Portsmouth won the 2008 FA Cup 1&#8211;0 against Cardiff City at Wembley, Nwankwo Kanu scoring on 37 minutes. Portsmouth had knocked Manchester United out at Old Trafford in the quarter-finals; Cardiff, from the Championship, had won at Middlesbrough in the last eight.')
rep('The source lists 19 ties in the second round rather than 20, and prints no scorer list for the final; both are shown as the source gives them rather than filled in.',
    'The source calls the fifth round the 1/8 finals; it is labelled Fifth Round here, as in the rest of this archive, and its ties are unchanged. It gives the scorer list for every match including the final.')
rep('no verified footage of the 2007 final has been checked yet', 'no verified footage of the 2008 final has been checked yet')
rep('RSSSF archive of the 2006/07 FA Cup, prepared by Matthew Perry.', 'RSSSF archive of the 2007/08 FA Cup, prepared by Ian King.')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2007/08</h3>')
rep('"FA Cup 2006/07 — Anno Zero"', '"FA Cup 2007/08 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2007-08.html", nav_label="Season 2007/08"')
rep('foot_season="Season 2006/07", foot_src=SRC_2006', 'foot_season="Season 2007/08", foot_src=SRC_2007')
rep('"fa-cup-2006-07.html"', '"fa-cup-2007-08.html"')
rep('print("fa cup 2007 built:"', 'print("fa cup 2008 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_fa_cup_2007('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

# repair the stale venue and date lines on the published 2006/07 page
for old, new in [
    ('<div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2004 &#8212; 21 May 2005</div>',
     '<div class="comp-sub">{total} matches &#183; first round to the final &#183; 10 November 2006 &#8212; 19 May 2007</div>'),
    ('<div class="meta">Millennium Stadium, Cardiff &#183; 22 May 2004</div>',
     '<div class="meta">Wembley Stadium, London &#183; 19 May 2007</div>'),
    ('("Venue", "Millennium Stadium, Cardiff"), ("Matches", str(total))]',
     '("Venue", "Wembley Stadium, London"), ("Matches", str(total))]')]:
    assert old in src, old[:60]
    src = src.replace(old, new, 1)

call = 'build_fa_cup_2008(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("FA Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("FA Cup", "England", "152 matches &#183; first round to the final", "open", "c/fa-cup-2007-08.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_fa_cup_2008')
