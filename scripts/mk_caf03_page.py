import io
p = '/workspace/site/build.py'
s = open(p).read()
i = s.index('def build_caf_2002('); j = s.index('\ndef ', i + 5)
b = s[i:j]
R = [
('def build_caf_2002():\n    """CAF Champions League 2002 - Zamalek\'s fifth title."""',
 'def build_caf_2003():\n    """CAF Champions League 2003 - Enyimba, the first Nigerian winners."""'),
('cafcl2002.json', 'cafcl2003.json'),
('caf-champions-league-2002.html', 'caf-champions-league-2002-03.html'),
('season-2001-02.html', 'season-2002-03.html'),
('Season 2001/02', 'Season 2002/03'),
('CAF Champions League 2002 — Anno Zero', 'CAF Champions League 2003 — Anno Zero'),
('nav_label="Season 2001/02"', 'nav_label="Season 2002/03"'),
('foot_season=FOOT_2001, foot_src=SRC_2001', 'foot_season="Season 2002/03", foot_src=SRC_2002'),
('caf 2002 built:', 'caf 2003 built:'),
('<div class="fc-k">Final &#183; two legs &#183; Casablanca and Cairo</div>',
 '<div class="fc-k">Final &#183; two legs &#183; Aba and Ismailia</div>'),
('''        <div class="fc-t"><span>{esc(f["h"])}</span>{crest(f["h"], root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;1</div>
        <div class="fc-t">{crest(f["a"], root="../", cls="fc-cr")}<span>{esc(f["a"])}</span></div>''',
 '''        <div class="fc-t"><span>Enyimba</span>{crest("Enyimba", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Ismaily", root="../", cls="fc-cr")}<span>Ismaily</span></div>'''),
('''      <div class="fc-sub">Zamalek won 1&#8211;0 on aggregate &#183; 30 November and 13 December 2002</div>
      <div class="fc-goals"><span>First leg 0&#8211;0 &#183; 60,000 &#183; Falla N'Doye</span><span>Second leg: Tamer Abdel Hamid 45+4&#8242; &#183; 67,310 &#183; Al-Shelmani</span></div>''',
 '''      <div class="fc-sub">Enyimba won 2&#8211;1 on aggregate &#183; 30 November and 12 December 2003</div>
      <div class="fc-goals"><span>First leg: Nwanna Emeka 28&#8242;, Anumunu Ndidi 49&#8242;</span><span>Second leg: Abd Rabbou Hosni 27&#8242; pen</span></div>'''),
('''      {cl_row(1, "First leg &#183; Stade Mohamed V, Casablanca &#183; 30 Nov", f["h"], f["a"], 0, 0, "", "", *es_scorers("", 0, 0))}
      {cl_row(2, "Second leg &#183; Cairo International Stadium &#183; 13 Dec", f["a"], f["h"], 1, 0, "", "", *es_scorers("Tamer Abdel Hamid 45+4", 1, 0))}''',
 '''      {cl_row(1, "First leg &#183; Aba &#183; 30 Nov", "Enyimba", "Ismaily", 2, 0, "", "", *es_scorers("Nwanna Emeka 28, Anumunu Ndidi 49", 2, 0))}
      {cl_row(2, "Second leg &#183; Ismailia &#183; 12 Dec", "Ismaily", "Enyimba", 1, 0, "", "", *es_scorers("Abd Rabbou Hosni 27pen", 1, 0))}'''),
('''    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Zamalek"), ("Final", "0&#8211;0 and 1&#8211;0 v Raja Casablanca"),
             ("Egypt", "Zamalek champions, Al Ahly in the group stage")]''',
 '''    facts = [("Clubs", str(len(clubs))), ("Format", "Two-legged rounds, then two groups of four"),
             ("Champion", "Enyimba"), ("Final", "2&#8211;0 and 0&#8211;1 v Ismaily"),
             ("Egypt", "Ismaily reached the final")]'''),
('<div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2002 calendar year</div>',
 '<div class="comp-sub">Two-legged rounds, two groups of four, then a two-legged final &#183; 2003 calendar year</div>'),
('<div class="meta">Casablanca &#183; 30 November 2002 &#183; Cairo &#183; 13 December 2002</div></div>',
 '<div class="meta">Aba &#183; 30 November 2003 &#183; Ismailia &#183; 12 December 2003</div></div>'),
("""  <p class="lede" style="margin-top:26px">Zamalek won their fifth African title in December 2002, and they won it without conceding in either leg of the final: a goalless night in Casablanca, then Tamer Abdel Hamid's goal four minutes into first-half stoppage time in Cairo in front of 67,310. Hossam Hassan had carried them there with two goals in the semi-final second leg against TP Mazembe, the first from the penalty spot after four minutes.</p>""",
 """  <p class="lede" style="margin-top:26px">Enyimba became the first Nigerian club to win the African Champions League, beating Ismaily 2&#8211;1 over two legs: Nwanna Emeka and Anumunu Ndidi scored in Aba on 30 November, and although Abd Rabbou Hosni's penalty won the second leg in Ismailia, it was not enough. Ismaily then protested that Enyimba had fielded Ahmed Garba, who they said was registered with Kano Pillars; the source records that CAF rejected the protest on 7 June 2004, months after the final.</p>"""),
('''    <p>Every tie of the competition with both legs and the aggregate, all 24 group matches with dates, and both group tables &#8212; each table recomputed from the 12 matches and matching the source's own table exactly. Scorers come from the Egyptian archive, which carries them for the Zamalek and Al Ahly matches only; the other group matches have no scorer list in either source, so their rows say so rather than showing an empty line. One tie disagrees with itself in the source: Red Star&#8211;Simba SC prints legs of 0&#8211;1 and 0&#8211;3 but an aggregate of 1&#8211;3. Both are shown as printed. No verified video of the final was found, so no watch link is published here; a link goes in only after it is opened and checked.</p>''',
 '''    <p>Every tie the source prints, with both legs and the aggregate, all 24 group matches with dates and scorers, and both group tables &#8212; each table recomputed from its 12 matches and matching the source's own table exactly. The source lists nine ties in the preliminary round, sixteen in the first round and eight in the second; the page carries exactly those. Not carried: attendances, lineups, and video &#8212; no verified footage of either leg of this final has been checked, so no watch link is published rather than a guess.</p>'''),
('''    <p>Every result, date, table and the final's attendances and referees from the RSSSF archive of the African club competitions 2002. Scorers for the Zamalek and Al Ahly matches, and the topscorer list, cross-checked against Dr Tarek Said's Egyptian clubs in African competitions 2002 (zamalek-eg.net) and the BBC's 2002 Champions League index. The group tables were recomputed from the matches and agree.</p>''',
 '''    <p>Every result, date, scorer and both group tables from the RSSSF archive of the African club competitions 2003, prepared by Karel Stokkermans. Single source &#8212; not cross-checked match by match against a second archive. The Ismaily protest over Ahmed Garba's registration is reported as the source records it, including its own note that CAF's stated ground for rejection rests on a date the source says is wrong.</p>'''),
('  ("CAF Champions League 2003", "Africa", "Not built yet", "mapped", ""),',
 '  ("CAF Champions League 2003", "Africa", "Enyimba\'s title &#183; qualifying, two groups, two-legged final", "open", "c/caf-champions-league-2002-03.html"),'),
]
for a, bb in R:
    assert (a in b) or (a in s), a[:70]
    b = b.replace(a, bb)
k = b.index('  <div class="sec-head" id="scorers">')
k2 = b.index('<div class="note" style="margin-top:44px">', k)
b = b[:k] + b[k2:]
b = b.replace('''    srows = ""
    for i, (goals, who) in enumerate(d["topscorers"], 1):''', '''    srows = ""
    for i, (goals, who) in enumerate(d.get("topscorers", []), 1):''')
s = s[:j] + '\n' + b + s[j:]
s = s.replace('  ("CAF Champions League 2003", "Africa", "Not built yet", "mapped", ""),',
              '  ("CAF Champions League 2003", "Africa", "Enyimba\'s title &#183; qualifying, two groups, two-legged final", "open", "c/caf-champions-league-2002-03.html"),', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_caf_2003(); ', 1)
open(p, 'w').write(s)
print('ok')
