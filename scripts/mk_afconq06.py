FUNC = r'''
def build_afcon_qual_2006():
    """AFCON 2006 qualifying - five groups, doubling as CAF's World Cup qualifying."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2006.json")))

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

    def sc(x):
        mm = re.match(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    parts, no = "", 2
    out = ""
    for i, t in enumerate(d["ties"], 1):
        x1, y1 = sc(t["l1"]); x2, y2 = sc(t["l2"])
        if t["l2"]:
            agg = t["agg"]
            body = (cl_row(1, "first leg" + (" &#183; " + esc(t["venue1"]) if t["venue1"] else ""), t["h"], t["a"], x1, y1, "", "", "", "")
                    + cl_row(2, "second leg" + (" &#183; " + esc(t["venue2"]) if t["venue2"] else ""), t["a"], t["h"], x2, y2, "", "", "", ""))
        else:
            agg = t["l1"]
            body = cl_row(1, "only leg" + (" &#183; " + esc(t["venue1"]) if t["venue1"] else ""), t["h"], t["a"], x1, y1, "", "", "", "")
        out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                f'<div class="ko-agg">{agg} on aggregate</div></div>' + body + '</div>')
    parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Preliminary round</h2>'
              f'<div class="fill"></div><div class="meta">{len(d["ties"])} ties &#183; October and November 2003</div></div>{out}')
    no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else ""), m["h"], m["a"],
                            m["hs"], m["as_"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].split()[1]}"><div class="no">{no:02d}</div>'
                  f'<h2>{g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    facts = [("Groups", "5 &#183; six teams each"), ("Group matches", "150"),
             ("Preliminary ties", str(len(d["ties"]))),
             ("Qualified", "Egypt (hosts) plus the top three of each group"),
             ("Also", "CAF&#8217;s qualifying for the 2006 World Cup")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; Africa Cup of Nations</span></div>
  <h1>Africa Cup of Nations<br>2006 qualifying</h1>
  <div class="comp-sub">20 preliminary ties and five groups of six &#183; October 2003 &#8212; October 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="how"><div class="no">01</div><h2>How it worked</h2><div class="fill"></div>
    <div class="meta">The same matches decided Africa&#8217;s World Cup places</div></div>
  <p class="lede">Thirty teams came through a two-legged preliminary round in October and November 2003 into five groups of six. Each group played a full double round of ten matches between June 2004 and October 2005. The top three in every group qualified for the finals in Egypt, with the hosts taking a place in Group 3, where the top four went through; the group winners also qualified for the 2006 World Cup in Germany. The source states both rules on its own page, and the tables here are recomputed from the 150 group results and checked against it.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie of the preliminary round and every match of the five groups, with dates, venues, scores and the final tables recomputed from the results &#8212; all five tables agree with the source&#8217;s own. The source prints Burkina Faso v Central Africa in the preliminary round as a walkover after Central Africa withdrew, and prints the Congo-Brazzaville v Sierra Leone tie with a single leg only; the page carries those as the source gives them rather than inventing scores. Not carried: the final tournament in Egypt (a page of its own), lineups, and video.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and table from the RSSSF archive of the 2006 African Nations Cup, qualifying tournament. Single source &#8212; not yet cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2006 qualifying — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "afcon-2006-qualifying.html"), "w").write(doc)
    print("afcon qual 2006 built")


'''

b = open('build.py').read()
i = b.index('def build_afcon_qual_2004')
b = b[:i] + FUNC.lstrip('\n') + b[i:]
if 'build_afcon_qual_2006()' not in b.split('build_home(); build_season()')[1]:
    assert 'build_afcon_qual_2004();' in b
    b = b.replace('build_afcon_qual_2004();', 'build_afcon_qual_2004(); build_afcon_qual_2006();', 1)
b = b.replace('  ("Africa Cup of Nations 2006 qualifying", "Africa", "Not built yet", "mapped", ""),',
              '  ("Africa Cup of Nations 2006 qualifying", "Africa", "20 preliminary ties &#183; five groups &#183; 150 matches", "open", "c/afcon-2006-qualifying.html"),')
open('build.py', 'w').write(b)
print('builder added')
