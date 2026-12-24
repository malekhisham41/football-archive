FUNC = r'''
def build_season_2006():
    """The 2005/06 season page, opened with the Premier League."""
    import json as _j
    _t = _j.load(open(os.path.join(OUT, "data", "pl2006_table.json")))
    CLUBGRID_2006 = "".join(
        f'<a class="cglink" href="c/club/pl2006-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _t)
    rows = ""
    for name, region, fmt, st, href in SEASON6_COMPS:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in SEASON6_COMPS if c[3] == "open")
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>2005<em>/06</em></h1>
  <div class="comp-sub">The sixth season &#183; England is open, Spain and Egypt follow</div>
  <div class="facts-row">
    <div class="fact"><div class="k">Competitions open</div><div class="v">{open_count} of {len(SEASON6_COMPS)}</div></div>
    <div class="fact"><div class="k">Premier League</div><div class="v">Chelsea &#183; 91 pts</div></div>
    <div class="fact"><div class="k">Opened</div><div class="v">13 August 2005</div></div>
    <div class="fact"><div class="k">Final day</div><div class="v">7 May 2006</div></div>
  </div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(SEASON6_COMPS) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  <div class="note" style="margin-top:44px"><div class="k">Where this season stands</div>
    <p>The Premier League is open: every result, the table after every round, and a page for every club. La Liga, the Egyptian league and the cups follow in the same order as the seasons before, and each opens here as it lands.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Results and tables from the RSSSF archives of the 2005/06 English season. Each competition page carries its own source note.</p></div>
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_2006}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Season 2005/06 — Anno Zero", body, root="", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "season-2005-06.html"), "w").write(doc)
    print("season 2005/06 built:", open_count, "open")


'''

COMPS = '''SEASON6_COMPS = [
  ("Premier League", "England", "20 clubs &#183; 38 rounds &#183; every result", "open", "c/premier-league-2005-06.html"),
  ("Champions League", "Europe", "Not built yet", "mapped", ""),
  ("La Liga", "Spain", "Not built yet", "mapped", ""),
  ("Egyptian Premier League", "Egypt", "Not built yet", "mapped", ""),
  ("FA Cup", "England", "Not built yet", "mapped", ""),
  ("League Cup", "England", "Not built yet", "mapped", ""),
  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),
  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),
  ("Africa Cup of Nations 2008 qualifying", "Africa", "Not built yet", "mapped", ""),
  ("CAF Champions League 2006", "Africa", "Not built yet", "mapped", ""),
]

'''

b = open('build.py').read()
b = b.replace('SRC_2004 = """RSSSF archives for the 2004/05 season, beginning with the English season; each competition page\ncarries its own source note."""',
              'SRC_2004 = """RSSSF archives for the 2004/05 season, beginning with the English season; each competition page\ncarries its own source note."""\n\nSRC_2005 = """RSSSF archives for the 2005/06 season, beginning with the English season; each competition page\ncarries its own source note."""', 1)
b = b.replace('OPEN = {2000, 2001, 2002, 2003, 2004}', 'OPEN = {2000, 2001, 2002, 2003, 2004, 2005}', 1)
i = b.index('def build_season_2004():')
b = b[:i] + COMPS + FUNC.lstrip('\n') + b[i:]
b = b.replace('build_season_2004(); build_pl_season("2003/04"',
              'build_season_2006(); build_pl_season("2005/06", "pl2006.json", "pl2006_table.json", "premier-league-2005-06", "season-2005-06.html", "13 August 2005", "7 May 2006", "Chelsea"); build_season_2004(); build_pl_season("2003/04"', 1)
open('build.py', 'w').write(b)
print('season 2006 added')
