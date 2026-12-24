p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_caf_2003(')
j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_caf_2003():\n    """CAF Champions League 2003 - Enyimba, the first Nigerian winners."""',
 'def build_caf_2004():\n    """CAF Champions League 2004 - Enyimba retain it on penalties."""'),
('cafcl2003.json', 'cafcl2004.json'),
('caf-champions-league-2002-03.html', 'caf-champions-league-2003-04.html'),
('season-2002-03.html', 'season-2003-04.html'),
('Season 2002/03', 'Season 2003/04'),
('CAF Champions League 2003 — Anno Zero', 'CAF Champions League 2004 — Anno Zero'),
('nav_label="Season 2002/03"', 'nav_label="Season 2003/04"'),
('foot_season="Season 2002/03", foot_src=SRC_2002', 'foot_season="Season 2003/04", foot_src=SRC_2003'),
('caf 2003 built:', 'caf 2004 built:'),
('<div class="fc-k">Final &#183; two legs &#183; Aba and Ismailia</div>',
 '<div class="fc-k">Final &#183; two legs &#183; Sousse and Abuja</div>'),
('''        <div class="fc-t"><span>Enyimba</span>{crest("Enyimba", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Ismaily", root="../", cls="fc-cr")}<span>Ismaily</span></div>''',
 '''        <div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">3&#8211;3</div>
        <div class="fc-t">{crest("Enyimba", root="../", cls="fc-cr")}<span>Enyimba</span></div>'''),
('      <div class="fc-sub">Enyimba won 2&#8211;1 on aggregate &#183; 30 November and 12 December 2003</div>\n      <div class="fc-goals"><span>First leg: Nwanna Emeka 28&#8242;, Anumunu Ndidi 49&#8242;</span><span>Second leg: Abd Rabbou Hosni 27&#8242; pen</span></div>',
 '      <div class="fc-sub">3&#8211;3 on aggregate &#183; Enyimba won 5&#8211;3 on penalties &#183; 4 and 12 December 2004</div>\n      <div class="fc-goals"><span>First leg: Mhadhebi 44&#8242; pen, Traore 53&#8242;</span><span>Second leg: Enyeama 43&#8242; pen, Ogunbiyi 53&#8242;</span></div>'),
('''      {cl_row(1, "First leg &#183; Aba &#183; 30 Nov", "Enyimba", "Ismaily", 2, 0, "", "", *es_scorers("Nwanna Emeka 28, Anumunu Ndidi 49", 2, 0))}
      {cl_row(2, "Second leg &#183; Ismailia &#183; 12 Dec", "Ismaily", "Enyimba", 1, 0, "", "", *es_scorers("Abd Rabbou Hosni 27pen", 1, 0))}''',
 '''      {cl_row(1, "First leg &#183; Sousse &#183; 4 Dec", "Etoile du Sahel", "Enyimba", 2, 1, "", "", *es_scorers("Imed Mhadhebi 44pen, Kandia Traore 53", 2, 1))}
      {cl_row(2, "Second leg &#183; Abuja &#183; 12 Dec", "Enyimba", "Etoile du Sahel", 2, 1, "", "", *es_scorers("Vincent Enyeama 43pen, Mouri Ogunbiyi 53", 2, 1))}'''),
('''    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Enyimba"), ("Final", "2&#8211;0 and 0&#8211;1 v Ismaily"),
             ("Egypt", "Ismaily reached the final")]''',
 '''    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Enyimba"), ("Final", "3&#8211;3 v Etoile du Sahel, 5&#8211;3 on penalties"),
             ("Egypt", "No Egyptian club in the group stage")]'''),
('<div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2003 calendar year</div>',
 '<div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2004 calendar year</div>'),
('    <div class="meta">Aba &#183; 30 November 2003 &#183; Ismailia &#183; 12 December 2003</div></div>',
 '    <div class="meta">Sousse &#183; 4 December 2004 &#183; Abuja &#183; 12 December 2004</div></div>'),
("""  <p class="lede" style="margin-top:26px">Enyimba became the first Nigerian club to win the African Champions League, beating Ismaily 2&#8211;1 over two legs: Nwanna Emeka and Anumunu Ndidi scored in Aba on 30 November, and although Abd Rabbou Hosni's penalty won the second leg in Ismailia, it was not enough. Ismaily then protested that Enyimba had fielded Ahmed Garba, who they said was registered with Kano Pillars; the source records that CAF rejected the protest on 7 June 2004, months after the final.</p>""",
 """  <p class="lede" style="margin-top:26px">Enyimba kept the African Champions League, and they kept it on penalties: Etoile du Sahel won the first leg in Sousse 2&#8211;1, Enyimba won the second in Abuja by the same score with a penalty from the goalkeeper Vincent Enyeama among the goals, and the shoot-out went 5&#8211;3. The source notes that the second leg was played in Abuja rather than Aba. Enyimba had beaten Esperance of Tunis on penalties in the semi-final.</p>"""),
('''    <p>Every tie the source prints, with both legs and the aggregate, all 24 group matches with dates and scorers, and both group tables &#8212; each table recomputed from its 12 matches and matching the source's own table exactly. The source lists nine ties in the preliminary round, sixteen in the first round and eight in the second; the page carries exactly those. Not carried: attendances, lineups, and video &#8212; no verified footage of either leg of this final has been checked, so no watch link is published rather than a guess.</p>''',
 '''    <p>Every tie the source prints, with both legs and the aggregate, all 24 group matches with dates and scorers, and both group tables &#8212; each table recomputed from its 12 matches and matching the source's own table exactly. This season's file prints the preliminary round, forty ties, and then the group stage; the rounds between them are not in it, so they are not here either. Not carried: attendances, lineups, and video &#8212; no verified footage of either leg of this final has been checked, so no watch link is published rather than a guess.</p>'''),
('''    <p>Every result, date, scorer and both group tables from the RSSSF archive of the African club competitions 2003, prepared by Karel Stokkermans. Single source &#8212; not cross-checked match by match against a second archive. The Ismaily protest over Ahmed Garba's registration is reported as the source records it, including its own note that CAF's stated ground for rejection rests on a date the source says is wrong.</p>''',
 '''    <p>Every result, date, scorer and both group tables from the RSSSF archive of the African club competitions 2004. Single source &#8212; not cross-checked match by match against a second archive.</p>'''),
('  ("CAF Champions League 2004", "Africa", "Not built yet", "mapped", ""),',
 '  ("CAF Champions League 2004", "Africa", "Enyimba retain it on penalties", "open", "c/caf-champions-league-2003-04.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)
s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("CAF Champions League 2004", "Africa", "Not built yet", "mapped", ""),',
              '  ("CAF Champions League 2004", "Africa", "Enyimba retain it on penalties", "open", "c/caf-champions-league-2003-04.html"),', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_caf_2004(); ', 1)
open(p, 'w').write(s)
print('ok')
