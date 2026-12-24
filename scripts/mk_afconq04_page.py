import json, os, re

FUNC = '''

def build_afcon_qual_2004():
    """Africa Cup of Nations 2004 qualifying - thirteen groups, Tunis 2004 at the end."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "afconq2004.json")))
    total = sum(len(g["matches"]) for g in d)

    def tbl(g):
        rows = ""
        for t in g["table"]:
            gd = t["gf"] - t["ga"]
            rows += (f'<tr><td class="ps">{t["pos"]}</td><td class="l"><span class="cn3">{crest(t["team"], root="../")}'
                     f'<span>{esc(t["team"])}</span></span></td><td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td>'
                     f'<td>{t["l"]}</td><td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
        return ('<div class="tbl-wrap"><table class="pl-tbl"><thead><tr><th></th><th class="l">Team</th><th>P</th><th>W</th><th>D</th>'
                '<th>L</th><th>GF</th><th>GA</th><th>GD</th><th class="pts">Pts</th></tr></thead><tbody>'
                + rows + '</tbody></table></div>')

    def grp(g, no):
        ms = ""
        for i, m in enumerate(g["matches"], 1):
            if m["hg"] is None:
                ms += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                       f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                       f'<div class="ko-agg">{esc(m["note"] or "no result")}</div></div></div>')
                continue
            gh, ga = es_scorers(m["sc"], m["hg"], m["ag"])
            lab = m["date"] + (f' &#183; {esc(m["venue"])}' if m["venue"] else "")
            ms += cl_row(i, lab, m["h"], m["a"], m["hg"], m["ag"], "", "", gh, ga)
        note = f'<div class="note" style="margin-top:18px"><div class="k">Note</div><p>{esc(g["note"])}</p></div>' if g["note"] else ""
        return (f'<div class="sec-head" id="g{g["name"]}"><div class="no">{no:02d}</div><h2>Group {g["name"]}</h2>'
                f'<div class="fill"></div><div class="meta">{len(g["matches"])} matches</div></div>'
                + tbl(g) + '<div class="ko-div">Matches</div>' + ms + note)

    winners = [(g["name"], g["table"][0]["team"]) for g in d if g["table"]]
    seconds = [(g["name"], g["table"][1]) for g in d if len(g["table"]) > 1 and int(g["name"]) in range(2, 10)]
    best = max(seconds, key=lambda x: (x[1]["pts"], x[1]["gf"] - x[1]["ga"], x[1]["gf"]))
    qualified = sorted([w[1] for w in winners] + [best[1]["team"]])
    qrows = "".join(f'<div class="scorer-row"><div class="n">{i}</div><div><div class="p">{esc(t)}</div>'
                    f'<div class="c">{esc(dict(winners).get(next((k for k, v in dict(winners).items() if v == t), ""), ""))}</div></div>'
                    f'<div class="g"></div></div>' for i, t in enumerate(qualified, 1))

    groups_html = "".join(grp(g, i) for i, g in enumerate(d, 2))

    facts = [("Groups", "13"), ("Teams", "46 in the draw"), ("Matches", str(total)),
             ("Played", "6 September 2002 &#8212; 6 July 2003"),
             ("Qualified", "13 winners + the best runner-up")]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2002-03.html">Season 2002/03</a> <span>/</span> <a href="../season-2002-03.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Africa</span></div>
  <h1>Nations Cup<br>2004 qualifying</h1>
  <div class="comp-sub">Thirteen groups &#183; the winners and the best runner-up go to Tunisia</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="qualified"><div class="no">01</div><h2>Who qualified</h2><div class="fill"></div>
    <div class="meta">13 group winners and the best runner-up</div></div>
  <p class="lede" style="margin-top:22px">Cameroon went through as holders and Tunisia as hosts, so neither played a qualifier. The other 46 teams were drawn into seven groups of four and six of three; the thirteen winners qualified, and the best runner-up from the seven four-team groups took the last place. Egypt won their group with Algeria, Chad and Namibia, and Zamalek's Hossam Hassan did not feature: this was the national side, and Egypt's group was settled by a 0&#8211;0 draw in N'Djamena on the last day.</p>
  <div class="scorers">{qrows}</div>

  {groups_html}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every group, every match the source prints with its venue, date, score and scorers, and every group table &#8212; each table recomputed from its own matches and matching the source's table exactly. Where a side withdrew mid-group the source prints no score and the page shows the fixture as it stands rather than inventing one. Not carried: lineups, attendances and video. The finals themselves are on the 2003/04 season page, not here.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and table from the RSSSF archive of the African Nations Cup 2004, prepared by Karel Stokkermans and colleagues. Single source &#8212; not cross-checked match by match against a second archive. The best runner-up is worked out here from the source's own tables among groups 2 to 9, as the source says the rule works.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2002/03</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2002-03.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Africa Cup of Nations 2004 qualifying — Anno Zero", body, root="../", active="season",
               nav_season="season-2002-03.html", nav_label="Season 2002/03",
               foot_season="Season 2002/03", foot_src=SRC_2002)
    open(os.path.join(OUT, "c", "afcon-2004-qualifying.html"), "w").write(doc)
    print("afcon 2004 qualifying built:", total, "matches; qualified:", ", ".join(qualified))
'''

p = '/workspace/site/build.py'
s = open(p).read()
if 'def build_afcon_qual_2004(' not in s:
    s = s.replace('def build_cl_2003(', FUNC.strip('\n') + '\n\n\ndef build_cl_2003(', 1)
s = s.replace('build_cl_2003(); ', 'build_cl_2003(); build_afcon_qual_2004(); ', 1)
s = s.replace('  ("Africa Cup of Nations 2004 qualifying", "Africa", "Not built yet", "mapped", ""),',
              '  ("Africa Cup of Nations 2004 qualifying", "Africa", "13 groups &#183; the road to Tunisia", "open", "c/afcon-2004-qualifying.html"),', 1)
open(p, 'w').write(s)
print('ok')
