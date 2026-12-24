p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_copa_2003(')
j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_copa_2003():\n    """Copa del Rey 2002/03 - Mallorca beat Recreativo in Elche."""',
 'def build_copa_2004():\n    """Copa del Rey 2003/04 - Zaragoza beat Real Madrid in extra time in Barcelona."""'),
('copadelrey2003.json', 'copadelrey2004.json'),
('copa-del-rey-2002-03.html', 'copa-del-rey-2003-04.html'),
('season-2002-03.html', 'season-2003-04.html'),
('Season 2002/03', 'Season 2003/04'),
('Copa del Rey 2002/03 — Anno Zero', 'Copa del Rey 2003/04 — Anno Zero'),
('nav_label="Season 2002/03"', 'nav_label="Season 2003/04"'),
('foot_season="Season 2002/03", foot_src=SRC_2002', 'foot_season="Season 2003/04", foot_src=SRC_2003'),
('copa 2003 built:', 'copa 2004 built:'),
('<div class="fc-k">Final &#183; Martinez Valero, Elche &#183; 28 June 2003 &#183; 35,000</div>',
 '<div class="fc-k">Final &#183; Lluis Companys, Barcelona &#183; 17 March 2004</div>'),
('''        <div class="fc-t"><span>Mallorca</span>{crest("Mallorca", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;0</div>
        <div class="fc-t">{crest("Recreativo Huelva", root="../", cls="fc-cr")}<span>Recreativo Huelva</span></div>''',
 '''        <div class="fc-t"><span>Real Madrid</span>{crest("Real Madrid", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;3</div>
        <div class="fc-t">{crest("Real Zaragoza", root="../", cls="fc-cr")}<span>Real Zaragoza</span></div>'''),
('      <div class="fc-sub">Mallorca\'s first Copa del Rey, in their third final</div>\n      <div class="fc-goals"><span>Pandiani 20&#8242; pen, Etoo 73&#8242;, 84&#8242;</span><span></span></div>',
 '      <div class="fc-sub">After extra time &#183; Zaragoza\'s sixth Copa del Rey</div>\n      <div class="fc-goals"><span>Beckham 23&#8242;, Roberto Carlos 47&#8242;</span><span>Dani 28&#8242;, Villa 44&#8242; pen, Galletti 111&#8242;</span></div>'),
('{cl_row(1, "Martinez Valero, Elche &#183; 28 Jun &#183; att. 35,000", "Mallorca", "Recreativo Huelva", 3, 0, "", "", *es_scorers("Pandiani 20, Etoo 73, 84", 3, 0))}',
 '{cl_row(1, "Lluis Companys, Barcelona &#183; 17 Mar &#183; after extra time", "Real Madrid", "Real Zaragoza", 2, 3, "", "", *es_scorers("Beckham 23, Roberto Carlos 47", 2, 3))}'),
('''    facts = [("Winner", "Mallorca"), ("Final", "3&#8211;0 v Recreativo Huelva"),
             ("Final venue", "Martinez Valero, Elche"), ("Final date", "28 June 2003"),''',
 '''    facts = [("Winner", "Real Zaragoza"), ("Final", "3&#8211;2 v Real Madrid, after extra time"),
             ("Final venue", "Lluis Companys, Barcelona"), ("Final date", "17 March 2004"),'''),
('<div class="comp-sub">81 clubs &#183; preliminary round to the final &#183; August 2002 — 28 June 2003</div>',
 '<div class="comp-sub">81 clubs &#183; first round to the final &#183; August 2003 — 17 March 2004</div>'),
('    <div class="meta">Martinez Valero, Elche &#183; 28 June 2003</div></div>',
 '    <div class="meta">Lluis Companys, Barcelona &#183; 17 March 2004</div></div>'),
("""  <p class="lede" style="margin-top:26px">Mallorca won the 2003 Copa del Rey with three goals in the second half at Elche's Martinez Valero: Walter Pandiani from the penalty spot after twenty minutes, then two from Samuel Etoo in the last twenty. Recreativo Huelva, in the first division for the first time, had reached the final by beating Osasuna in the semi-final. The match was played on 28 June, weeks after the league had finished, because the competition had been squeezed by the clubs' European and league fixtures.</p>""",
 """  <p class="lede" style="margin-top:26px">Real Zaragoza won the 2004 Copa del Rey in extra time in Barcelona, Luciano Galletti scoring the winner in the 111th minute after David Villa had put them ahead from the penalty spot and Dani had equalised twice over. Real Madrid, who had beaten Sevilla in the semi-final, led twice themselves through David Beckham and Roberto Carlos. It was Zaragoza's sixth Copa del Rey, and the last final played before the trophy went to the Vicente Calderon the following season.</p>"""),
('the RSSSF archive of the Spanish cups 2002/03', 'the RSSSF archive of the Spanish cups 2003/04'),
('  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),',
 '  ("Copa del Rey", "Spain", "81 clubs &#183; first round to the final", "open", "c/copa-del-rey-2003-04.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)
# the 2004 source prints no lineups for the final
k = b.index('    lineups = """')
k2 = b.index('"""', b.index('Referee', k)) + 3
b = b[:k] + '    lineups = ""\n' + b[k2:]
s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),',
              '  ("Copa del Rey", "Spain", "81 clubs &#183; first round to the final", "open", "c/copa-del-rey-2003-04.html"),', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_copa_2004(); ', 1)
open(p, 'w').write(s)
print('ok')
