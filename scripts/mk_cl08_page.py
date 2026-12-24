import re
p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
start = next(i for i, l in enumerate(lines) if l.startswith('def build_cl_2007():'))
end = next(i for i, l in enumerate(lines) if i > start and l.startswith('def build_cl_2003():'))
fn = '\n'.join(lines[start:end]).rstrip('\n')

def rep(old, new, n=1):
    global fn
    assert old in fn, 'MISSING: ' + old[:70]
    fn = fn.replace(old, new, n)

rep('def build_cl_2007():', 'def build_cl_2008():')
rep('"""UEFA Champions League 2006/07 - Milan beat Liverpool in Athens."""',
    '"""UEFA Champions League 2007/08 - Manchester United beat Chelsea on penalties in Moscow."""')
rep('cl2007.json', 'cl2008.json')
rep('g1, qf, sf, final = d["g1"], d["qf"], d["sf"], d["final"]',
    'g1, r16, qf, sf, final = d["g1"], d["r16"], d["qf"], d["sf"], d["final"]')
rep('club/cl2006-', 'club/cl2007-')
rep('<div class="fc-k">Final &#183; Olympic Stadium, Athens &#183; 23 May 2007</div>',
    '<div class="fc-k">Final &#183; Luzhniki Stadium, Moskva &#183; 21 May 2008</div>')
rep('<div class="fc-t"><span>Milan</span>{crest("Milan AC", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">2&#8211;1</div>', '<div class="fc-sc">1&#8211;1</div>')
rep('<div class="fc-t">{crest("Liverpool", root="../", cls="fc-cr")}<span>Liverpool</span></div>',
    '<div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>')
rep('<div class="fc-sub">Filippo Inzaghi twice &#183; Milan&#8217;s seventh European Cup, two years after Istanbul</div>',
    '<div class="fc-sub">1&#8211;1 after extra time &#183; Manchester United won 6&#8211;5 on penalties</div>')
rep('<div class="fc-goals"><span>Inzaghi 45&#8242;, 82&#8242;</span><span>Kuyt 89&#8242;</span></div>',
    '<div class="fc-goals"><span>Ronaldo 26&#8242;</span><span>Lampard 45&#8242;</span></div>')
rep('{cl_row(1, "Olympic Stadium, Athens &#183; 23 May", "Milan AC", "Liverpool", 2, 1, "", "", *es_scorers("Inzaghi 45, 82; Kuyt 89", 2, 1))}',
    '{cl_row(1, "Luzhniki Stadium, Moskva &#183; 21 May", "Manchester United", "Chelsea", 1, 1, "", "", *es_scorers("Ronaldo 26; Lampard 45", 1, 1))}')
rep('("Opened", "12 September 2006"), ("Final", "23 May 2007 &#183; Athens")',
    '("Opened", "18 September 2007"), ("Final", "21 May 2008 &#183; Moskva")')
rep('("Champions", "Milan")', '("Champions", "Manchester United")')
rep('<div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 14 September 2004 — 25 May 2005</div>',
    '<div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 18 September 2007 &#8212; 21 May 2008</div>')
rep('<div class="meta">Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div>',
    '<div class="meta">Luzhniki Stadium, Moskva &#183; 21 May 2008</div>')
rep('Milan won the 2007 Champions League 2&#8211;1 against Liverpool in Athens, Filippo Inzaghi scoring in first-half stoppage time and again on 82 minutes before Dirk Kuyt pulled one back. It was Milan&#8217;s seventh European Cup and a rematch of the 2005 final in Istanbul, which Liverpool had won on penalties.',
    'Manchester United won the 2008 Champions League by beating Chelsea 6&#8211;5 on penalties after a 1&#8211;1 draw in Moscow, Edwin van der Sar saving Nicolas Anelka&#8217;s kick after John Terry had missed his. Cristiano Ronaldo had headed United ahead on 26 minutes and Frank Lampard equalised before half-time. It was United&#8217;s third European Cup, forty years after their first, and the first all-English final.')
rep('{ties(qf, "Quarter-finals", 10)}\n  {ties(sf, "Semi-finals", 11)}',
    '{ties(r16, "Round of 16", 10)}\n  {ties(qf, "Quarter-finals", 11)}\n  {ties(sf, "Semi-finals", 12)}')
rep('<div class="sec-head" id="clubs"><div class="no">12</div>', '<div class="sec-head" id="clubs"><div class="no">13</div>')
rep("the knockouts with both legs and the aggregate, and the final. Not carried:",
    "the knockouts from the round of 16 to the final with both legs and the aggregate, and the final. Not carried:")
rep('UEFA Champions League and UEFA Cup 2006/07', 'UEFA Champions League and UEFA Cup 2007/08')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2007/08</h3>')
rep('"Champions League 2006/07 — Anno Zero"', '"Champions League 2007/08 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2007-08.html", nav_label="Season 2007/08"')
rep('foot_season="Season 2006/07", foot_src=SRC_2003', 'foot_season="Season 2007/08", foot_src=SRC_2007')
rep('"champions-league-2006-07.html"', '"champions-league-2007-08.html"')
rep('print("cl 2007 built:"', 'print("cl 2008 built:"')

# insert the new function before build_cl_2003
i = next(i for i, l in enumerate(lines) if l.startswith('def build_cl_2003():'))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

# fix the two stale strings left on the published 2006/07 page
old = '<div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 14 September 2004 — 25 May 2005</div>'
new = '<div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 12 September 2006 &#8212; 23 May 2007</div>'
assert old in src
src = src.replace(old, new, 1)
old = '<div class="meta">Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div>'
new = '<div class="meta">Olympic Stadium, Athens &#183; 23 May 2007</div>'
assert old in src
src = src.replace(old, new, 1)

# wire the build call next to the other 2007/08 pieces
call = ('build_cl_2008(); build_cl_club_pages_2002("cl2008.json", "cl2007-", "2007/08", '
        '"champions-league-2007-08.html", SRC_2007); ')
anchor = 'build_season_2008(); '
assert anchor in src and 'build_cl_2008()' not in src.split('def build_cl_2008')[0]
src = src.replace(anchor, anchor + call, 1)

old = '  ("Champions League", "Europe", "Not built yet", "mapped", ""),'
new = '  ("Champions League", "Europe", "32 clubs &#183; 8 groups &#183; knockout from the last 16", "open", "c/champions-league-2007-08.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_cl_2008')
