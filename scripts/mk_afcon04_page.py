FUNC = '''

def build_afcon_2004():
    """Africa Cup of Nations 2004 - Tunisia win it at home."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afcon2004.json")))
    groups, ko = d["groups"], d["ko"]
    total = sum(len(g["matches"]) for g in groups) + sum(len(v["matches"]) for v in ko.values())

    def tbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"].title(), root="../")}'
                     f'<span>{esc(t["team"].title())}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th>'
                '<th>D</th><th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table></div>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            lab = m["d"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else "")
            if m["note"]:
                lab += f' &#183; {esc(m["note"])}'
            ms += cl_row(i, lab, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return (f'<div class="sec-head" id="g{g["name"].lower()}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                + tbl(g) + '<div class="ko-div">Matches</div>' + ms)

    def round_html(name, label, no):
        ms = ko.get(name, {}).get("matches", [])
        out = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{label}</h2><div class="fill"></div>' \\
              f'<div class="meta">{len(ms)} matches</div></div>'
        for i, m in enumerate(ms, 1):
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            lab = m["d"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else "")
            if m["note"]:
                lab += f' &#183; {esc(m["note"])}'
            out += cl_row(i, lab, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        return out

    final = ko["Final"]["matches"][0]
    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Stade Olympique de Rades, Tunis &#183; 14 February 2004</div>
      <div class="fc-line">
        <div class="fc-t"><span>Tunisia</span>{crest("Tunisia", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Morocco", root="../", cls="fc-cr")}<span>Morocco</span></div>
      </div>
      <div class="fc-sub">Tunisia's first Africa Cup of Nations, won at home</div>
      <div class="fc-goals"><span>Francileudo dos Santos 5&#8242;, Ziad Jaziri 52&#8242;</span><span>Youssef Mokhtari 38&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Rades, Tunis &#183; 14 Feb", "Tunisia", "Morocco", 2, 1, "", "", *es_scorers("Francileudo dos Santos 5, Ziad Jaziri 52", 2, 1))}
    </div>"""

    facts = [("Teams", "16"), ("Groups", "Four of four"), ("Matches", str(total)),
             ("Champions", "Tunisia"), ("Final", "2&#8211;1 v Morocco &#183; 14 February 2004")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2003-04.html">Season 2003/04</a> <span>/</span> <a href="../season-2003-04.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>Africa Cup<br>of Nations 2004</h1>
  <div class="comp-sub">16 teams &#183; four groups, then a straight knockout &#183; 24 January — 14 February 2004 &#183; Tunisia</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Stade Olympique de Rades, Tunis &#183; 14 February 2004</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Tunisia won the Africa Cup of Nations for the first time, at home, beating Morocco in the final in Rades. Francileudo dos Santos scored after five minutes, Youssef Mokhtari levelled before half-time, and Ziad Jaziri won it seven minutes into the second half. Egypt went out in the group stage: a 2-1 defeat by Algeria on the last day left them third in Group C behind Cameroon and Algeria.</p>

  {''.join(grp(g, i) for i, g in enumerate(groups, 2))}
  {round_html("Quarterfinals", "Quarter-finals", 6)}
  {round_html("Semifinals", "Semi-finals", 7)}
  {round_html("Third Place Match", "Third place", 8)}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>All four groups with every match, each table recomputed from its six matches and matching the source's own table exactly, and the knockout rounds with the extra-time and penalty notes as printed. Not carried: lineups, attendances and video &#8212; no verified footage of this final has been checked, so no watch link is published rather than a guess. The qualifying competition is on the 2002/03 season page.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, venue and scorer from the RSSSF archive of the African Nations Cup 2004. Single source &#8212; not cross-checked match by match against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2003/04</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2003-04.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2004 — Anno Zero", body, root="../", active="season",
               nav_season="season-2003-04.html", nav_label="Season 2003/04",
               foot_season="Season 2003/04", foot_src=SRC_2003)
    open(os.path.join(OUT, "c", "afcon-2004.html"), "w").write(doc)
    print("afcon 2004 built:", total, "matches")
'''

p = '/workspace/site/build.py'
s = open(p).read()
if 'def build_afcon_2004(' not in s:
    s = s.replace('def build_cl_2004(', FUNC.strip('\n') + '\n\n\ndef build_cl_2004(', 1)
if 'build_afcon_2004();' not in s:
    s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_afcon_2004(); ', 1)
s = s.replace('  ("Africa Cup of Nations 2004", "Africa", "Not built yet", "mapped", ""),',
              '  ("Africa Cup of Nations 2004", "Africa", "16 teams &#183; Tunisia won it at home", "open", "c/afcon-2004.html"),', 1)
open(p, 'w').write(s)
print('ok')
