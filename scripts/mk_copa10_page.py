p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_copa_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_copa_2009():', 'def build_copa_2010():')
rep('"""Copa del Rey 2008/09 - Barcelona beat Athletic Club in Valencia."""',
    '"""Copa del Rey 2009/10 - Sevilla beat Atletico Madrid in Barcelona."""')
rep('copadelrey2008-09.json', 'copadelrey2009-10.json')
rep('"First Elimination Round": "First round", "Second Elimination Round": "Second round",\n              "Third Elimination Round": "Third round", "Round 3": "Third round", "1/16 Finals": "Last 32"',
    '"Primera Eliminatoria": "First round", "Segunda Eliminatoria": "Second round",\n              "Tercera Eliminatoria": "Third round", "1/16 Finals": "Last 32"')
rep('<div class="fc-k">Final &#183; Estadio de Mestalla, Valencia &#183; 13 May 2009</div>',
    '<div class="fc-k">Final &#183; Camp Nou, Barcelona &#183; 19 May 2010</div>')
rep('<div class="fc-t"><span>Athletic Club</span>{crest("Athletic Club", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Atl&#233;tico Madrid</span>{crest("Atl&#233;tico de Madrid", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;4</div>', '<div class="fc-sc">0&#8211;2</div>')
rep('<div class="fc-t">{crest("FC Barcelona", root="../", cls="fc-cr")}<span>Barcelona</span></div>',
    '<div class="fc-t">{crest("Sevilla FC", root="../", cls="fc-cr")}<span>Sevilla</span></div>')
rep('<div class="fc-sub">4&#8211;1 in Valencia &#183; the source prints no scorers for this final</div>',
    '<div class="fc-sub">2&#8211;0 at the Camp Nou &#183; the source prints no scorers for this final</div>')
rep('{cl_row(1, "Mestalla, Valencia &#183; 13 May", "Athletic Club", "FC Barcelona", 1, 4, "", "", "", "")}',
    '{cl_row(1, "Camp Nou, Barcelona &#183; 19 May", "Atl&#233;tico Madrid", "Sevilla FC", 0, 2, "", "", "", "")}')
rep('facts = [("Winner", "FC Barcelona"), ("Final", "4&#8211;1 v Athletic Club"),\n             ("Final venue", "Estadio de Mestalla, Valencia"), ("Final date", "13 May 2009"),',
    'facts = [("Winner", "Sevilla FC"), ("Final", "2&#8211;0 v Atl&#233;tico Madrid"),\n             ("Final venue", "Camp Nou, Barcelona"), ("Final date", "19 May 2010"),')
rep('&#183; 23 August 2008 &#8212; 13 May 2009', '&#183; 22 August 2009 &#8212; 19 May 2010')
rep('<div class="meta">Estadio de Mestalla, Valencia &#183; 13 May 2009</div>',
    '<div class="meta">Camp Nou, Barcelona &#183; 19 May 2010</div>')
rep('Barcelona won the 2009 Copa del Rey 4&#8211;1 against Athletic Club at Mestalla in Valencia on 13 May 2009. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Barcelona had beaten Espanyol 3&#8211;2 on aggregate in the quarter-final and Mallorca 3&#8211;1 over two legs in the semi-final; Athletic had knocked out Sevilla 4&#8211;2.',
    'Sevilla won the 2010 Copa del Rey 2&#8211;0 against Atl&#233;tico Madrid at the Camp Nou on 19 May 2010. The source prints the score only, without scorers, so the final&#8217;s goals are not named here. Sevilla had beaten Barcelona over two legs in the last 16 and Getafe 2&#8211;1 on aggregate in the semi-final; Atl&#233;tico had knocked out Racing 6&#8211;3 in theirs.')
rep('The three elimination rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged.',
    'The three elimination rounds were single matches; the last 32, last 16, quarter-finals and semi-finals were two-legged.')
rep('no verified footage of the 2009 final has been checked', 'no verified footage of the 2010 final has been checked')
rep('RSSSF archive of the 2008/09 Spanish season.', 'RSSSF archive of the 2009/10 Spanish season.')
rep('season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>',
    'season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a>')
rep('<h3>Season 2008/09</h3>', '<h3>Season 2009/10</h3>')
rep('"Copa del Rey 2008/09 — Anno Zero"', '"Copa del Rey 2009/10 — Anno Zero"')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09"',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10"')
rep('foot_season="Season 2008/09", foot_src=SRC_2008', 'foot_season="Season 2009/10", foot_src=SRC_2009')
rep('"copa-del-rey-2008-09.html"', '"copa-del-rey-2009-10.html"')
rep('print("copa 2009 built:"', 'print("copa 2010 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_copa_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_copa_2010(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),'
new = '  ("Copa del Rey", "Spain", "81 ties &#183; first round to the final", "open", "c/copa-del-rey-2009-10.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_copa_2010')
