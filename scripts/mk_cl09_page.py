p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_cl_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new)

rep('def build_cl_2008():', 'def build_cl_2009():')
rep('"""UEFA Champions League 2007/08 - Manchester United beat Chelsea on penalties in Moscow."""',
    '"""UEFA Champions League 2008/09 - Barcelona beat Manchester United in Rome."""')
rep('cl2008.json', 'cl2009.json')
rep('club/cl2007-', 'club/cl2008-')
rep('<div class="fc-k">Final &#183; Luzhniki Stadium, Moskva &#183; 21 May 2008</div>',
    '<div class="fc-k">Final &#183; Stadio Olimpico, Roma &#183; 27 May 2009</div>')
rep('<div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Barcelona</span>{crest("FC Barcelona", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;1</div>', '<div class="fc-sc">2&#8211;0</div>')
rep('<div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>',
    '<div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>')
rep('<div class="fc-sub">1&#8211;1 after extra time &#183; Manchester United won 6&#8211;5 on penalties</div>',
    '<div class="fc-sub">Eto&#8217;o after 10 minutes, Messi on 70</div>')
rep('<div class="fc-goals"><span>Ronaldo 26&#8242;</span><span>Lampard 45&#8242;</span></div>',
    '<div class="fc-goals"><span>Eto&#8217;o 10&#8242;, Messi 70&#8242;</span><span></span></div>')
rep('{cl_row(1, "Luzhniki Stadium, Moskva &#183; 21 May", "Manchester United", "Chelsea", 1, 1, "", "", *es_scorers("Ronaldo 26; Lampard 45", 1, 1))}',
    '{cl_row(1, "Stadio Olimpico, Roma &#183; 27 May", "FC Barcelona", "Manchester United", 2, 0, "", "", *es_scorers("Etoo 10, Messi 70", 2, 0))}')
rep('("Opened", "18 September 2007"), ("Final", "21 May 2008 &#183; Moskva")',
    '("Opened", "16 September 2008"), ("Final", "27 May 2009 &#183; Roma")')
rep('("Champions", "Manchester United")', '("Champions", "Barcelona")')
rep('&#183; 18 September 2007 &#8212; 21 May 2008', '&#183; 16 September 2008 &#8212; 27 May 2009')
rep('<div class="meta">Luzhniki Stadium, Moskva &#183; 21 May 2008</div>',
    '<div class="meta">Stadio Olimpico, Roma &#183; 27 May 2009</div>')
rep('Manchester United won the 2008 Champions League by beating Chelsea 6&#8211;5 on penalties after a 1&#8211;1 draw in Moscow, Edwin van der Sar saving Nicolas Anelka&#8217;s kick after John Terry had missed his. Cristiano Ronaldo had headed United ahead on 26 minutes and Frank Lampard equalised before half-time. It was United&#8217;s third European Cup, forty years after their first, and the first all-English final.',
    'Barcelona won the 2009 Champions League 2&#8211;0 against Manchester United in Rome, Samuel Eto&#8217;o opening the scoring after 10 minutes and Lionel Messi adding the second on 70. Barcelona had knocked out Bayern M&#252;nchen, Lyon and Chelsea on the way; United, the holders, had beaten Inter, Porto and Arsenal.')
rep('UEFA Champions League and UEFA Cup 2007/08', 'UEFA Champions League and UEFA Cup 2008/09')
rep('no verified footage of this final has been checked', 'no verified footage of this final has been checked')
rep('season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2007/08</h3>', '<h3>Season 2008/09</h3>')
rep('"Champions League 2007/08 — Anno Zero"', '"Champions League 2008/09 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"champions-league-2007-08.html"', '"champions-league-2008-09.html"')
rep('print("cl 2008 built:"', 'print("cl 2009 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_cl_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = ('build_cl_2009(); build_cl_club_pages_2002("cl2009.json", "cl2008-", "2008/09", '
        '"champions-league-2008-09.html", SRC_2008); ')
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("Champions League", "Europe", "Not built yet", "mapped", ""),'
new = '  ("Champions League", "Europe", "32 clubs &#183; 8 groups &#183; knockout from the last 16", "open", "c/champions-league-2008-09.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_cl_2009')
