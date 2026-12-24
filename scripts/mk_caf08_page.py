p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_caf_2007('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_caf_2007():', 'def build_caf_2008():')
rep('"""CAF Champions League 2007 - Etoile du Sahel beat Al Ahly over two legs."""',
    '"""CAF Champions League 2008 - Al Ahly beat Cotonsport over two legs."""')
rep('cafcl2007.json', 'cafcl2008.json')
# walkover support inside two_legged
old = '        for i, m in enumerate(ties, 1):\n            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])'
new = ('        for i, m in enumerate(ties, 1):\n'
       '            if not (m.get("l1") or "").strip():\n'
       '                wn = f\' &#183; {esc(m["note"])}\' if m.get("note") else ""\n'
       '                out += (f\'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>\'\n'
       '                        f\'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>\'\n'
       '                        f\'<div class="ko-agg">walkover, no match played{wn}</div></div></div>\')\n'
       '                continue\n'
       '            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])')
rep(old, new)
rep('<div class="fc-k">Final &#183; two legs &#183; 27 October and 9 November 2007</div>',
    '<div class="fc-k">Final &#183; two legs &#183; 2 and 16 November 2008</div>')
rep('<div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Al-Ahly (Cairo)</span>{crest("Al-Ahly (Cairo)", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">3&#8211;1</div>', '<div class="fc-sc">4&#8211;2</div>')
rep('<div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>',
    '<div class="fc-t">{crest("Cotonsport (Garoua)", root="../", cls="fc-cr")}<span>Cotonsport (Garoua)</span></div>')
rep('<div class="fc-sub">Etoile du Sahel won 3&#8211;1 on aggregate &#183; their first African title</div>',
    '<div class="fc-sub">Al-Ahly won 4&#8211;2 on aggregate &#183; 2&#8211;0 in Cairo, 2&#8211;2 in Garoua</div>')
rep('<div class="fc-goals"><span>0&#8211;0 in the first leg</span><span>3&#8211;1 in the second leg</span></div>',
    '<div class="fc-goals"><span>Gomaa 4&#8242;, Flavio 15&#8242;</span><span>Hassan 38&#8242;, Shady Mohamed 89&#8242; pen</span></div>')
rep('{cl_row(1, "first leg &#183; 27 Oct", "Etoile du Sahel", "Al Ahly", 0, 0, "", "", "", "")}\n      {cl_row(2, "second leg &#183; 9 Nov", "Al Ahly", "Etoile du Sahel", 1, 3, "", "", "", "")}',
    '{cl_row(1, "first leg &#183; 2 Nov", "Al-Ahly (Cairo)", "Cotonsport (Garoua)", 2, 0, "", "", *es_scorers("Gomaa 4, Flavio 15", 2, 0))}\n      {cl_row(2, "second leg &#183; 16 Nov", "Cotonsport (Garoua)", "Al-Ahly (Cairo)", 2, 2, "", "", *es_scorers("Lancina 45, Kmalo 63; Hassan 38, Shady Mohamed 89pen", 2, 2))}')
rep('facts = [("Winner", "Etoile du Sahel"), ("Final", "3&#8211;1 on aggregate v Al Ahly"),\n             ("First leg", "0&#8211;0, 27 October"), ("Second leg", "3&#8211;1, 9 November"),',
    'facts = [("Winner", "Al-Ahly (Cairo)"), ("Final", "4&#8211;2 on aggregate v Cotonsport"),\n             ("First leg", "2&#8211;0, 2 November"), ("Second leg", "2&#8211;2, 16 November"),')
rep('<h1>CAF Champions<br>League 2005</h1>', '<h1>CAF Champions<br>League 2008</h1>')
rep('<div class="comp-sub">46 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 12 November 2005</div>',
    '<div class="comp-sub">50 ties and two groups &#183; preliminary round to the final &#183; February &#8212; 16 November 2008</div>')
rep('<div class="meta">Sousse and Cairo &#183; 29 October and 12 November 2005</div>',
    '<div class="meta">Cairo and Garoua &#183; 2 and 16 November 2008</div>')
rep('Etoile du Sahel won the 2007 CAF Champions League 3&#8211;1 on aggregate against Al Ahly, after a goalless first leg and a 3&#8211;1 win in the second. It was Etoile&#8217;s first African title and it denied Al Ahly a third in a row.',
    'Al-Ahly won the 2008 CAF Champions League 4&#8211;2 on aggregate against Cotonsport, winning the first leg 2&#8211;0 in Cairo and drawing the second 2&#8211;2 in Garoua. It was Al-Ahly&#8217;s sixth African title. The source prints one preliminary-round tie, Al-Ahly against Al-Tahrir, as a walkover after Al-Tahrir withdrew before the first leg; the page carries it as a walkover rather than a score.')
rep('The source prints the preliminary-round tie between Asante Kotoko and Wallidan as a walkover with no scores, after Wallidan were withdrawn by the Gambian federation; the page carries the competition without that tie rather than inventing a score.',
    'Group B&#8217;s table is printed with two clubs sharing second place and no third, as the source gives it; the order shown is the source&#8217;s own.')
rep('no verified footage of the 2005 final has been checked', 'no verified footage of the 2008 final has been checked')
rep('RSSSF archive of the 2005 African club competitions.', 'RSSSF archive of the 2008 African club competitions.')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2007/08</h3>')
rep('"CAF Champions League 2005 — Anno Zero"', '"CAF Champions League 2008 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2007-08.html", nav_label="Season 2007/08"')
rep('foot_season="Season 2006/07", foot_src=SRC_2006', 'foot_season="Season 2007/08", foot_src=SRC_2007')
rep('"caf-champions-league-2007.html"', '"caf-champions-league-2008.html"')
rep('print("caf 2007 built")', 'print("caf 2008 built")')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_caf_2007('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

# repair the stale title, dates and doc title on the published 2006/07 page
for old, new in [
    ('<h1>CAF Champions<br>League 2005</h1>', '<h1>CAF Champions<br>League 2007</h1>'),
    ('<div class="comp-sub">46 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 12 November 2005</div>',
     '<div class="comp-sub">46 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 9 November 2007</div>'),
    ('<div class="meta">Sousse and Cairo &#183; 29 October and 12 November 2005</div>',
     '<div class="meta">Sousse and Cairo &#183; 27 October and 9 November 2007</div>'),
    ('"CAF Champions League 2005 — Anno Zero"', '"CAF Champions League 2007 — Anno Zero"')]:
    assert old in src, old[:60]
    src = src.replace(old, new, 1)

call = 'build_caf_2008(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("CAF Champions League 2008", "Africa", "Not built yet", "mapped", ""),'
new = '  ("CAF Champions League 2008", "Africa", "50 ties &#183; 2 groups &#183; Al-Ahly won", "open", "c/caf-champions-league-2008.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_caf_2008')
