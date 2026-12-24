p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_caf_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_caf_2009():', 'def build_caf_2010():')
rep('"""CAF Champions League 2009 - TP Mazembe beat Heartland on away goals."""',
    '"""CAF Champions League 2010 - TP Mazembe beat Esperance over two legs."""')
rep('cafcl2009.json', 'cafcl2010.json')
rep('<div class="fc-k">Final &#183; two legs &#183; 1 and 7 November 2009</div>',
    '<div class="fc-k">Final &#183; two legs &#183; 31 October and 13 November 2010</div>')
rep('<div class="fc-t"><span>Heartland (Owerri)</span>{crest("Heartland (Owerri)", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>TP Mazembe (Lubumbashi)</span>{crest("TP Mazembe (Lubumbashi)", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">2&#8211;2</div>', '<div class="fc-sc">6&#8211;1</div>')
rep('<div class="fc-t">{crest("TP Mazembe (Lubumbashi)", root="../", cls="fc-cr")}<span>TP Mazembe (Lubumbashi)</span></div>',
    '<div class="fc-t">{crest("Esp&#233;rance (Tunis)", root="../", cls="fc-cr")}<span>Esp&#233;rance (Tunis)</span></div>')
rep('<div class="fc-sub">2&#8211;2 on aggregate &#183; TP Mazembe won on the away goals rule</div>',
    '<div class="fc-sub">6&#8211;1 on aggregate &#183; 5&#8211;0 in Lubumbashi, 1&#8211;1 in Tunis</div>')
rep('<div class="fc-goals"><span>2&#8211;1 in Owerri</span><span>0&#8211;1 in Lubumbashi</span></div>',
    '<div class="fc-goals"><span>5&#8211;0 in Lubumbashi</span><span>1&#8211;1 in Tunis</span></div>')
rep('{cl_row(1, "first leg &#183; 1 Nov", "Heartland (Owerri)", "TP Mazembe (Lubumbashi)", 2, 1, "", "", "", "")}\n      {cl_row(2, "second leg &#183; 7 Nov", "TP Mazembe (Lubumbashi)", "Heartland (Owerri)", 1, 0, "", "", "", "")}',
    '{cl_row(1, "first leg &#183; 31 Oct", "TP Mazembe (Lubumbashi)", "Esp&#233;rance (Tunis)", 5, 0, "", "", "", "")}\n      {cl_row(2, "second leg &#183; 13 Nov", "Esp&#233;rance (Tunis)", "TP Mazembe (Lubumbashi)", 1, 1, "", "", "", "")}')
rep('facts = [("Winner", "TP Mazembe (Lubumbashi)"), ("Final", "2&#8211;2 on aggregate, away goals, v Heartland"),\n             ("First leg", "Heartland 2&#8211;1, 1 November"), ("Second leg", "TP Mazembe 1&#8211;0, 7 November"),',
    'facts = [("Winner", "TP Mazembe (Lubumbashi)"), ("Final", "6&#8211;1 on aggregate v Esp&#233;rance"),\n             ("First leg", "TP Mazembe 5&#8211;0, 31 October"), ("Second leg", "1&#8211;1, 13 November"),')
rep('<h1>CAF Champions<br>League 2009</h1>', '<h1>CAF Champions<br>League 2010</h1>')
rep('&#183; February &#8212; 7 November 2009', '&#183; February &#8212; 13 November 2010')
rep('<div class="meta">Owerri and Lubumbashi &#183; 1 and 7 November 2009</div>',
    '<div class="meta">Lubumbashi and Tunis &#183; 31 October and 13 November 2010</div>')
rep('TP Mazembe won the 2009 CAF Champions League on the away goals rule after a 2&#8211;2 aggregate against Heartland: Heartland won the first leg 2&#8211;1 in Owerri and TP Mazembe won the second 1&#8211;0 in Lubumbashi. The source prints the aggregate with a footnote rather than saying which rule decided it, and marks no other tie that way.',
    'TP Mazembe won the 2010 CAF Champions League 6&#8211;1 on aggregate against Esp&#233;rance, winning the first leg 5&#8211;0 in Lubumbashi and drawing the second 1&#8211;1 in Tunis. It was the second African title in a row for a club that would go on to reach the Club World Cup final that December.')
rep('The source prints the final&#8217;s aggregate as 2&#8211;2 with an asterisk and no further note; the away goals reading is the only one that sends TP Mazembe through, and the page says so rather than presenting the tie as level.',
    'The source prints no goalscorers for this season&#8217;s final, so the two legs carry scores only.')
rep('no verified footage of the 2009 final has been checked', 'no verified footage of the 2010 final has been checked')
rep('RSSSF archive of the 2009 African club competitions.', 'RSSSF archive of the 2010 African club competitions.')
rep('season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>',
    'season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a>')
rep('<h3>Season 2008/09</h3>', '<h3>Season 2009/10</h3>')
rep('"CAF Champions League 2009 — Anno Zero"', '"CAF Champions League 2010 — Anno Zero"')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09"',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10"')
rep('foot_season="Season 2008/09", foot_src=SRC_2008', 'foot_season="Season 2009/10", foot_src=SRC_2009')
rep('"caf-champions-league-2009.html"', '"caf-champions-league-2010.html"')
rep('print("caf 2009 built")', 'print("caf 2010 built")')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_caf_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_caf_2010(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("CAF Champions League 2010", "Africa", "Not built yet", "mapped", ""),'
new = '  ("CAF Champions League 2010", "Africa", "56 ties &#183; 2 groups &#183; TP Mazembe won", "open", "c/caf-champions-league-2010.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_caf_2010')
