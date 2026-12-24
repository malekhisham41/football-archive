FUNC = r'''
def build_afcon_2008():
    """AFCON 2008 finals in Ghana - Egypt beat Cameroon in Accra."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afcon2008.json")))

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
    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m.get("venue") else ""),
                            m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    for key, label in (("Quarterfinals", "Quarter-finals"), ("Semifinals", "Semi-finals"),
                       ("Third Place Match", "Third place"), ("Final", "Final")):
        r = d["ko"].get(key)
        if not r or not r["matches"]:
            continue
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m.get("venue") else "")
                            + (f' &#183; {esc(m["note"])}' if m.get("note") else ""),
                            m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(r["matches"], 1))
        parts += (f'<div class="sec-head" id="ko{no}"><div class="no">{no:02d}</div><h2>{label}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["matches"])} matches</div></div>{ms}')
        no += 1

    facts = [("Winner", "Egypt"), ("Final", "1&#8211;0 v Cameroon"), ("Venue", "Ohene Djan Stadium, Accra"),
             ("Date", "10 February 2008"), ("Teams", "16")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2006-07.html">Season 2006/07</a> <span>/</span> <a href="../season-2006-07.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2008</h1>
  <div class="comp-sub">16 teams &#183; four groups and a knockout &#183; 20 January &#8212; 10 February 2008 &#183; Ghana</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Accra &#183; 10 February 2008</div></div>
  <div class="final-card">
      <div class="fc-k">Final &#183; Accra &#183; 10 February 2008</div>
      <div class="fc-line">
        <div class="fc-t"><span>Cameroon</span>{crest("Cameroon", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;1</div>
        <div class="fc-t">{crest("Egypt", root="../", cls="fc-cr")}<span>Egypt</span></div>
      </div>
      <div class="fc-sub">Egypt&#8217;s sixth African title, and their second in a row</div>
      <div class="fc-goals"><span></span><span>Mohamed Aboutreika 77&#8242;</span></div>
  </div>
  <p class="lede" style="margin-top:26px">Egypt won the 2008 Africa Cup of Nations 1&#8211;0 against Cameroon in Accra, Mohamed Aboutreika scoring on 77 minutes. It was Egypt&#8217;s sixth title and their second in a row, after winning in Cairo in 2006, and they did it without conceding a goal in the knockout rounds.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every match of the finals: the four groups with tables recomputed from the six results in each and checked against the source (all four agree), then the quarter-finals, semi-finals, third-place match and final. Not carried: lineups, attendances, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date and venue from the RSSSF archive of the 2008 African Nations Cup, final tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2006/07</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2006-07.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2008 — Anno Zero", body, root="../", active="season",
               nav_season="season-2006-07.html", nav_label="Season 2006/07",
               foot_season="Season 2006/07", foot_src=SRC_2006)
    open(os.path.join(OUT, "c", "afcon-2008.html"), "w").write(doc)
    print("afcon 2008 built")


'''

b = open('build.py').read()
i = b.index('def build_afcon_qual_2008')
b = b[:i] + FUNC.lstrip('\n') + b[i:]
if 'build_afcon_2008()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_afcon_qual_2008();', 'build_afcon_qual_2008(); build_afcon_2008();', 1)
b = b.replace('  ("Africa Cup of Nations 2008 finals", "Africa", "Not built yet", "mapped", ""),',
              '  ("Africa Cup of Nations 2008 finals", "Africa", "16 teams &#183; four groups &#183; final in Accra", "open", "c/afcon-2008.html"),', 1)
open('build.py', 'w').write(b)
print('afcon 2008 added')
