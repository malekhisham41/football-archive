FUNC = r'''
def build_afcon_qual_2008():
    """AFCON 2008 qualifying - twelve groups, Ghana the hosts."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2008.json")))

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    parts, no = "", 2
    for g in d:
        ms = "".join(cl_row(i, "", m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        wd = ""
        if g["withdrawn"]:
            wd = '<div class="ko-div">Withdrawn</div>' + "".join(
                f'<p class="lede">{esc(w["team"])} &#8212; {esc(w["note"])}</p>' for w in g["withdrawn"])
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1]}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}{wd}')
        no += 1

    total = sum(len(g["matches"]) for g in d)
    facts = [("Groups", "12"), ("Matches", str(total)),
             ("Qualified", "Ghana (hosts) plus the 12 group winners and the three best runners-up from groups 2&#8211;11"),
             ("Played", "September 2006 &#8212; October 2007")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2005-06.html">Season 2005/06</a> <span>/</span> <a href="../season-2005-06.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2008 qualifying</h1>
  <div class="comp-sub">12 groups &#183; {total} matches &#183; September 2006 &#8212; October 2007</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="how"><div class="no">01</div><h2>How it worked</h2><div class="fill"></div>
    <div class="meta">Twelve groups, then the best runners-up</div></div>
  <p class="lede">Twelve groups, each played home and away, decided Africa&#8217;s places at the 2008 finals in Ghana. Every group winner qualified, along with the three best runners-up from groups 2 to 11, and Ghana qualified as hosts. The tables here are recomputed from the {total} group results and checked against the source&#8217;s own tables; all twelve agree.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of all twelve groups with the final tables, recomputed from the results. Teams that withdrew before playing are listed under their group as the source gives them rather than being counted in the table. Not carried: the finals in Ghana (a page of their own), lineups, attendances, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result and table from the RSSSF archive of the 2008 African Nations Cup, qualifying tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2005/06</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2005-06.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2008 qualifying — Anno Zero", body, root="../", active="season",
               nav_season="season-2005-06.html", nav_label="Season 2005/06",
               foot_season="Season 2005/06", foot_src=SRC_2005)
    open(os.path.join(OUT, "c", "afcon-2008-qualifying.html"), "w").write(doc)
    print("afcon qual 2008 built:", total, "matches")


'''

b = open('build.py').read()
i = b.index('def build_afcon_qual_2006')
b = b[:i] + FUNC.lstrip('\n') + b[i:]
if 'build_afcon_qual_2008()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_afcon_qual_2006();', 'build_afcon_qual_2006(); build_afcon_qual_2008();', 1)
b = b.replace('  ("Africa Cup of Nations 2008 qualifying", "Africa", "Not built yet", "mapped", ""),',
              '  ("Africa Cup of Nations 2008 qualifying", "Africa", "12 groups &#183; 132 matches", "open", "c/afcon-2008-qualifying.html"),', 1)
open('build.py', 'w').write(b)
print('afcon 2008 added')
