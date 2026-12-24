import re

FUNC = r'''
def build_copa_2005():
    """Copa del Rey 2004/05 - Betis beat Osasuna in extra time in Madrid."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "copadelrey2005.json")))
    titles = {"Preliminary Round": "Preliminary round", "1/32 Finals": "Last 64",
              "Round 3": "Last 32", "Round 4": "Last sixteen",
              "Quarterfinals": "Quarter-finals", "Semifinals": "Semi-finals", "Final": "Final"}
    parts, no, total = "", 2, 0
    for r in d:
        if r["name"] not in titles or r["name"] == "Final":
            continue
        ts = r["ties"]
        if not ts:
            continue
        total += len(ts)
        out = ""
        for i, t in enumerate(ts, 1):
            def sc(v):
                mm = re.fullmatch(r"(\d+)-(\d+)", v or "")
                return (int(mm.group(1)), int(mm.group(2))) if mm else None
            x1, x2 = sc(t["l1"]), sc(t["l2"])
            note = f' &#183; {esc(t["note"])}' if t["note"] else ""
            if x1 and x2:
                agg = f"{x1[0]+x2[0]}-{x1[1]+x2[1]}"
                gh1, ga1 = es_scorers(t["sc1"], x1[0], x1[1])
                gh2, ga2 = es_scorers(t["sc2"], x2[1], x2[0])
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(t["h"])} v {esc(t["a"])}</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg" + (" &#183; " + t["date"] if t["date"] else ""), t["h"], t["a"], x1[0], x1[1], "", "", gh1, ga1)
                        + cl_row(2, "second leg", t["a"], t["h"], x2[1], x2[0], "", "", gh2, ga2) + '</div>')
            elif x1:
                gh, ga = es_scorers(t["sc1"], x1[0], x1[1])
                out += cl_row(i, (t["date"] or "") + note, t["h"], t["a"], x1[0], x1[1], "", "", gh, ga)
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[r["name"]]}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ts)} ties</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Estadio Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Real Betis</span>{crest("Real Betis", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">2&#8211;1</div>
        <div class="fc-t">{crest("Osasuna", root="../", cls="fc-cr")}<span>Osasuna</span></div>
      </div>
      <div class="fc-sub">After extra time &#183; Betis&#8217;s second Copa del Rey, 28 years after the first</div>
      <div class="fc-goals"><span>Ricardo Oliveira 75&#8242;, Dani 115&#8242;</span><span>John Aloisi 84&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Vicente Calder&#243;n, Madrid &#183; 11 Jun", "Real Betis", "Osasuna", 2, 1, "", "", *es_scorers("Ricardo Oliveira 75, Dani 115; John Aloisi 84", 2, 1))}
    </div>"""

    facts = [("Winner", "Real Betis"), ("Final", "2&#8211;1 v Osasuna, after extra time"),
             ("Final venue", "Estadio Vicente Calder&#243;n, Madrid"), ("Final date", "11 June 2005"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Domestic &#183; Spain</span></div>
  <h1>Copa<br>del Rey</h1>
  <div class="comp-sub">{total} ties &#183; preliminary round to the final &#183; September 2004 &#8212; 11 June 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Vicente Calder&#243;n, Madrid &#183; 11 June 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">Real Betis won the 2005 Copa del Rey in extra time at the Vicente Calder&#243;n, Ricardo Oliveira opening the scoring on 75 minutes, John Aloisi equalising for Osasuna, and Dani heading the winner in the 115th. It was Betis&#8217;s second Copa, 28 years after the first, and it came in a season in which they also finished fourth in La Liga to reach the Champions League. The final was played in Madrid because the Spanish federation had moved it away from a fixed venue.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the preliminary round to the final, with both legs and the aggregate where the source gives two legs, and the scorers as printed. The early rounds were single matches; the quarter-finals and semi-finals were two-legged. The division code the source prints beside each smaller club is kept in the name. Not carried: lineups, attendances, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer and the final&#8217;s venue from the RSSSF archive of the 2004/05 Spanish season. Single source &#8212; not yet cross-checked tie by tie against a second archive.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("Copa del Rey 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "copa-del-rey-2004-05.html"), "w").write(doc)
    print("copa 2005 built:", total, "ties")


'''

b = open('build.py').read()
i = b.index('def build_supercopa')
b = b[:i] + FUNC.lstrip('\n') + b[i:]
b = b.replace('build_copa_2004(); build_league_cup_2004()', 'build_copa_2004(); build_copa_2005(); build_league_cup_2004()')
if 'build_copa_2005()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_copa_2004()', 'build_copa_2004(); build_copa_2005()', 1)
b = b.replace('  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),',
              '  ("Copa del Rey", "Spain", "80 ties &#183; preliminary round to the final", "open", "c/copa-del-rey-2004-05.html"),')
open('build.py', 'w').write(b)
print('builder added')
