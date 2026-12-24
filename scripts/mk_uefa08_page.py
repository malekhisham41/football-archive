p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_uefa_2007('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_uefa_2007():', 'def build_uefa_2008():')
rep('"""UEFA Cup 2006/07 - Sevilla beat Espanyol on penalties in Glasgow."""',
    '"""UEFA Cup 2007/08 - Zenit Sankt-Peterburg beat Rangers in Manchester."""')
rep('uefa2007.json', 'uefa2008.json')
rep('<div class="fc-k">Final &#183; Hampden Park, Glasgow &#183; 16 May 2007</div>',
    '<div class="fc-k">Final &#183; City of Manchester Stadium &#183; 14 May 2008</div>')
rep('<div class="fc-t"><span>Sevilla</span>{crest("Sevilla", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Zenit Sankt-Peterburg</span>{crest("Zenit Sankt-Peterburg", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">2&#8211;2</div>', '<div class="fc-sc">2&#8211;0</div>')
rep('<div class="fc-t">{crest("Espanyol", root="../", cls="fc-cr")}<span>Espanyol</span></div>',
    '<div class="fc-t">{crest("Rangers", root="../", cls="fc-cr")}<span>Rangers</span></div>')
rep('<div class="fc-sub">2&#8211;2 after extra time &#183; Sevilla won 3&#8211;1 on penalties &#183; their second UEFA Cup in a row</div>',
    '<div class="fc-sub">Denisov on 72 minutes and Zyrianov in stoppage time</div>')
rep('<div class="fc-goals"><span>Adriano 18&#8242;, Kanout&#233; 105&#8242;</span><span>Riera 28&#8242;, J&#244;natas 115&#8242;</span></div>',
    '<div class="fc-goals"><span>Denisov 72&#8242;, Zyrianov 93&#8242;</span><span></span></div>')
rep('{cl_row(1, "Hampden Park, Glasgow &#183; 16 May", "Sevilla FC", "RCD Espanyol", 2, 2, "", "", *es_scorers("Adriano 18, Kanoute 105; Riera 28, Jonatas 115", 2, 2))}',
    '{cl_row(1, "City of Manchester Stadium &#183; 14 May", "Zenit Sankt-Peterburg", "Rangers", 2, 0, "", "", *es_scorers("Denisov 72, Zyrianov 93", 2, 0))}')
rep('facts = [("Winner", "Sevilla"), ("Final", "2&#8211;2, 3&#8211;1 on pens v Espanyol"),\n             ("Venue", "Hampden Park, Glasgow"), ("Date", "16 May 2007"),',
    'facts = [("Winner", "Zenit Sankt-Peterburg"), ("Final", "2&#8211;0 v Rangers"),\n             ("Venue", "City of Manchester Stadium"), ("Date", "14 May 2008"),')
rep('{total} ties and a group phase &#183; first round to the final &#183; September 2006 &#8212; 16 May 2007',
    '{total} ties and a group phase &#183; first round to the final &#183; 20 September 2007 &#8212; 14 May 2008')
rep('<div class="meta">Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div>',
    '<div class="meta">City of Manchester Stadium &#183; 14 May 2008</div>')
rep('Sevilla won their second UEFA Cup in a row, beating Espanyol 2&#8211;2 and then 3&#8211;1 on penalties at Hampden Park in Glasgow. Adriano scored early and Fr&#233;d&#233;ric Kanout&#233; restored the lead in extra time before J&#244;natas equalised again; Antonio Puerta saved Sevilla in the shoot-out.',
    'Zenit Sankt-Peterburg won the 2008 UEFA Cup 2&#8211;0 against Rangers at the City of Manchester Stadium, Igor Denisov scoring on 72 minutes and Konstantin Zyrianov in stoppage time. Zenit had beaten Bayern M&#252;nchen 5&#8211;1 on aggregate in the semi-final; Rangers had knocked out Fiorentina on penalties.')
rep('no verified footage of the 2007 final has been checked', 'no verified footage of the 2008 final has been checked')
rep('RSSSF archive of the 2006/07 European competitions.', 'RSSSF archive of the 2007/08 European competitions.')
rep(' Where the source prints a tie without a second-leg score (Maccabi Petah-Tikva v Heerenveen in the first round) the page says so rather than filling the gap.', '')
rep('season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a>',
    'season-2007-08.html">Season 2007/08</a> <span>/</span> <a href="../season-2007-08.html#competitions">Competitions</a>')
rep('<h3>Season 2006/07</h3>', '<h3>Season 2007/08</h3>')
rep('"UEFA Cup 2006/07 — Anno Zero"', '"UEFA Cup 2007/08 — Anno Zero"')
rep('nav_season="season-2006-07.html", nav_label="Season 2006/07"',
    'nav_season="season-2007-08.html", nav_label="Season 2007/08"')
rep('foot_season="Season 2006/07", foot_src=SRC_2006', 'foot_season="Season 2007/08", foot_src=SRC_2007')
rep('"uefa-cup-2006-07.html"', '"uefa-cup-2007-08.html"')
rep('print("uefa 2007 built:"', 'print("uefa 2008 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_uefa_2007('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

old = '<div class="meta">Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div>'
new = '<div class="meta">Hampden Park, Glasgow &#183; 16 May 2007</div>'
assert old in src
src = src.replace(old, new, 1)

call = 'build_uefa_2008(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),'
new = '  ("UEFA Cup", "Europe", "70 ties &#183; 8 groups &#183; first round to the final", "open", "c/uefa-cup-2007-08.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_uefa_2008')
