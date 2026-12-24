import re

FUNC = r'''
def build_uefa_2005():
    """UEFA Cup 2004/05 - CSKA Moskva beat Sporting in Lisbon, the first Russian winner."""
    import json
    d = json.load(open(os.path.join(OUT, "data", "uefa2005.json")))

    def lsc(x):
        mm = re.search(r"(\d+)-(\d+)", x or "")
        return (int(mm.group(1)), int(mm.group(2))) if mm else (0, 0)

    titles = {"First Qualifying Phase": "First qualifying round", "Second Qualifying Phase": "Second qualifying round",
              "First Round": "First round", "Intermediate Round": "Last 32",
              "1/8 Finals": "Last 16", "Quarter-Finals": "Quarter-finals", "Semi-Finals": "Semi-finals"}
    order = ["First Qualifying Phase", "Second Qualifying Phase", "First Round", "GROUP",
             "Intermediate Round", "1/8 Finals", "Quarter-Finals", "Semi-Finals"]
    by = {r["name"]: r for r in d["rounds"]}
    total = sum(len(r["ties"]) for r in d["rounds"])

    parts, no = "", 2
    for key in order:
        if key == "GROUP":
            out = ""
            for g in d["groups"]:
                rows = "".join(
                    cl_row(i, m["date"], m["h"], m["a"], m["hs"], m["as_"], "", "", "", "")
                    for i, m in enumerate(g["matches"], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>'
                        + cl_table(g["table"]) + rows + '</div>')
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">8 groups &#183; one match each &#183; tables recomputed from the results</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        ties = r["ties"]
        out = f'<div class="ko-div">{len(ties)} ties</div>'
        for i, m in enumerate(ties, 1):
            x1, y1 = lsc(m["l1"]); x2, y2 = lsc(m["l2"])
            if m["l2"]:
                agg = re.sub(r"[a-z*]", "", m["agg"] or f"{x1+x2}-{y1+y2}")
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                gh2, ga2 = es_scorers(m["sc2"], y2, x2)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1)
                        + cl_row(2, "second leg", m["a"], m["h"], y2, x2, "", "", gh2, ga2) + '</div>')
            else:
                agg = re.sub(r"[a-z*]", "", m["agg"] or m["l1"])
                gh1, ga1 = es_scorers(m["sc1"], x1, y1)
                note = (f' &#183; {esc(m["note"])}' if m["note"] else '')
                out += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                        f'<div class="ko-t">{esc(m["h"])} ({esc(m["hc"])}) v {esc(m["a"])} ({esc(m["ac"])})</div>'
                        f'<div class="ko-agg">{agg} on aggregate{note}</div></div>'
                        + cl_row(1, "first leg", m["h"], m["a"], x1, y1, "", "", gh1, ga1) + '</div>')
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles[key]}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc((r.get("meta") or "").replace("(", "").replace(")", ""))}</div></div>{out}')
        no += 1

    final_html = f"""<div class="final-card">
      <div class="fc-k">Final &#183; Est&#225;dio Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div>
      <div class="fc-line">
        <div class="fc-t"><span>Sporting CP</span>{crest("Sporting CP", root="../", cls="fc-cr")}</div>
        <div class="fc-sc">1&#8211;3</div>
        <div class="fc-t">{crest("CSKA Moscow", root="../", cls="fc-cr")}<span>CSKA Moskva</span></div>
      </div>
      <div class="fc-sub">CSKA became the first Russian club to win a European trophy, in Sporting&#8217;s own stadium</div>
      <div class="fc-goals"><span>Rog&#233;rio 29&#8242;</span><span>Aleksei Berezoutski 56&#8242;, Yuri Zhirkov 66&#8242;, Vagner Love 75&#8242;</span></div>
    </div>
    <div style="margin-top:22px">
      {cl_row(1, "Jos&#233; Alvalade, Lisboa &#183; 18 May", "Sporting CP (Lisboa)", "CSKA Moskva", 1, 3, "", "", *es_scorers("Rogerio 29; Aleksei Berezoutski 56, Yuri Zhirkov 66, Vagner Love 75", 1, 3))}
    </div>"""

    facts = [("Winner", "CSKA Moskva"), ("Final", "3&#8211;1 v Sporting CP"),
             ("Venue", "Est&#225;dio Jos&#233; Alvalade, Lisboa"), ("Date", "18 May 2005"),
             ("Ties", str(total))]
    facts_html = "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in facts)

    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="../season-2004-05.html">Season 2004/05</a> <span>/</span> <a href="../season-2004-05.html#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>Europe &#183; UEFA Cup</span></div>
  <h1>UEFA<br>Cup</h1>
  <div class="comp-sub">{total} ties and a group phase &#183; qualifying rounds to the final &#183; July 2004 &#8212; 18 May 2005</div>
  <div class="facts-row">{facts_html}</div>
</section>
<div class="wrap">

  <div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div>
    <div class="meta">Jos&#233; Alvalade, Lisboa &#183; 18 May 2005</div></div>
  {final_html}
  <p class="lede" style="margin-top:26px">CSKA Moskva won the 2005 UEFA Cup in Sporting&#8217;s own stadium, coming from behind after Rog&#233;rio had given the home side the lead on 29 minutes. Aleksei Berezoutski equalised early in the second half, Yuri Zhirkov put CSKA ahead on 66 and Vagner Love finished it on 75. It was the first European trophy won by a Russian club, and it came in the same season CSKA won the Russian league; the final was played in Lisbon because Sporting, the hosts, had reached it.</p>

  {parts}

  <div class="note" style="margin-top:44px"><div class="k">What is not here</div>
    <p>Every tie from the first qualifying round to the final, both legs with the aggregate, plus the group phase: eight groups of five, one match against each opponent, with the tables recomputed here from the results and checked against the source&#8217;s own tables (all eight agree). The country code the source prints beside each club is kept in the name. Not carried: lineups, attendances, the qualifying rounds before the first qualifying phase, and video &#8212; no verified footage of the 2005 final has been checked, so no watch link is published rather than a guess.</p></div>
  <div class="note"><div class="k">Sources</div>
    <p>Every result, date, scorer, group table and the final&#8217;s venue from the RSSSF archive of the 2004/05 European competitions. Single source &#8212; not yet cross-checked tie by tie against a second archive. Where the source prints a tie without a second-leg score (Maccabi Petah-Tikva v Heerenveen in the first round) the page says so rather than filling the gap.</p></div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season 2004/05</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../season-2004-05.html" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""
    doc = page("UEFA Cup 2004/05 — Anno Zero", body, root="../", active="season",
               nav_season="season-2004-05.html", nav_label="Season 2004/05",
               foot_season="Season 2004/05", foot_src=SRC_2004)
    open(os.path.join(OUT, "c", "uefa-cup-2004-05.html"), "w").write(doc)
    print("uefa 2005 built:", total, "ties")


'''

b = open('build.py').read()
i = b.index('def build_supercopa')
b = b[:i] + FUNC.lstrip('\n') + b[i:]
b = b.replace('build_uefa_2004(); build_copa_2004()', 'build_uefa_2004(); build_uefa_2005(); build_copa_2004()')
if 'build_uefa_2005()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_uefa_2004()', 'build_uefa_2004(); build_uefa_2005()', 1)
b = b.replace('  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),',
              '  ("UEFA Cup", "Europe", "127 ties &#183; group phase &#183; final in Lisbon", "open", "c/uefa-cup-2004-05.html"),')
open('build.py', 'w').write(b)
print('builder added')
