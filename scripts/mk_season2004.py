import re

p = '/workspace/site/build.py'
s = open(p).read()

# 1. open the season in the selector
s = s.replace('OPEN = {2000, 2001, 2002}', 'OPEN = {2000, 2001, 2002, 2003}', 1)
s = s.replace('<b>Three seasons are open.</b><a href="season-2001-02.html" style="color:var(--brass);margin-left:6px">2001/02 &#8594;</a><a href="season-2002-03.html" style="color:var(--brass);margin-left:10px">2002/03 &#8594;</a>',
              '<b>Four seasons are open.</b><a href="season-2001-02.html" style="color:var(--brass);margin-left:6px">2001/02 &#8594;</a><a href="season-2002-03.html" style="color:var(--brass);margin-left:10px">2002/03 &#8594;</a><a href="season-2003-04.html" style="color:var(--brass);margin-left:10px">2003/04 &#8594;</a>', 1)

# 2. footer source line for the season
if 'SRC_2003 =' not in s:
    s = s.replace('SEASONS = [', 'SRC_2003 = """RSSSF archives for the 2003/04 season, beginning with the English season; each competition page\ncarries its own source note."""\n\nSEASONS = [', 1)

SEASON4 = '''
SEASON4_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2003-04.html"),
  ("Champions League", "Europe", "Not built yet", "mapped", ""),
  ("La Liga", "Spain", "Not built yet", "mapped", ""),
  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),
  ("FA Cup", "England", "Not built yet", "mapped", ""),
  ("League Cup", "England", "Not built yet", "mapped", ""),
  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),
  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),
  ("Africa Cup of Nations 2004", "Africa", "Not built yet", "mapped", ""),
  ("CAF Champions League 2004", "Africa", "Not built yet", "mapped", ""),
]


def build_season_2004():
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2003_table.json")))
    CLUBGRID_2004 = "".join(
        f'<a class="cglink" href="c/club/pl2003-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON4_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON4_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2003<em>/04</em></h1>
  <div class="comp-sub">The fourth season &#183; England is open, the rest follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON4_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Arsenal &#183; 90 pts, unbeaten</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">16 August 2003</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">15 May 2004</div></div>
    <div class="fact"><div class="k">Status</div><div class="v">In build</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON4_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: all 380 results with scorers, the final table and the table after every round. The rest of the season is being built in the same order as the seasons before it, and each competition opens here as it lands. Nothing is listed as open until it is built.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archive of the 2003/04 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <p class="lede">Each club's page carries all 38 league matches with dates, scores and scorers, the home and away split worked out from them, the biggest win and heaviest defeat, and the manager and captain.</p>
  <div class="clubgrid">{CLUBGRID_2004}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2003/04 — Anno Zero", body, root="", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2003)
    open(os.path.join(OUT, "season-2003-04.html"), "w").write(doc)
    print("season 2003/04 built:", open_count, "open")


'''

if 'SEASON4_COMPS' not in s:
    s = s.replace('def build_season_2003():', SEASON4.strip('\n') + '\n\ndef build_season_2003():', 1)

CALLS = ('build_season_2004(); '
         'build_pl_season("2003/04", "pl2003.json", "pl2003_table.json", "premier-league-2003-04", '
         '"season-2003-04.html", "16 August 2003", "15 May 2004", "Arsenal"); '
         'build_pl_club_pages_2002("pl2003.json", "pl2003_table.json", None, "pl2003-", "2003/04", '
         '"premier-league-2003-04.html", SRC_2003); ')
if 'build_season_2004();' not in s:
    s = s.replace('build_cl_2003(); ', 'build_cl_2003(); ' + CALLS, 1)

open(p, 'w').write(s)
print('ok')
