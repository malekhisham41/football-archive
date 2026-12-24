p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_league_cup_2003(')
j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_league_cup_2003():\n    """League Cup 2002/03 - Liverpool beat Manchester United in Cardiff."""',
 'def build_league_cup_2004():\n    """League Cup 2003/04 - Middlesbrough\'s first major trophy."""'),
('leagcup2003.json', 'leagcup2004.json'),
('league-cup-2002-03.html', 'league-cup-2003-04.html'),
('season-2002-03.html', 'season-2003-04.html'),
('Season 2002/03', 'Season 2003/04'),
('League Cup 2002/03 — Anno Zero', 'League Cup 2003/04 — Anno Zero'),
('nav_label="Season 2002/03"', 'nav_label="Season 2003/04"'),
('foot_season="Season 2002/03", foot_src=SRC_2002', 'foot_season="Season 2003/04", foot_src=SRC_2003'),
('league cup 2003 built:', 'league cup 2004 built:'),
('<div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 2 March 2003</div>',
 '<div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 29 February 2004</div>'),
('''        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>''',
 '''        <div class="fc-t"><span>Bolton Wanderers</span>{crest("Bolton Wanderers", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;2</div>
        <div class="fc-t">{crest("Middlesbrough", root="../", cls="fc-cr")}<span>Middlesbrough</span></div>'''),
('      <div class="fc-sub">Liverpool\'s second trophy in three seasons under Gerard Houllier</div>\n      <div class="fc-goals"><span>Gerrard 39&#8242;, Owen 86&#8242;</span><span></span></div>',
 '      <div class="fc-sub">Middlesbrough\'s first major trophy, in Steve McClaren\'s third season</div>\n      <div class="fc-goals"><span>Davies 21&#8242;</span><span>Job 2&#8242;, Zenden 7&#8242; pen</span></div>'),
('{cl_row(1, "Millennium Stadium, Cardiff &#183; 2 Mar", "Liverpool", "Manchester United", 2, 0, "", "", *es_scorers("Gerrard 39, Owen 86", 2, 0))}',
 '{cl_row(1, "Millennium Stadium, Cardiff &#183; 29 Feb", "Bolton Wanderers", "Middlesbrough", 1, 2, "", "", *es_scorers("Davies 21", 1, 2))}'),
('    facts = [("Winner", "Liverpool"), ("Final", "2&#8211;0 v Manchester United"),\n             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "2 March 2003"),',
 '    facts = [("Winner", "Middlesbrough"), ("Final", "2&#8211;1 v Bolton Wanderers"),\n             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "29 February 2004"),'),
('<div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2002 — 2 March 2003</div>',
 '<div class="comp-sub">{total} matches &#183; first round to the final &#183; August 2003 — 29 February 2004</div>'),
('    <div class="meta">Millennium Stadium, Cardiff &#183; 2 March 2003</div></div>',
 '    <div class="meta">Millennium Stadium, Cardiff &#183; 29 February 2004</div></div>'),
("""  <p class="lede" style="margin-top:26px">Steven Gerrard's low drive after 39 minutes and Michael Owen's finish six minutes from time won Liverpool the 2003 League Cup at Cardiff's Millennium Stadium, against a Manchester United side that had knocked out Blackburn in the semi-final. Liverpool had needed extra time to get past Sheffield United in theirs, Owen scoring the second leg's second goal in the 107th minute to win the tie 3&#8211;2 on aggregate.</p>""",
 """  <p class="lede" style="margin-top:26px">Middlesbrough won their first major trophy with two goals in the opening seven minutes at Cardiff: Boudewijn Zenden from the penalty spot, then Joseph-Desire Job, either side of nothing much, and Kevin Davies pulled one back for Bolton on 21 minutes. They had beaten Arsenal over two legs in the semi-final, 1&#8211;0 at Highbury and 2&#8211;1 at the Riverside.</p>"""),
('the RSSSF archive of the 2002/03 English season', 'the RSSSF archive of the 2003/04 English season'),
('  ("League Cup", "England", "Not built yet", "mapped", ""),',
 '  ("League Cup", "England", "Every round from the first to the final, semi-finals as ties", "open", "c/league-cup-2003-04.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)
s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("League Cup", "England", "Not built yet", "mapped", ""),',
              '  ("League Cup", "England", "Every round from the first to the final, semi-finals as ties", "open", "c/league-cup-2003-04.html"),', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_league_cup_2004(); ', 1)
open(p, 'w').write(s)
print('ok')
