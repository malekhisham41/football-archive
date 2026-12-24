p = '/workspace/site/build.py'
s = open(p).read()

s = s.replace('OPEN = {2000, 2001, 2002, 2003}', 'OPEN = {2000, 2001, 2002, 2003, 2004}', 1)
s = s.replace('<b>Four seasons are open.</b>', '<b>Five seasons are open.</b>', 1)
s = s.replace('style="color:var(--brass);margin-left:10px">2003/04 &#8594;</a>',
              'style="color:var(--brass);margin-left:10px">2003/04 &#8594;</a><a href="season-2004-05.html" style="color:var(--brass);margin-left:10px">2004/05 &#8594;</a>', 1)

if 'SRC_2004 =' not in s:
    s = s.replace('SEASONS = [', 'SRC_2004 = """RSSSF archives for the 2004/05 season, beginning with the English season; each competition page\ncarries its own source note."""\n\nSEASONS = [', 1)

SEASON5 = '''
SEASON5_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2004-05.html"),
  ("Champions League", "Europe", "Not built yet", "mapped", ""),
  ("La Liga", "Spain", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/la-liga-2004-05.html"),
  ("Egyptian Premier League", "Egypt", "14 clubs &#183; 26 rounds &#183; every result", "open", "c/egyptian-premier-league-2004-05.html"),
  ("FA Cup", "England", "Not built yet", "mapped", ""),
  ("League Cup", "England", "Not built yet", "mapped", ""),
  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),
  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),
  ("Africa Cup of Nations 2006 qualifying", "Africa", "Not built yet", "mapped", ""),
  ("CAF Champions League 2005", "Africa", "Not built yet", "mapped", ""),
]


def build_season_2005():
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2005_table.json")))
    _e = _j.load(open(os.path.join(OUT, "data", "es2004-05.json")))["table"]
    _g = _j.load(open(os.path.join(OUT, "data", "eg2004-05.json")))["table"]
    CLUBGRID_EG_2005 = "".join(
        f'<a class="cglink" href="c/club/eg2004-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _g)
    CLUBGRID_ES_2005 = "".join(
        f'<a class="cglink" href="c/club/es2004-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _e)
    CLUBGRID_2005 = "".join(
        f'<a class="cglink" href="c/club/pl2005-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON5_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON5_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2004<em>/05</em></h1>
  <div class="comp-sub">The fifth season &#183; England, Spain and Egypt are open</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON5_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Chelsea &#183; 95 pts</div></div>
    <div class="fact"><div class="k">La Liga</div><div class="v">Barcelona &#183; 84 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">14 August 2004</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">15 May 2005</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON5_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The three leagues are open: every result, the table after every round, and a page for every club. The cups and the European competitions follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2004/05 English, Spanish and Egyptian seasons. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2005}</div>
  <div class="sec-head" id="clubpages-es"><div class="no">03</div><h2>The 20 La Liga clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_ES_2005}</div>
  <div class="sec-head" id="clubpages-eg"><div class="no">04</div><h2>The 14 Egyptian clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_EG_2005}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2004/05 — Anno Zero", body, root="", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "season-2004-05.html"), "w").write(doc)
    print("season 2004/05 built:", open_count, "open")


'''
if 'SEASON5_COMPS' not in s:
    s = s.replace('def build_season_2004():', SEASON5.strip('\n') + '\n\ndef build_season_2004():', 1)

CALLS = ('build_season_2005(); '
         'build_pl_season("2004/05", "pl2005.json", "pl2005_table.json", "premier-league-2004-05", '
         '"season-2004-05.html", "14 August 2004", "15 May 2005", "Chelsea"); '
         'build_pl_club_pages_2002("pl2005.json", "pl2005_table.json", "pl2005_personnel.json", "pl2005-", "2004/05", '
         '"premier-league-2004-05.html", SRC_2004); '
         'build_la_liga_season("2004/05", "es2004-05.json", "la-liga-2004-05", "season-2004-05.html", '
         '"Barcelona &#183; 84 pts", "28 August 2004 &#8212; 29 May 2005"); '
         'build_league_club_pages_2002("La Liga", "es2004-05.json", "es2004-05.json", "la-liga-2004-05.html", '
         '"La Liga", None, "es2004-", "2004/05", SRC_2004, "RSSSF archive of the 2004/05 Spanish season"); '
         'build_league_season("Egyptian<br>Premier League", "Domestic &#183; Egypt", "eg2004-05.json", '
         '"egyptian-premier-league-2004-05", "season-2004-05.html", "2004/05", "Al Ahly &#183; 74 pts", '
         '"September 2004 &#8212; May 2005", "All results, dates, scorers and the final table from the RSSSF archive of the '
         '2004/05 Egyptian season. Single source for this season."); '
         'build_league_club_pages_2002("Egyptian Premier League", "eg2004-05.json", "eg2004-05.json", '
         '"egyptian-premier-league-2004-05.html", "Egyptian Premier League", None, "eg2004-", "2004/05", SRC_2004, '
         '"RSSSF archive of the 2004/05 Egyptian season"); ')
if 'build_season_2005();' not in s:
    s = s.replace('build_cl_2003(); ', 'build_cl_2003(); ' + CALLS, 1)
open(p, 'w').write(s)
print('ok')
