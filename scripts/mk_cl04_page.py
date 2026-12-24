FUNC = '''

def build_cl_2004():
    """UEFA Champions League 2003/04 - Porto's year."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cl2004.json")))
    g1, qf, sf, final = d["g1"], d["qf"], d["sf"], d["final"]

    def grp(g, no):
        rows, last_d = "", None
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hs"], m["as_"])
            rows += cl_row(i, m["d"], clname(m["h"]), clname(m["a"]), m["hs"], m["as_"], m["hht"], m["aht"], gh, ga)
        trows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            trows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(clname(t["team"]), root="../")}'
                      f'<span>{esc(clname(t["team"]))}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                      f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                '<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + trows + '</tbody></table></div><div class="ko-div">Matches</div>' + rows)

    def ties(ts, label, no):
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \\
              f'<div class="meta">{len(ts)} ties</div></div><div class="ko-div">{len(ts)} ties</div>'
        for i, m in enumerate(ts, 1):
            agg = m["agg"].replace("*", "")
            gh1, ga1 = es_scorers(m.get("sc1", ""), 0, 0)
            gh2, ga2 = es_scorers(m.get("sc2", ""), 0, 0)
            x1, y1 = (m["l1"].split("-") + ["0", "0"])[:2]
            x2, y2 = (m["l2"].split("-") + ["0", "0"])[:2]
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(clname(m["h"]))} ({esc(m["hc"])}) v {esc(clname(m["a"]))} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{esc(agg)} on aggregate</div></div>'
                    + cl_row(1, "first leg", clname(m["h"]), clname(m["a"]), x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", clname(m["a"]), clname(m["h"]), y2, x2, "", "", gh2, ga2) + '</div>')
        return out

    clubs = sorted({clname(t["team"]) for g in g1 for t in g["table"]})
    clubgrid = "".join(f'<a class="cglink" href="club/cl2003-{_slug(c)}.html"><div class="cg"><div class="cn2">{crest(c, root="../")}<span>{esc(c)}</span></div></div></a>' for c in clubs)

    gh1, ga1 = es_scorers("", 0, 0)
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Arena auf Schalke, Gelsenkirchen &#183; 26 May 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Monaco</span>{crest("AS Monaco", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;3</div>
        <div class="fc-t">{crest("FC Porto", root="../", cls="fc-cr")}<span>Porto</span></div>
      </div>
      <div class="fc-sub">Porto's second European Cup, a year after the UEFA Cup</div>
      <div class="fc-goals"><span></span><span>Carlos Alberto 39&#8242;, Deco 71&#8242;, Alenichev 75&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Arena auf Schalke, Gelsenkirchen &#183; 26 May", "AS Monaco", "FC Porto", 0, 3, "", "", gh1, ga1)}
    </div>"""

    facts = [("Clubs", "32 in the group stage"), ("Format", "Eight groups, then straight knockout"),
             ("Opened", "16 September 2003"), ("Final", "26 May 2004 &#183; Gelsenkirchen"),
             ("Champions", "Porto")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe</span></div>
  <h1>Champions<br>League</h1>
  <div class="comp-sub">32 clubs &#183; eight groups, then a straight knockout &#183; 16 September 2003 — 26 May 2004</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Arena auf Schalke, Gelsenkirchen &#183; 26 May 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Jose Mourinho's Porto won the European Cup a year after taking the UEFA Cup, and they did it the hard way: Monaco had knocked out Real Madrid and Chelsea, but Porto scored three times in the second half through Carlos Alberto, Deco and Alenichev. The season was the first with a single group stage: sixteen teams went straight from the groups to the last sixteen, and the second group phase of the previous four years was gone.</p>

  {''.join(grp(g, i) for i, g in enumerate(g1, 2))}
  {ties(qf, "Quarter-finals", 10)}
  {ties(sf, "Semi-finals", 11)}
  <div class="sec-head" id="clubs"><div class="no">12</div><h2>The clubs</h2><div class="fill"></div>
    <div class="meta">{len(clubs)} clubs</div></div>
  <div class="clubgrid">{clubgrid}</div>

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All eight groups with every match, each group table recomputed from its twelve matches and matching the source's own table exactly, the knockouts with both legs and the aggregate, and the final. Not carried: the qualifying rounds before the group stage, attendances, lineups and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, table and the final's goals from the RSSSF archive of the UEFA Champions League and UEFA Cup 2003/04. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Champions League 2003/04 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "champions-league-2003-04.html"), "w").write(doc)
    print("cl 2004 built:", len(clubs), "clubs")
'''

p = '/workspace/site/build.py'
s = open(p).read()
if 'def build_cl_2004(' not in s:
    s = s.replace('def build_cl_2003(', FUNC.strip('\n') + '\n\n\ndef build_cl_2003(', 1)
if 'build_cl_2004();' not in s:
    s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_cl_2004(); '
                  'build_cl_club_pages_2002("cl2004.json", "cl2003-", "2003/04", "champions-league-2003-04.html", SRC_2003); ', 1)
s = s.replace('  ("Champions League", "Europe", "Not built yet", "mapped", ""),',
              '  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Gelsenkirchen", "open", "c/champions-league-2003-04.html"),', 1)
open(p, 'w').write(s)
print('ok')
