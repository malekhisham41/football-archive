p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_uefa_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:90]
    fn = fn.replace(old, new, 1)

rep('def build_uefa_2009():', 'def build_uefa_2010():')
rep('"""UEFA Cup 2008/09 - Shakhtar Donetsk beat Werder Bremen in Istanbul."""',
    '"""Europa League 2009/10 - Atletico Madrid beat Fulham in Hamburg."""')
rep('"uefa2009.json"', '"europa2010.json"')
rep('''    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",''',
    '''    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "Third Qualifying Phase": "Third qualifying round", "First Round": "Play-off round",
              "Intermediate Round": "Last 32",''')
rep('''    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",''',
    '''    order = ["First Qualifying Phase", "Second Qualifying Phase", "Third Qualifying Phase", "First Round", "GROUP",''')
# group phase: twelve groups of four, home and away
rep('<div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}',
    '<div class="meta">12 groups of four &#183; home and away &#183; tables recomputed from the results</div></div>{out}')
# final card
rep('<div class="fc-k">Final &#183; S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May 2009</div>',
    '<div class="fc-k">Final &#183; Volksparkstadion, Hamburg &#183; 12 May 2010</div>')
rep('<div class="fc-t"><span>Shakhtar Donetsk</span>{crest("Shakhtar Donetsk", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Atl&#233;tico Madrid</span>{crest("Atl&#233;tico de Madrid", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-t">{crest("Werder Bremen", root="../", cls="fc-cr")}<span>Werder Bremen</span></div>',
    '<div class="fc-t">{crest("Fulham", root="../", cls="fc-cr")}<span>Fulham</span></div>')
rep('<div class="fc-sub">After extra time &#183; Jadson won it on 97 minutes</div>',
    '<div class="fc-sub">After extra time &#183; Forl&#225;n on 32 and 116</div>')
rep('<div class="fc-goals"><span>Luis Adriano 25&#8242;, Jadson 97&#8242;</span><span>Naldo 35&#8242;</span></div>',
    '<div class="fc-goals"><span>Forl&#225;n 32&#8242;, 116&#8242;</span><span>Davies 37&#8242;</span></div>')
rep('{cl_row(1, "S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May", "Shakhtar Donetsk", "Werder Bremen", 2, 1, "", "", *es_scorers("Luis Adriano 25, Jadson 97; Naldo 35", 2, 1))}',
    '{cl_row(1, "Volksparkstadion, Hamburg &#183; 12 May", "Atl&#233;tico Madrid", "Fulham", 2, 1, "", "", *es_scorers("Forlan 32, 116; Davies 37", 2, 1))}')
rep('''    facts = [("Winner", "Shakhtar Donetsk"), ("Final", "2&#8211;1 after extra time v Werder Bremen"),
             ("Venue", "S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul"), ("Date", "20 May 2009"),''',
    '''    facts = [("Winner", "Atl&#233;tico Madrid"), ("Final", "2&#8211;1 after extra time v Fulham"),
             ("Venue", "Volksparkstadion, Hamburg"), ("Date", "12 May 2010"),''')
# head
rep('<div class="crumb"><a href="../season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a></div>',
    '<div class="crumb"><a href="../season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a></div>')
rep('<span>Europe &#183; UEFA Cup</span>', '<span>Europe &#183; Europa League</span>')
rep('<h1>UEFA<br>Cup</h1>', '<h1>Europa<br>League</h1>')
rep('{total} ties and a group phase &#183; first round to the final &#183; 17 July 2008 &#8212; 20 May 2009',
    '{total} ties and a group phase &#183; first qualifying round to the final &#183; 2 July 2009 &#8212; 12 May 2010')
rep('<div class="meta">S&#252;kr&#252; Saraco&#287;lu Stadium, Istanbul &#183; 20 May 2009</div></div>',
    '<div class="meta">Volksparkstadion, Hamburg &#183; 12 May 2010</div></div>')
rep('Shakhtar Donetsk won the 2009 UEFA Cup 2&#8211;1 against Werder Bremen after extra time in Istanbul, Luis Adriano scoring on 25 minutes, Naldo equalising on 35 and Jadson winning it on 97. Shakhtar had beaten Dynamo Kyiv in the semi-final; Werder had knocked out Hamburg on away goals.',
    'Atl&#233;tico Madrid won the first Europa League 2&#8211;1 against Fulham after extra time in Hamburg, Diego Forl&#225;n scoring on 32 minutes and again on 116 after Simon Davies had equalised on 37. Fulham had come through the qualifying rounds and knocked out Juventus, Wolfsburg and Hamburg on the way to the final; Atl&#233;tico had beaten Liverpool in the semi-final.')
# notes
rep('plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2009 final has been checked, so no watch link is published rather than a guess.',
    'plus the group phase: twelve groups of four playing home and away, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all twelve agree). The country code the source prints beside each club is kept in the name. The round the source calls the First Round is the play-off round played after the third qualifying round, and it is labelled that way here. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2010 final has been checked, so no watch link is published rather than a guess.')
rep('from the RSSSF archive of the 2008/09 European competitions. Single source',
    'from the RSSSF archive of the 2009/10 European competitions. Single source')
# next block
rep('<div><div class="k">Back</div><h3>Season 2008/09</h3><p>Every competition of the season.</p></div>',
    '<div><div class="k">Back</div><h3>Season 2009/10</h3><p>Every competition of the season.</p></div>')
rep('<a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a>',
    '<a href="../season-2009-10.html" style="color:var(--brass)">Back to the season &#8594;</a>')
# page chrome
rep('doc = page("UEFA Cup 2008/09 — Anno Zero", body, root="../", active="season",',
    'doc = page("Europa League 2009/10 — Anno Zero", body, root="../", active="season",')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09",',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10",')
rep('foot_season="Season 2008/09", foot_src=SRC_2008)',
    'foot_season="Season 2009/10", foot_src=SRC_2009)')
rep('"c", "uefa-cup-2008-09.html"', '"c", "europa-league-2009-10.html"')
rep('print("uefa 2009 built:"', 'print("europa 2010 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_uefa_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + 'build_uefa_2010(); ', 1)
old = '  ("Europa League", "Europe", "Not built yet", "mapped", ""),'
new = '  ("Europa League", "Europe", "166 ties &#183; 12 groups &#183; qualifying rounds to the final", "open", "c/europa-league-2009-10.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_uefa_2010')
