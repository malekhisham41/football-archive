p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_copa_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_copa_2008():', 'def build_copa_2009():')
rep('"""Copa del Rey 2007/08 - Valencia beat Getafe in Madrid."""',
    '"""Copa del Rey 2008/09 - Barcelona beat Athletic Club in Valencia."""')
rep('copadelrey2008.json', 'copadelrey2008-09.json')
rep('"Round 1": "Round 1", "Round 2": "Round 2",\n              "Round 3": "Round 3", "1/16 Finals": "Last 32"',
    '"Round 1": "First round", "Round 2": "Second round",\n              "First Elimination Round": "First round", "Second Elimination Round": "Second round",\n              "Third Elimination Round": "Third round", "Round 3": "Third round", "1/16 Finals": "Last 32"')
rep('<div class="fc-k">Final &#183; Estadio Vicente Calder&#243;n, Madrid &#183; 16 April 2008</div>',
    '<div class="fc-k">Final &#183; Estadio de Mestalla, Valencia &#183; 13 May 2009</div>')
rep('<div class="fc-t"><span>Getafe</span>{crest("Getafe", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Athletic Club</span>{crest("Athletic Club", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;3</div>', '<div class="fc-sc">1&#8211;4</div>')
rep('<div class="fc-t">{crest("Valencia", root="../", cls="fc-cr")}<span>Valencia</span></div>',
    '<div class="fc-t">{crest("FC Barcelona", root="../", cls="fc-cr")}<span>Barcelona</span></div>')
rep('<div class="fc-sub">3&#8211;1 in Madrid &#183; the source prints no scorers for this final</div>',
    '<div class="fc-sub">4&#8211;1 in Valencia &#183; the source prints no scorers for this final</div>')
rep('{cl_row(1, "Vicente Calder&#243;n, Madrid &#183; 16 Apr", "Getafe", "Valencia", 1, 3, "", "", "", "")}',
    '{cl_row(1, "Mestalla, Valencia &#183; 13 May", "Athletic Club", "FC Barcelona", 1, 4, "", "", "", "")}')
rep('facts = [("Winner", "Valencia"), ("Final", "3&#8211;1 v Getafe"),\n             ("Final venue", "Estadio Vicente Calder&#243;n, Madrid"), ("Final date", "16 April 2008"),',
    'facts = [("Winner", "FC Barcelona"), ("Final", "4&#8211;1 v Athletic Club"),\n             ("Final venue", "Estadio de Mestalla, Valencia"), ("Final date", "13 May 2009"),')
rep('&#183; 29 August 2007 &#8212; 16 April 2008', '&#183; 23 August 2008 &#8212; 13 May 2009')
rep('<div class="meta">Estadio Vicente Calder&#243;n, Madrid &#183; 16 April 2008</div>',
    '<div class="meta">Estadio de Mestalla, Valencia &#183; 13 May 2009</div>')
rep('Valencia won the 2008 Copa del Rey 3&#8211;1 against Getafe at the Vicente Calder&#243;n on 16 April 2008. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Two quarter-finals finished level on aggregate &#8212; Getafe 2&#8211;2 Mallorca and Valencia 3&#8211;3 Atl&#233;tico Madrid &#8212; and the source does not say which tie-break it applied; the semi-finals show Getafe and Valencia going through.',
    'Barcelona won the 2009 Copa del Rey 4&#8211;1 against Athletic Club at Mestalla in Valencia on 13 May 2009. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Barcelona had beaten Espanyol 3&#8211;2 on aggregate in the quarter-final and Mallorca 3&#8211;1 over two legs in the semi-final; Athletic had knocked out Sevilla 4&#8211;2.')
rep('The first three rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged.',
    'The three elimination rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged.')
rep('no verified footage of the 2008 final has been checked', 'no verified footage of the 2009 final has been checked')
rep('RSSSF archive of the 2007/08 Spanish season.', 'RSSSF archive of the 2008/09 Spanish season.')
rep('season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2007/08</h3>', '<h3>Season 2008/09</h3>')
rep('"Copa del Rey 2007/08 — Anno Zero"', '"Copa del Rey 2008/09 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"copa-del-rey-2007-08.html"', '"copa-del-rey-2008-09.html"')
rep('print("copa 2008 built:"', 'print("copa 2009 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_copa_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_copa_2009(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),'
new = '  ("Copa del Rey", "Spain", "First round to the final", "open", "c/copa-del-rey-2008-09.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_copa_2009')
