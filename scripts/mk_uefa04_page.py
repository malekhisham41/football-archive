import subprocess
subprocess.run(['git', 'checkout', '--', 'build.py'], cwd='/workspace/site', check=True)

p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_uefa_2003(')
j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_uefa_2003():\n    """UEFA Cup 2002/03 - Porto beat Celtic in Seville."""',
 'def build_uefa_2004():\n    """UEFA Cup 2003/04 - Valencia beat Marseille in Gothenburg."""'),
('uefa2003.json', 'uefa2004.json'),
('uefa-cup-2002-03.html', 'uefa-cup-2003-04.html'),
('season-2002-03.html', 'season-2003-04.html'),
('Season 2002/03', 'Season 2003/04'),
('UEFA Cup 2002/03 — Anno Zero', 'UEFA Cup 2003/04 — Anno Zero'),
('nav_label="Season 2002/03"', 'nav_label="Season 2003/04"'),
('foot_season="Season 2002/03", foot_src=SRC_2002', 'foot_season="Season 2003/04", foot_src=SRC_2003'),
('uefa 2003 built:', 'uefa 2004 built:'),
('<div class="fc-k">Final &#183; Olimpico, Sevilla &#183; 21 May 2003</div>',
 '<div class="fc-k">Final &#183; Nea Ullevi, Gothenburg &#183; 19 May 2004</div>'),
('''        <div class="fc-t"><span>Celtic</span>{crest("Celtic", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;3</div>
        <div class="fc-t">{crest("FC Porto", root="../", cls="fc-cr")}<span>Porto</span></div>''',
 '''        <div class="fc-t"><span>Valencia</span>{crest("Valencia", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;0</div>
        <div class="fc-t">{crest("Olympique Marseille", root="../", cls="fc-cr")}<span>Marseille</span></div>'''),
('      <div class="fc-sub">After extra time &#183; Jose Mourinho\'s first European trophy</div>\n      <div class="fc-goals"><span>Larsson 47&#8242;, 57&#8242;</span><span>Derlei 45+1&#8242;, 115&#8242;, Alenichev 54&#8242;</span></div>',
 '      <div class="fc-sub">Rafael Benitez\'s Valencia, the Spanish champions, won it in Gothenburg</div>\n      <div class="fc-goals"><span>Vicente 45&#8242; pen, Mista 58&#8242;</span><span></span></div>'),
('{cl_row(1, "Olimpico, Sevilla &#183; 21 May &#183; after extra time", "Celtic", "FC Porto", 2, 3, "", "", *es_scorers("Larsson 47, 57", 2, 3))}',
 '{cl_row(1, "Nea Ullevi, Gothenburg &#183; 19 May", "Valencia", "Olympique Marseille", 2, 0, "", "", *es_scorers("Vicente 45pen, Mista 58", 2, 0))}'),
('''    facts = [("Winner", "Porto"), ("Final", "3&#8211;2 v Celtic, after extra time"),
             ("Venue", "Olimpico, Sevilla"), ("Date", "21 May 2003"),''',
 '''    facts = [("Winner", "Valencia"), ("Final", "2&#8211;0 v Marseille"),
             ("Venue", "Nea Ullevi, Gothenburg"), ("Date", "19 May 2004"),'''),
('<div class="comp-sub">{total} ties &#183; qualifying round to the final &#183; August 2002 — 21 May 2003</div>',
 '<div class="comp-sub">{total} ties &#183; qualifying round to the final &#183; August 2003 — 19 May 2004</div>'),
('    <div class="meta">Olimpico, Sevilla &#183; 21 May 2003</div></div>',
 '    <div class="meta">Nea Ullevi, Gothenburg &#183; 19 May 2004</div></div>'),
("""  <p class="lede" style="margin-top:26px">Porto won the 2003 UEFA Cup in extra time in Seville, Derlei scoring the fifth goal of the night in the 115th minute after Henrik Larsson had twice brought Celtic level. It was Jose Mourinho's first European trophy in his first full season at the club, and the side that would win the Champions League twelve months later. Porto had beaten Lazio in the semi-final; Celtic had come through against Boavista.</p>""",
 """  <p class="lede" style="margin-top:26px">Valencia won the 2003/04 UEFA Cup with a goal in each half in Gothenburg: Vicente from the penalty spot on the stroke of half-time, after Fabien Barthez had been sent off, and Mista just before the hour. It was Rafael Benitez's first European trophy, won in the same month his side took the Spanish league. Valencia had beaten Villarreal in an all-Spanish semi-final; Marseille had come through against Newcastle United.</p>"""),
('the RSSSF archive of the UEFA Champions League and UEFA Cup 2002/03', 'the RSSSF archive of the UEFA Champions League and UEFA Cup 2003/04'),
('''      <p><b>Feyenoord</b> &#183; Zoetebier; Gyan, Van Wonderen, Paauwe, Rzasa; Kalou (Elmander 76), Bosvelt, Ono (De Haan 85), Van Persie (Leonardo 63); Tomasson, Van Hooijdonk.<br>
      <b>Borussia Dortmund</b> &#183; Lehmann; Evanilson, Worns, Kohler, Dede; Ricken (Heinrich 70), Reuter, Rosicky, Ewerthon (Addo 61); Koller, Amoroso.<br>
      Kohler was sent off after 31 minutes. Referee: Vitor Melo Pereira (Portugal).</p>''',
 '''      <p><b>Valencia</b> &#183; Canizares; Curro Torres, Ayala, Marchena (Pellegrino 86), Carboni; Albelda, Baraja, Rufete (Aimar 64), Angulo (Sissoko 82); Vicente, Mista. Manager: Rafael Benitez.<br>
      <b>Marseille</b> &#183; Barthez; Beye, Hemdani, Meite, Ferreira; Flamini (Batlles 71), N'Diaye (Celestini 84), Meriem (Gavanon 45), Dos Santos; Marlet, Drogba. Manager: Jose Anigo.<br>
      Barthez was sent off on 45 minutes. Referee: Pierluigi Collina (Italy).</p>'''),
('  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),',
 '  ("UEFA Cup", "Europe", "143 ties &#183; qualifying round to the final", "open", "c/uefa-cup-2003-04.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)
s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),',
              '  ("UEFA Cup", "Europe", "143 ties &#183; qualifying round to the final", "open", "c/uefa-cup-2003-04.html"),', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_uefa_2004(); ', 1)
open(p, 'w').write(s)
print('ok')
