p = '/workspace/site/build.py'
src = open(p).read()
lines = src.split('\n')
st = next(i for i, l in enumerate(lines) if l.startswith('def build_fa_cup_2009('))
en = next(i for i, l in enumerate(lines) if i > st and l.startswith('def '))
fn = '\n'.join(lines[st:en]).rstrip('\n')

def rep(old, new):
    global fn
    assert old in fn, 'MISSING: ' + old[:80]
    fn = fn.replace(old, new, 1)

rep('def build_fa_cup_2009():', 'def build_fa_cup_2010():')
rep('"""FA Cup 2008/09 - Chelsea beat Everton at Wembley."""',
    '"""FA Cup 2009/10 - Chelsea beat Portsmouth at Wembley."""')
rep('facup2009.json', 'facup2010w.json')

# this source keeps replays inside their round with a note, not as separate rounds
rep('''    order = ["1st Round", "2nd Round", "3rd Round", "4th Round", "5th Round", "Quarter-finals", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        base = nm.replace(" Replays", "").replace(" Replay", "")
        if "Replay" in nm:
            reps.setdefault(base, []).extend(r["matches"])
        else:
            by.setdefault(base, []).extend(r["matches"])
    titles = {"1st Round": "First Round", "2nd Round": "Second Round", "3rd Round": "Third Round",
              "4th Round": "Fourth Round", "5th Round": "Fifth Round", "Quarter-finals": "Quarter-finals",
              "Semi-finals": "Semi-finals"}''',
    '''    order = ["First round", "Second round", "Third round", "Fourth round", "Fifth round",
             "Sixth round", "Semi-finals"]
    by, reps = {}, {}
    for r in d:
        nm = r["name"]
        for m in r["matches"]:
            if m.get("note") == "replay":
                reps.setdefault(nm, []).append(m)
            else:
                by.setdefault(nm, []).append(m)
    titles = {"First round": "First round", "Second round": "Second round", "Third round": "Third round",
              "Fourth round": "Fourth round", "Fifth round": "Fifth round", "Sixth round": "Sixth round",
              "Semi-finals": "Semi-finals"}''')

rep('<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 30 May 2009</div>',
    '<div class="fc-k">Final &#183; Wembley Stadium, London &#183; 15 May 2010</div>')
rep('<div class="fc-t"><span>Everton</span>{crest("Everton", root="../", cls="fc-cr")}</div>',
    '<div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>')
rep('<div class="fc-sc">1&#8211;2</div>', '<div class="fc-sc">1&#8211;0</div>')
rep('<div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>',
    '<div class="fc-t">{crest("Portsmouth", root="../", cls="fc-cr")}<span>Portsmouth</span></div>')
rep('<div class="fc-sub">Saha after 25 seconds, then Drogba and Lampard</div>',
    '<div class="fc-sub">1&#8211;0 at Wembley &#183; Portsmouth, the last relegated club to reach the final</div>')
rep('<div class="fc-goals"><span>Saha 1&#8242;</span><span>Drogba 21&#8242;, Lampard 72&#8242;</span></div>',
    '<div class="fc-goals"><span></span><span></span></div>')
rep('{cl_row(1, "Wembley Stadium, London &#183; 30 May", "Everton", "Chelsea", 1, 2, "", "", *es_scorers("Saha 1; Drogba 21, Lampard 72", 1, 2))}',
    '{cl_row(1, "Wembley Stadium, London &#183; 15 May", "Chelsea", "Portsmouth", 1, 0, "", "", "", "")}')
rep('facts = [("Winner", "Chelsea"), ("Final", "2&#8211;1 v Everton"), ("Final date", "30 May 2009"),\n             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]',
    'facts = [("Winner", "Chelsea"), ("Final", "1&#8211;0 v Portsmouth"), ("Final date", "15 May 2010"),\n             ("Venue", "Wembley Stadium, London"), ("Matches", str(total))]')
rep('&#183; 8 November 2008 &#8212; 30 May 2009', '&#183; 7 November 2009 &#8212; 15 May 2010')
rep('<div class="meta">Wembley Stadium, London &#183; 30 May 2009</div>',
    '<div class="meta">Wembley Stadium, London &#183; 15 May 2010</div>')
rep('Chelsea won the 2009 FA Cup 2&#8211;1 against Everton at Wembley. Louis Saha scored inside the first minute and Didier Drogba equalised on 21 minutes before Frank Lampard won it on 72. Chelsea had beaten Arsenal 2&#8211;1 in the semi-final; Everton had knocked out Manchester United on penalties after a goalless draw.',
    'Chelsea won the 2010 FA Cup 1&#8211;0 against Portsmouth at Wembley on 15 May 2010, completing the league and cup double. Chelsea had beaten Aston Villa 3&#8211;0 in the semi-final; Portsmouth, relegated from the Premier League that season, had beaten Tottenham 2&#8211;0 after extra time in the other.')
rep('The source calls the fifth round the 1/8 finals; it is labelled Fifth Round here, as in the rest of this archive, and its ties are unchanged. It prints the second-round tie between Droylsden and Chesterfield as abandoned at 0-2 without a result, so that tie is not shown as a match here.',
    'Rounds one to three come from the Wikipedia article for this season, which gives every tie with its attendance but no per-match dates or scorers; from the fourth round on the same article agrees with the RSSSF file for this season on all 39 matches, scores included, and the page uses the RSSSF dates where they exist. The sixth round is the quarter-final round.')
rep('Every match of the competition from the first round to the final, replays included, with the scorers the source gives for each; it prints no attendances for this season, so the rows carry none.',
    'Every match of the competition from the first round to the final, replays included, with the attendance where the source gives one. Neither source prints goalscorers for this season, so the rows carry scores only.')
rep('no verified footage of the 2009 final has been checked', 'no verified footage of the 2010 final has been checked')
rep('RSSSF archive of the 2008/09 FA Cup.', 'Wikipedia\u2019s 2009\u201310 FA Cup article, cross-checked against the RSSSF archive of the 2009/10 English season for every tie from the fourth round on.')
rep('season-2008-09.html">Season 2008/09</a> <span>/</span> <a href="../season-2008-09.html#competitions">Competitions</a>',
    'season-2009-10.html">Season 2009/10</a> <span>/</span> <a href="../season-2009-10.html#competitions">Competitions</a>')
rep('<h3>Season 2008/09</h3>', '<h3>Season 2009/10</h3>')
rep('"FA Cup 2008/09 — Anno Zero"', '"FA Cup 2009/10 — Anno Zero"')
rep('nav_season="season-2008-09.html", nav_label="Season 2008/09"',
    'nav_season="season-2009-10.html", nav_label="Season 2009/10"')
rep('foot_season="Season 2008/09", foot_src=SRC_2008', 'foot_season="Season 2009/10", foot_src=SRC_2009')
rep('"fa-cup-2008-09.html"', '"fa-cup-2009-10.html"')
rep('print("fa cup 2009 built:"', 'print("fa cup 2010 built:"')

i = next(i for i, l in enumerate(lines) if l.startswith('def build_fa_cup_2009('))
lines = lines[:i] + fn.split('\n') + [''] + lines[i:]
src = '\n'.join(lines)

call = 'build_fa_cup_2010(); '
anchor = 'build_season_2008(); '
assert anchor in src
src = src.replace(anchor, anchor + call, 1)
old = '  ("FA Cup", "England", "Not built yet", "mapped", ""),'
new = '  ("FA Cup", "England", "151 matches &#183; first round to the final", "open", "c/fa-cup-2009-10.html"),'
assert old in src
src = src.replace(old, new, 1)
open(p, 'w').write(src)
print('inserted build_fa_cup_2010')
