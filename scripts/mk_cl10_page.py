p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_cl_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new)

rep('def build_cl_2009():', 'def build_cl_2010():')
rep('"""UEFA Champions League 2008/09 - Barcelona beat Manchester United in Rome."""',
    '"""UEFA Champions League 2009/10 - Internazionale beat Bayern Munchen in Madrid."""')
rep('cl2009.json', 'cl2010.json')
rep('club/cl2008-', 'club/cl2009-')
rep('<div class="fc-k">Final &#183; Stadio Olimpico, Roma &#183; 27 May 2009</div>',
    '<div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 22 May 2010</div>')
rep('<div class="fc-t"><span>Barcelona</span>{crest("FC Barcelona", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Internazionale</span>{crest("Internazionale", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">2&#8211;0</div>', '<div class="fc-sc">2&#8211;0</div>')
rep('<div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>',
    '<div class="fc-t">{crest("Bayern M&#252;nchen", root="../", cls="fc-cr")}<span>Bayern M&#252;nchen</span></div>')
rep('<div class="fc-sub">Eto&#8217;o after 10 minutes, Messi on 70</div>',
    '<div class="fc-sub">Diego Milito on 35 and 70</div>')
rep('<div class="fc-goals"><span>Eto&#8217;o 10&#8242;, Messi 70&#8242;</span><span></span></div>',
    '<div class="fc-goals"><span>Milito 35&#8242;, 70&#8242;</span><span></span></div>')
rep('{cl_row(1, "Stadio Olimpico, Roma &#183; 27 May", "FC Barcelona", "Manchester United", 2, 0, "", "", *es_scorers("Etoo 10, Messi 70", 2, 0))}',
    '{cl_row(1, "Bernab&#233;u, Madrid &#183; 22 May", "Internazionale", "Bayern M&#252;nchen", 2, 0, "", "", *es_scorers("Milito 35, 70", 2, 0))}')
rep('("Opened", "16 September 2008"), ("Final", "27 May 2009 &#183; Roma")',
    '("Opened", "15 September 2009"), ("Final", "22 May 2010 &#183; Madrid")')
rep('("Champions", "Barcelona")', '("Champions", "Internazionale")')
rep('&#183; 16 September 2008 &#8212; 27 May 2009', '&#183; 15 September 2009 &#8212; 22 May 2010')
rep('<div class="meta">Stadio Olimpico, Roma &#183; 27 May 2009</div>',
    '<div class="meta">Estadio Santiago Bernab&#233;u, Madrid &#183; 22 May 2010</div>')
rep('Barcelona won the 2009 Champions League 2&#8211;0 against Manchester United in Rome, Samuel Eto&#8217;o opening the scoring after 10 minutes and Lionel Messi adding the second on 70. Barcelona had knocked out Bayern M&#252;nchen, Lyon and Chelsea on the way; United, the holders, had beaten Inter, Porto and Arsenal.',
    'Internazionale won the 2010 Champions League 2&#8211;0 against Bayern M&#252;nchen at the Bernab&#233;u in Madrid, Diego Milito scoring on 35 and 70 minutes. It was Inter&#8217;s first European Cup since 1965 and Jos&#233; Mourinho&#8217;s second, after Porto in 2004. Inter had knocked out Chelsea, CSKA Moskva and holders Barcelona on the way; Bayern had beaten Fiorentina, Manchester United and Lyon.')
rep('UEFA Champions League and UEFA Cup 2008/09', 'UEFA Champions League and UEFA Cup 2009/10')
rep('no verified footage of this final has been checked', 'no verified footage of this final has been checked')
rep('season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>',
    'season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a>')
rep('<h3>Season 2008/09</h3>', '<h3>Season 2009/10</h3>')
rep('"Champions League 2008/09 — Anno Zero"', '"Champions League 2009/10 — Anno Zero"')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09"',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10"')
rep('foot_season="Season 2008/09", foot_src=SRC_2008', 'foot_season="Season 2009/10", foot_src=SRC_2009')
rep('"champions-league-2008-09.html"', '"champions-league-2009-10.html"')
rep('print("cl 2009 built:"', 'print("cl 2010 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_cl_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = ('build_cl_2010(); build_cl_club_pages_2002("cl2010.json", "cl2009-", "2009/10", '
        '"champions-league-2009-10.html", SRC_2009); ')
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("Champions League", "Europe", "Not built yet", "mapped", ""),'
new = '  ("Champions League", "Europe", "32 clubs &#183; 8 groups &#183; knockout from the last 16", "open", "c/champions-league-2009-10.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_cl_2010')
