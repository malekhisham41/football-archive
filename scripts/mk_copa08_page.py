p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_copa_2007('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_copa_2007():', 'def build_copa_2008():')
rep('"""Copa del Rey 2006/07 - Sevilla beat Getafe in Madrid."""',
    '"""Copa del Rey 2007/08 - Valencia beat Getafe in Madrid."""')
rep('copadelrey2007.json', 'copadelrey2008.json')
rep('"Round 3": "Round 3", "Round 4": "Round 4", "1/8 Finals": "Last sixteen",',
    '"Round 3": "Round 3", "1/16 Finals": "Last 32", "1/8 Finals": "Last sixteen",')
rep('<div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 23 June 2007</div>',
    '<div class="fc-k">Final &#183; Estadio Vicente Calder&#243;n, Madrid &#183; 16 April 2008</div>')
rep('<div class="fc-t"><span>Sevilla</span>{crest("Sevilla", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Getafe</span>{crest("Getafe", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;0</div>', '<div class="fc-sc">1&#8211;3</div>')
rep('<div class="fc-t">{crest("Getafe", root="../", cls="fc-cr")}<span>Getafe</span></div>',
    '<div class="fc-t">{crest("Valencia", root="../", cls="fc-cr")}<span>Valencia</span></div>')
rep('<div class="fc-sub">Fr&#233;d&#233;ric Kanout&#233; on 11 minutes &#183; Sevilla&#8217;s fourth Copa del Rey</div>',
    '<div class="fc-sub">3&#8211;1 in Madrid &#183; the source prints no scorers for this final</div>')
rep('<div class="fc-goals"><span>Kanout&#233; 11&#8242;</span><span></span></div>',
    '<div class="fc-goals"><span></span><span></span></div>')
rep('{cl_row(1, "Bernab&#233;u, Madrid &#183; 23 Jun", "Sevilla", "Getafe", 1, 0, "", "", *es_scorers("Kanoute 11", 1, 0))}',
    '{cl_row(1, "Vicente Calder&#243;n, Madrid &#183; 16 Apr", "Getafe", "Valencia", 1, 3, "", "", "", "")}')
rep('facts = [("Winner", "Sevilla"), ("Final", "1&#8211;0 v Getafe"),\n             ("Final venue", "Estadio Santiago Bernab&#233;u, Madrid"), ("Final date", "23 June 2007"),',
    'facts = [("Winner", "Valencia"), ("Final", "3&#8211;1 v Getafe"),\n             ("Final venue", "Estadio Vicente Calder&#243;n, Madrid"), ("Final date", "16 April 2008"),')
rep('{total} ties &#183; preliminary round to the final &#183; August 2006 &#8212; 23 June 2007',
    '{total} ties &#183; first round to the final &#183; 29 August 2007 &#8212; 16 April 2008')
rep('<div class="meta">Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div>',
    '<div class="meta">Estadio Vicente Calder&#243;n, Madrid &#183; 16 April 2008</div>')
rep('Sevilla won the 2007 Copa del Rey 1&#8211;0 against Getafe at the Bernab&#233;u, Fr&#233;d&#233;ric Kanout&#233; scoring on 11 minutes. It was Sevilla&#8217;s fourth Copa and came in the same season they retained the UEFA Cup.',
    'Valencia won the 2008 Copa del Rey 3&#8211;1 against Getafe at the Vicente Calder&#243;n on 16 April 2008. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Two quarter-finals finished level on aggregate &#8212; Getafe 2&#8211;2 Mallorca and Valencia 3&#8211;3 Atl&#233;tico Madrid &#8212; and the source does not say which tie-break it applied; the semi-finals show Getafe and Valencia going through.')
rep('The early rounds were single matches; the quarter-finals and semi-finals were two-legged.',
    'The first three rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged.')
rep('no verified footage of the 2007 final has been checked', 'no verified footage of the 2008 final has been checked')
rep('RSSSF archive of the 2006/07 Spanish season.', 'RSSSF archive of the 2007/08 Spanish season.')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2007/08</h3>')
rep('"Copa del Rey 2006/07 — Anno Zero"', '"Copa del Rey 2007/08 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2007-08.html", nav_label="Season 2007/08"')
rep('foot_season="Season 2006/07", foot_src=SRC_2006', 'foot_season="Season 2007/08", foot_src=SRC_2007')
rep('"copa-del-rey-2006-07.html"', '"copa-del-rey-2007-08.html"')
rep('print("copa 2007 built:"', 'print("copa 2008 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_copa_2007('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

# fix the stale final meta line on the published 2006/07 Copa page
old = '<div class="meta">Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div>'
new = '<div class="meta">Estadio Santiago Bernab&#233;u, Madrid &#183; 23 June 2007</div>'
assert old in src
src = src.replace(old, new, 1)

call = 'build_copa_2008(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),'
new = '  ("Copa del Rey", "Spain", "79 ties &#183; first round to the final", "open", "c/copa-del-rey-2007-08.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_copa_2008')
