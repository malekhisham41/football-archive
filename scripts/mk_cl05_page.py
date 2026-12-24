p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_cl_2004(')
j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_cl_2004():\n    """UEFA Champions League 2003/04 - Porto\'s year."""',
 'def build_cl_2005():\n    """UEFA Champions League 2004/05 - Liverpool in Istanbul."""'),
('cl2004.json', 'cl2005.json'),
('champions-league-2003-04.html', 'champions-league-2004-05.html'),
('season-2003-04.html', 'season-2004-05.html'),
('Season 2003/04', 'Season 2004/05'),
('Champions League 2003/04 — Anno Zero', 'Champions League 2004/05 — Anno Zero'),
('nav_label="Season 2003/04"', 'nav_label="Season 2004/05"'),
('foot_season="Season 2003/04", foot_src=SRC_2003', 'foot_season="Season 2004/05", foot_src=SRC_2004'),
('cl 2004 built:', 'cl 2005 built:'),
('club/cl2003-', 'club/cl2004-'),
('<div class="fc-k">Final &#183; Arena auf Schalke, Gelsenkirchen &#183; 26 May 2004</div>',
 '<div class="fc-k">Final &#183; Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div>'),
('''        <div class="fc-t"><span>Monaco</span>{crest("AS Monaco", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;3</div>
        <div class="fc-t">{crest("FC Porto", root="../", cls="fc-cr")}<span>Porto</span></div>''',
 '''        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;3</div>
        <div class="fc-t">{crest("Milan AC", root="../", cls="fc-cr")}<span>Milan</span></div>'''),
('      <div class="fc-sub">Porto\'s second European Cup, a year after the UEFA Cup</div>\n      <div class="fc-goals"><span></span><span>Carlos Alberto 39&#8242;, Deco 71&#8242;, Alenichev 75&#8242;</span></div>',
 '      <div class="fc-sub">3&#8211;3 after extra time &#183; Liverpool won 3&#8211;2 on penalties</div>\n      <div class="fc-goals"><span>Gerrard 54&#8242;, Smicer 56&#8242;, Alonso 60&#8242;</span><span>Maldini 1&#8242;, Crespo 38&#8242;, 43&#8242;</span></div>'),
('{cl_row(1, "Arena auf Schalke, Gelsenkirchen &#183; 26 May", "AS Monaco", "FC Porto", 0, 3, "", "", gh1, ga1)}',
 '{cl_row(1, "Ataturk Olympic Stadium, Istanbul &#183; 25 May &#183; att. after extra time", "Liverpool", "Milan AC", 3, 3, "", "", gh1, ga1)}'),
('''    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "16 September 2003"), ("Final", "26 May 2004 &#183; Gelsenkirchen"),
             ("Champions", "Porto")]''',
 '''    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "14 September 2004"), ("Final", "25 May 2005 &#183; Istanbul"),
             ("Champions", "Liverpool")]'''),
('<div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 16 September 2003 — 26 May 2004</div>',
 '<div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 14 September 2004 — 25 May 2005</div>'),
('    <div class="meta">Arena auf Schalke, Gelsenkirchen &#183; 26 May 2004</div></div>',
 '    <div class="meta">Ataturk Olympic Stadium, Istanbul &#183; 25 May 2005</div></div>'),
("""  <p class="lede" style="margin-top:26px">Jose Mourinho's Porto won the European Cup a year after taking the UEFA Cup, and they did it the hard way: Monaco had knocked out Real Madrid and Chelsea, but Porto scored three times in the second half through Carlos Alberto, Deco and Alenichev. The season was the first with a single group stage: sixteen teams went straight from the groups to the last sixteen, and the second group phase of the previous four years was gone.</p>""",
 """  <p class="lede" style="margin-top:26px">Liverpool won their fifth European Cup from three goals down at half-time. Paolo Maldini scored after a minute, Hernan Crespo twice before the break, and then Steven Gerrard, Vladimir Smicer and Xabi Alonso, from the rebound of his own saved penalty, levelled inside seven second-half minutes. Jerzy Dudek saved from Andriy Shevchenko in the shoot-out, which Liverpool won 3&#8211;2.</p>"""),
('the RSSSF archive of the UEFA Champions League and UEFA Cup 2003/04', 'the RSSSF archive of the UEFA Champions League and UEFA Cup 2004/05'),
('  ("Champions League", "Europe", "Not built yet", "mapped", ""),',
 '  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Istanbul", "open", "c/champions-league-2004-05.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)
s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("Champions League", "Europe", "Not built yet", "mapped", ""),',
              '  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Istanbul", "open", "c/champions-league-2004-05.html"),', 1)
s = s.replace('build_cl_2004(); ', 'build_cl_2004(); build_cl_2005(); '
              'build_cl_club_pages_2002("cl2005.json", "cl2004-", "2004/05", "champions-league-2004-05.html", SRC_2004); ', 1)
open(p, 'w').write(s)
print('ok')
