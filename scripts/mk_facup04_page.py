p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_fa_cup_2003(')
j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_fa_cup_2003():\n    """FA Cup 2002/03 - Arsenal retain it, Southampton take the UEFA Cup place."""',
 'def build_fa_cup_2004():\n    """FA Cup 2003/04 - Manchester United beat Millwall in Cardiff."""'),
('facup2003.json', 'facup2004.json'),
('fa-cup-2002-03.html', 'fa-cup-2003-04.html'),
('season-2002-03.html', 'season-2003-04.html'),
('Season 2002/03', 'Season 2003/04'),
('FA Cup 2002/03 — Anno Zero', 'FA Cup 2003/04 — Anno Zero'),
('nav_label="Season 2002/03"', 'nav_label="Season 2003/04"'),
('foot_season="Season 2002/03", foot_src=SRC_2002', 'foot_season="Season 2003/04", foot_src=SRC_2003'),
('fa cup 2003 built:', 'fa cup 2004 built:'),
('<div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 17 May 2003 &#183; 73,726</div>',
 '<div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 22 May 2004 &#183; 71,350</div>'),
('''        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;0</div>
        <div class="fc-t">{crest("Southampton", root="../", cls="fc-cr")}<span>Southampton</span></div>''',
 '''        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;0</div>
        <div class="fc-t">{crest("Millwall", root="../", cls="fc-cr")}<span>Millwall</span></div>'''),
('      <div class="fc-sub">Arsenal retained the cup; Southampton took the UEFA Cup place</div>\n      <div class="fc-goals"><span>Pires 38&#8242;</span><span></span></div>',
 '      <div class="fc-sub">United\'s eleventh FA Cup &#183; Millwall the first side from outside the Premier League to reach a final since 1992</div>\n      <div class="fc-goals"><span>Ronaldo 44&#8242;, Van Nistelrooy 65&#8242; pen, 81&#8242;</span><span></span></div>'),
('{cl_row(1, "Millennium Stadium, Cardiff &#183; 17 May &#183; att. 73,726", "Arsenal", "Southampton", 1, 0, "", "", *es_scorers("Pires 38", 1, 0))}',
 '{cl_row(1, "Millennium Stadium, Cardiff &#183; 22 May &#183; att. 71,350", "Manchester United", "Millwall", 3, 0, "", "", *es_scorers("Ronaldo 44, Van Nistelrooy 65pen, 81", 3, 0))}'),
('    facts = [("Winner", "Arsenal"), ("Final", "1&#8211;0 v Southampton"), ("Final date", "17 May 2003"),',
 '    facts = [("Winner", "Manchester United"), ("Final", "3&#8211;0 v Millwall"), ("Final date", "22 May 2004"),'),
('<div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2002 — 17 May 2003</div>',
 '<div class="comp-sub">{total} matches &#183; first round to the final &#183; November 2003 — 22 May 2004</div>'),
('    <div class="meta">Millennium Stadium, Cardiff &#183; 17 May 2003</div></div>',
 '    <div class="meta">Millennium Stadium, Cardiff &#183; 22 May 2004</div></div>'),
("""  <p class="lede" style="margin-top:26px">Arsenal kept the cup with a single goal: Robert Pires, played through after 38 minutes, past Antti Niemi. Southampton had beaten Watford in the semi-final and left with nothing, though the source records that they took the UEFA Cup place because Arsenal had already qualified for the Champions League. The final was played in Cardiff for the third year running while Wembley was rebuilt.</p>""",
 """  <p class="lede" style="margin-top:26px">Manchester United won the 2004 FA Cup with two goals from Ruud van Nistelrooy and one from Cristiano Ronaldo against Millwall, the First Division side who had beaten Sunderland in the semi-final at Old Trafford. It was United's eleventh FA Cup, and the last final played in Cardiff before Wembley reopened.</p>"""),
('no verified footage of the 2003 final has been checked yet', 'no verified footage of the 2004 final has been checked yet'),
('the RSSSF archive of the 2002/03 FA Cup', 'the RSSSF archive of the 2003/04 FA Cup'),
('  ("FA Cup", "England", "Not built yet", "mapped", ""),',
 '  ("FA Cup", "England", "Every round from the first to the final, replays and all", "open", "c/fa-cup-2003-04.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)

# the 2004 page does not carry lineups
k = b.index('    lineups = """')
k2 = b.index('"""', b.index('Manager:', k)) + 3
b = b[:k] + '    lineups = ""\n' + b[k2:]

s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("FA Cup", "England", "Not built yet", "mapped", ""),',
              '  ("FA Cup", "England", "Every round from the first to the final, replays and all", "open", "c/fa-cup-2003-04.html"),', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_fa_cup_2004(); ', 1)
open(p, 'w').write(s)
print('ok')
