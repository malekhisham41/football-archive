p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_afcon_2008('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_afcon_2008():', 'def build_afcon_2010():')
rep('"""AFCON 2008 finals in Ghana - Egypt beat Cameroon in Accra."""',
    '"""AFCON 2010 finals in Angola - Egypt beat Ghana in Luanda."""')
rep('afcon2008.json', 'afcon2010.json')
rep('facts = [("Winner", "Egypt"), ("Final", "1&#8211;0 v Cameroon"), ("Venue", "Ohene Djan Stadium, Accra"),\n             ("Date", "10 February 2008"), ("Teams", "16")]',
    'facts = [("Winner", "Egypt"), ("Final", "1&#8211;0 v Ghana"), ("Venue", "Luanda"),\n             ("Date", "31 January 2010"), ("Teams", "15 &#183; Togo withdrew")]')
rep('<h1>Africa Cup of Nations<br>2008</h1>', '<h1>Africa Cup of Nations<br>2010</h1>')
rep('<div class="comp-sub">16 teams &#183; four groups and a knockout &#183; 20 January &#8212; 10 February 2008 &#183; Ghana</div>',
    '<div class="comp-sub">15 teams &#183; four groups and a knockout &#183; 10 &#8212; 31 January 2010 &#183; Angola</div>')
rep('<div class="meta">Accra &#183; 10 February 2008</div>', '<div class="meta">Luanda &#183; 31 January 2010</div>')
rep('<div class="fc-k">Final &#183; Accra &#183; 10 February 2008</div>',
    '<div class="fc-k">Final &#183; Luanda &#183; 31 January 2010</div>')
rep('<div class="fc-t"><span>Cameroon</span>{crest("Cameroon", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Egypt</span>{crest("Egypt", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">0&#8211;1</div>', '<div class="fc-sc">1&#8211;0</div>')
rep('<div class="fc-t">{crest("Egypt", root="../", cls="fc-cr")}<span>Egypt</span></div>',
    '<div class="fc-t">{crest("Ghana", root="../", cls="fc-cr")}<span>Ghana</span></div>')
rep('<div class="fc-sub">Egypt&#8217;s sixth African title, and their second in a row</div>',
    '<div class="fc-sub">Gedo on 85 minutes &#183; Egypt&#8217;s third title in a row</div>')
rep('<div class="fc-goals"><span></span><span>Mohamed Aboutreika 77&#8242;</span></div>',
    '<div class="fc-goals"><span>Gedo 85&#8242;</span><span></span></div>')
rep('Egypt won the 2008 Africa Cup of Nations 1&#8211;0 against Cameroon in Accra, Mohamed Aboutreika scoring on 77 minutes. It was Egypt&#8217;s sixth title and their second in a row, after winning in Cairo in 2006, and they did it without conceding a goal in the knockout rounds.',
    'Egypt won the 2010 Africa Cup of Nations 1&#8211;0 against Ghana in Luanda, Gedo scoring on 85 minutes. Egypt had beaten Nigeria 3&#8211;1 in the quarter-final and Algeria 4&#8211;0 in the semi-final. Togo withdrew before the tournament after an attack on their team bus in Cabinda, so Group B was played with three teams and three matches.')
rep('Every match of the finals: the four groups with tables recomputed from the six results in each and checked against the source (all four agree), then the quarter-finals, semi-finals, third-place match and final. Not carried: lineups, attendances, and video.',
    'Every match of the finals: the four groups with tables recomputed from their results and checked against the source (all four agree), then the quarter-finals, semi-finals, third-place match and final. Group B has three matches rather than six because Togo withdrew before the tournament, and its table is shown as the source prints it, with Togo listed as withdrawn and no record. Not carried: lineups, attendances, and video.')
rep('RSSSF archive of the 2008 African Nations Cup, final tournament.', 'RSSSF archive of the 2010 African Nations Cup, final tournament.')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2008/09</h3>')
rep('"Africa Cup of Nations 2008 — Anno Zero"', '"Africa Cup of Nations 2010 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2008-09.html", nav_label="Season 2008/09"')
rep('foot_season="Season 2006/07", foot_src=SRC_2006', 'foot_season="Season 2008/09", foot_src=SRC_2008')
rep('"afcon-2008.html"', '"afcon-2010.html"')
rep('print("afcon 2008 built"', 'print("afcon 2010 built"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_afcon_2008('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_afcon_2010(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("Africa Cup of Nations 2010 finals", "Africa", "Not built yet", "mapped", ""),'
new = '  ("Africa Cup of Nations 2010 finals", "Africa", "Egypt won in Luanda", "open", "c/afcon-2010.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_afcon_2010')
