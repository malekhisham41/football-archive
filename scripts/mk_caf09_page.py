p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_caf_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_caf_2008():', 'def build_caf_2009():')
rep('"""CAF Champions League 2008 - Al Ahly beat Cotonsport over two legs."""',
    '"""CAF Champions League 2009 - TP Mazembe beat Heartland on away goals."""')
rep('cafcl2008.json', 'cafcl2009.json')
rep('<div class="fc-k">Final &#183; two legs &#183; 2 and 16 November 2008</div>',
    '<div class="fc-k">Final &#183; two legs &#183; 1 and 7 November 2009</div>')
rep('<div class="fc-t"><span>Al-Ahly (Cairo)</span>{crest("Al-Ahly (Cairo)", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Heartland (Owerri)</span>{crest("Heartland (Owerri)", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">4&#8211;2</div>', '<div class="fc-sc">2&#8211;2</div>')
rep('<div class="fc-t">{crest("Cotonsport (Garoua)", root="../", cls="fc-cr")}<span>Cotonsport (Garoua)</span></div>',
    '<div class="fc-t">{crest("TP Mazembe (Lubumbashi)", root="../", cls="fc-cr")}<span>TP Mazembe (Lubumbashi)</span></div>')
rep('<div class="fc-sub">Al-Ahly won 4&#8211;2 on aggregate &#183; 2&#8211;0 in Cairo, 2&#8211;2 in Garoua</div>',
    '<div class="fc-sub">2&#8211;2 on aggregate &#183; TP Mazembe won on the away goals rule</div>')
rep('<div class="fc-goals"><span>Gomaa 4&#8242;, Flavio 15&#8242;</span><span>Hassan 38&#8242;, Shady Mohamed 89&#8242; pen</span></div>',
    '<div class="fc-goals"><span>2&#8211;1 in Owerri</span><span>0&#8211;1 in Lubumbashi</span></div>')
rep('{cl_row(1, "first leg &#183; 2 Nov", "Al-Ahly (Cairo)", "Cotonsport (Garoua)", 2, 0, "", "", *es_scorers("Gomaa 4, Flavio 15", 2, 0))}\n      {cl_row(2, "second leg &#183; 16 Nov", "Cotonsport (Garoua)", "Al-Ahly (Cairo)", 2, 2, "", "", *es_scorers("Lancina 45, Kmalo 63; Hassan 38, Shady Mohamed 89pen", 2, 2))}',
    '{cl_row(1, "first leg &#183; 1 Nov", "Heartland (Owerri)", "TP Mazembe (Lubumbashi)", 2, 1, "", "", "", "")}\n      {cl_row(2, "second leg &#183; 7 Nov", "TP Mazembe (Lubumbashi)", "Heartland (Owerri)", 1, 0, "", "", "", "")}')
rep('facts = [("Winner", "Al-Ahly (Cairo)"), ("Final", "4&#8211;2 on aggregate v Cotonsport"),\n             ("First leg", "2&#8211;0, 2 November"), ("Second leg", "2&#8211;2, 16 November"),',
    'facts = [("Winner", "TP Mazembe (Lubumbashi)"), ("Final", "2&#8211;2 on aggregate, away goals, v Heartland"),\n             ("First leg", "Heartland 2&#8211;1, 1 November"), ("Second leg", "TP Mazembe 1&#8211;0, 7 November"),')
rep('<h1>CAF Champions<br>League 2008</h1>', '<h1>CAF Champions<br>League 2009</h1>')
rep('&#183; February &#8212; 16 November 2008', '&#183; February &#8212; 7 November 2009')
rep('<div class="meta">Cairo and Garoua &#183; 2 and 16 November 2008</div>',
    '<div class="meta">Owerri and Lubumbashi &#183; 1 and 7 November 2009</div>')
rep('Al-Ahly won the 2008 CAF Champions League 4&#8211;2 on aggregate against Cotonsport, winning the first leg 2&#8211;0 in Cairo and drawing the second 2&#8211;2 in Garoua. It was Al-Ahly&#8217;s sixth African title. The source prints one preliminary-round tie, Al-Ahly against Al-Tahrir, as a walkover after Al-Tahrir withdrew before the first leg; the page carries it as a walkover rather than a score.',
    'TP Mazembe won the 2009 CAF Champions League on the away goals rule after a 2&#8211;2 aggregate against Heartland: Heartland won the first leg 2&#8211;1 in Owerri and TP Mazembe won the second 1&#8211;0 in Lubumbashi. The source prints the aggregate with a footnote rather than saying which rule decided it, and marks no other tie that way.')
rep('Group B&#8217;s table is printed with two clubs sharing second place and no third, as the source gives it; the order shown is the source&#8217;s own.',
    'The source prints the final&#8217;s aggregate as 2&#8211;2 with an asterisk and no further note; the away goals reading is the only one that sends TP Mazembe through, and the page says so rather than presenting the tie as level.')
rep('no verified footage of the 2008 final has been checked', 'no verified footage of the 2009 final has been checked')
rep('RSSSF archive of the 2008 African club competitions.', 'RSSSF archive of the 2009 African club competitions.')
rep('season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2007/08</h3>', '<h3>Season 2008/09</h3>')
rep('"CAF Champions League 2008 — Anno Zero"', '"CAF Champions League 2009 — Anno Zero"')
rep('nav_season="season-2007-08.html", nav_label="Season 2007/08"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2007/08", foot_src=SRC_2007', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"caf-champions-league-2008.html"', '"caf-champions-league-2009.html"')
rep('print("caf 2008 built")', 'print("caf 2009 built")')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_caf_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_caf_2009(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("CAF Champions League 2009", "Africa", "Not built yet", "mapped", ""),'
new = '  ("CAF Champions League 2009", "Africa", "TP Mazembe won on away goals", "open", "c/caf-champions-league-2009.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_caf_2009')
