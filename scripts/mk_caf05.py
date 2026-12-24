FUNC = r'''
def build_caf_2005():
    """CAF Champions League 2005 - Al Ahly beat Etoile du Sahel over two legs."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "cafcl2005.json")))

    def sc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    def gtbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<table class="pl-tbl"><thead><tr><th></th><th class="l">Club</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table>')

    def two_legged(ties, label):
        out = f'<div class="ko-div">{label}</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = sc(m["l1"]); x2, y2 = sc(m["l2"])
            gh1, ga1 = es_scorers(m["sc1"], x1, y1)
            gh2, ga2 = es_scorers(m["sc2"], y2, x2)
            agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
            note = f' &#183; {esc(m["note"])}' if m.get("note") else ""
            body = (cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                    + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2))
            out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                    f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                    f'<div class="ko-agg">{agg} on aggregate{note}</div></div>' + body + '</div>')
        return out

    titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}
    parts, no = "", 2
    for r in d["qual"]:
        if not r["ties"]:
            continue
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(r["ties"])} ties</div></div>'
                  + two_legged(r["ties"], f'{len(r["ties"])} ties'))
        no += 1

    for g in d["groups"]:
        ms = "".join(cl_row(i, m["date"], m["h"], m["a"], m["hg"], m["ag"], "", "", "", "")
                     for i, m in enumerate(g["matches"], 1))
        parts += (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div>'
                  f'<h2>Group {g["name"]}</h2><div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                  f'<div class="tbl-wrap">{gtbl(g)}</div><div class="ko-div">Matches</div>{ms}')
        no += 1

    parts += (f'<div class="sec-head" id="semis"><div class="no">{no:02d}</div><h2>Semi-finals</h2>'
              f'<div class="fill"></div><div class="meta">2 ties &#183; two legs</div></div>'
              + two_legged(d["semis"], "2 ties"))

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; two legs &#183; Sousse and Cairo &#183; 29 October and 12 November 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">0&#8211;3</div>
        <div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>
      </div>
      <div class="fc-sub">Al Ahly won 3&#8211;0 on aggregate &#183; their fourth African title, and the first of three in a row</div>
      <div class="fc-goals"><span></span><span>Aboutraika 20&#8242;, Osama Hosni 51&#8242;, Barakat 90&#8242; (second leg)</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "first leg &#183; Stade olympique de Sousse &#183; 29 Oct", "Etoile du Sahel", "Al Ahly", 0, 0, "", "", "", "")}
      {cl_row(2, "second leg &#183; Cairo &#183; 12 Nov", "Al Ahly", "Etoile du Sahel", 3, 0, "", "", *es_scorers("Aboutraika 20, Osama Hosni 51, Barakat 90", 3, 0))}
    </div>"""

    facts = [("Winner", "Al Ahly"), ("Final", "3&#8211;0 on aggregate v Etoile du Sahel"),
             ("First leg", "0&#8211;0 in Sousse, 29 October"), ("Second leg", "3&#8211;0 in Cairo, 12 November"),
             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa &#183; CAF Champions League</span></div>
  <h1>CAF Champions<br>League 2005</h1>
  <div class="comp-sub">43 ties and two groups &#183; preliminary round to the final &#183; January &#8212; 12 November 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Sousse and Cairo &#183; 29 October and 12 November 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Al Ahly won the 2005 CAF Champions League with a 3&#8211;0 win in Cairo after a goalless first leg in Sousse. Mohammed Aboutraika, Osama Hosni and Mohamed Barakat scored in the second leg. It was Al Ahly&#8217;s fourth African title and the first of three in a row under Manuel Jose, and it came after they had knocked out their own city rivals Zamalek in the semi-final, 4&#8211;1 on aggregate.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, both legs with the aggregate, plus the two group tables recomputed here from the twelve matches in each group and checked against the source&#8217;s own tables (both agree). The country code the source prints beside each club is kept in the name. The source prints the preliminary-round tie between Asante Kotoko and Wallidan as a walkover with no scores, after Wallidan were withdrawn by the Gambian federation; the page carries the competition without that tie rather than inventing a score. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and group table from the RSSSF archive of the 2005 African club competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("CAF Champions League 2005 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "caf-champions-league-2005.html"), "w").write(doc)
    print("caf 2005 built")


'''

b = open('build.py').read()
i = b.index('def build_afcon_2004')
b = b[:i] + FUNC.lstrip('\n') + b[i:]
if 'build_caf_2005()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_caf_2004()', 'build_caf_2004(); build_caf_2005()', 1)
b = b.replace('  ("CAF Champions League 2005", "Africa", "Not built yet", "mapped", ""),',
              '  ("CAF Champions League 2005", "Africa", "43 ties &#183; two groups &#183; final in Cairo", "open", "c/caf-champions-league-2005.html"),')
open('build.py', 'w').write(b)
print('builder added')
