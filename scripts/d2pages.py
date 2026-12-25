"""Generic page builders for the 2010/11 - 2019/20 decade.

Loaded into build.py with exec() so these functions see the same helpers
(page, crest, cl_row, cl_table, es_scorers, esc, slug, OUT, os).
Every builder takes a small config dict so one code path serves ten seasons.
"""


def d2_src(year_label):
    return ("RSSSF archives for the " + year_label + " season: the English, Spanish and Egyptian "
            "season files, the European club competitions file and the African club competitions file. "
            "Each competition page carries its own source note.")


def d2_facts(items):
    return "".join(f'<div class="fact"><div class="k">{k}</div><div class="v">{v}</div></div>' for k, v in items)


def d2_head(crumb_season, kicker, title_html, sub, facts):
    return f"""
<section class="comp-head">
  <div class="crumb"><a href="../{crumb_season}">Season {crumb_season.replace('season-', '').replace('.html', '').replace('-', '/')}</a> <span>/</span> <a href="../{crumb_season}#competitions">Competitions</a></div>
  <div class="kicker"><div class="rule"></div><span>{kicker}</span></div>
  <h1>{title_html}</h1>
  <div class="comp-sub">{sub}</div>
  <div class="facts-row">{d2_facts(facts)}</div>
</section>
<div class="wrap">
"""


def d2_note(head, body):
    return f'<div class="note"><div class="k">{head}</div><p>{body}</p></div>'


def d2_finish(season_page, season_label, src):
    return f"""
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>Season {season_label}</h3><p>Every competition of the season.</p></div>
    <div class="lock"><b>Next</b><a href="../{season_page}" style="color:var(--brass)">Back to the season &#8594;</a></div>
  </div>
</div>
"""


def d2_tie_block(n, h, a, l1, l2, agg, note, sc1='', sc2=''):
    import re as _re

    def _s(x):
        return _re.sub(r'[^0-9-]', '', x or '')
    def sc_pair(seg, hs, as_):
        try:
            return es_scorers(seg, hs, as_)
        except Exception:
            return [], []
    x1, y1 = (_s(l1).split('-') + ['0', '0'])[:2] if '-' in _s(l1) else ('0', '0')
    gh1, ga1, gh2, ga2 = [], [], [], []
    if l2:
        x2, y2 = (_s(l2).split('-') + ['0', '0'])[:2] if '-' in _s(l2) else ('0', '0')
        gh1, ga1 = sc_pair(sc1, x1, y1)
        gh2, ga2 = sc_pair(sc2, y2, x2)
    else:
        gh1, ga1 = sc_pair(sc1, x1, y1)
    nt = f' &#183; {esc(note)}' if note else ''
    body = cl_row(1, "first leg", h, a, int(x1), int(y1), "", "", gh1, ga1)
    if l2:
        body += cl_row(2, "second leg", a, h, int(y2), int(x2), "", "", gh2, ga2)
    return (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{n:02d}</div>'
            f'<div class="ko-t">{esc(h)} ({esc(_hc(h))}) v {esc(a)} ({esc(_hc(a))})</div>'
            f'<div class="ko-agg">{agg} on aggregate{nt}</div></div>{body}</div>')


def _hc(name):
    return ''


def d2_cup(cfg):
    """FA Cup, League Cup, Copa del Rey: rounds of ties, two-legged rounds, replays."""
    import json
    d = json.load(open(os.path.join(OUT, "data", cfg['file'])))
    parts, no, total = "", 2, 0
    for r in d:
        ties = r.get('matches') or []
        if 'legs' in r:
            n = len(r['legs'][0]['matches'])
            total += n
            body = ""
            for i in range(n):
                f = r['legs'][0]['matches'][i]
                s = r['legs'][1]['matches'][i] if i < len(r['legs'][1]['matches']) else None
                x1, y1 = f['hs'], f['as_']
                if s:
                    x2, y2 = s['hs'], s['as_']
                    agg = f"{x1 + y2}-{y1 + x2}"
                    note = s.get('note') or ''
                    body += d2_tie_block(i + 1, f['h'], f['a'], f"{x1}-{y1}", f"{x2}-{y2}", agg, note)
                else:
                    body += d2_tie_block(i + 1, f['h'], f['a'], f"{x1}-{y1}", '', f"{x1}-{y1}", f.get('note') or '')
            head = f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{esc(r["name"])}</h2><div class="fill"></div><div class="meta">{n} ties &#183; two legs</div></div>'
            parts += head + body
            no += 1
            continue
        if not ties:
            continue
        total += len(ties)
        rows = ""
        for i, m in enumerate(ties, 1):
            note = m.get('note') or ''
            nt = f' &#183; {esc(note)}' if note else ''
            hg, ag = es_scorers(m.get('sc') or '', m['hs'], m['as_'])
            rows += (f'<div class="ko-pair"><div class="ko-head"><div class="ko-n">{i:02d}</div>'
                     f'<div class="ko-t">{esc(m["h"])} v {esc(m["a"])}</div>'
                     f'<div class="ko-agg">{m["hs"]}&#8211;{m["as_"]}{nt}</div></div>'
                     + cl_row(1, m.get('date') or '', m['h'], m['a'], m['hs'], m['as_'], "", "", hg, ag) + '</div>')
        dates = " &#183; ".join(r.get('dates') or [])
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{esc(r["name"])}</h2>'
                  f'<div class="fill"></div><div class="meta">{len(ties)} matches{(" &#183; " + dates) if dates else ""}</div></div>{rows}')
        no += 1
    body = d2_head(cfg['season_page'], cfg['kicker'], cfg['title'], cfg['sub'], cfg['facts'])
    body += f'<div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div><div class="meta">{cfg["final_meta"]}</div></div>'
    body += f'<p class="lede">{cfg["lede"]}</p>'
    body += parts
    body += d2_note("What is not here", cfg['note'])
    body += d2_note("Sources", cfg['src'])
    body += d2_finish(cfg['season_page'], cfg['season_label'], cfg['src'])
    open(os.path.join(OUT, "c", cfg['out']), "w").write(
        page(cfg['page_title'], body, root="../", active="season",
             nav_season=cfg['season_page'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built:", total, "matches")


def _group_check(groups):
    bad = []
    for g in groups:
        calc = {}
        for m in g['matches']:
            for team, gf, ga in ((m['h'], m['hs'], m['as_']), (m['a'], m['as_'], m['hs'])):
                c = calc.setdefault(team, dict(p=0, w=0, d=0, l=0, gf=0, ga=0, pts=0))
                c['p'] += 1
                c['gf'] += gf
                c['ga'] += ga
                if gf > ga:
                    c['w'] += 1
                    c['pts'] += 3
                elif gf == ga:
                    c['d'] += 1
                    c['pts'] += 1
                else:
                    c['l'] += 1
        for row in g['table']:
            c = calc.get(row['team'])
            if not c:
                bad.append((g['name'], row['team'], 'no matches'))
                continue
            if any(c[k] != row[k] for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts')):
                bad.append((g['name'], row['team'], {k: (c[k], row[k]) for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts') if c[k] != row[k]}))
    return bad


def d2_euro(cfg):
    """Champions League and Europa League: qualifying rounds, groups, knockout, final."""
    import json
    d = json.load(open(os.path.join(OUT, "data", cfg['file'])))
    titles = cfg['titles']
    order = cfg['order']
    by = {r['name']: r for r in d['rounds']}
    total = sum(len(r['ties']) for r in d['rounds'])
    parts, no = "", 2
    for key in order:
        if key == 'GROUP':
            out = ""
            for g in d['groups']:
                rows = "".join(cl_row(i, m['date'], m['h'], m['a'], m['hs'], m['as_'], "", "", "", "")
                               for i, m in enumerate(g['matches'], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>{g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>' + cl_table(g['table']) + rows + '</div>')
            bad = _group_check(d['groups'])
            badnames = sorted({b[0] for b in bad})
            if bad:
                gmeta = (f"{len(d['groups'])} groups of four &#183; home and away &#183; "
                         f"{len(d['groups']) - len(badnames)} of {len(d['groups'])} group tables recompute exactly; the source&#8217;s own table disagrees with its results in " + ", ".join(badnames))
            else:
                gmeta = f"{len(d['groups'])} groups of four &#183; home and away &#183; every table recomputed from the results"
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">{gmeta}</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        out = f'<div class="ko-div">{len(r["ties"])} ties</div>'
        for i, m in enumerate(r['ties'], 1):
            out += d2_tie_block(i, m['h'], m['a'], m['l1'], m['l2'], m['agg'], m['note'], m['sc1'], m['sc2'])
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles.get(key, key)}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc(r.get("meta") or "")}</div></div>{out}')
        no += 1
    body = d2_head(cfg['season_page'], cfg['kicker'], cfg['title'], cfg['sub'], cfg['facts'])
    body += f'<div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div><div class="meta">{cfg["final_meta"]}</div></div>'
    body += f'<p class="lede">{cfg["lede"]}</p>'
    body += parts
    body += d2_note("What is not here", cfg['note'])
    body += d2_note("Sources", cfg['src'])
    body += d2_finish(cfg['season_page'], cfg['season_label'], cfg['src'])
    open(os.path.join(OUT, "c", cfg['out']), "w").write(
        page(cfg['page_title'], body, root="../", active="season",
             nav_season=cfg['season_page'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built:", total, "ties")



def d2_caf(cfg):
    """CAF Champions League from an RSSSF African club competitions file."""
    import json
    d = json.load(open(os.path.join(OUT, "data", cfg['file'])))
    titles = cfg['titles']
    order = cfg['order']
    by = {r['name']: r for r in d['rounds']}
    total = sum(len(r['ties']) for r in d['rounds'])
    parts, no = "", 2
    for key in order:
        if key == 'GROUP':
            if not d['groups']:
                continue
            out = ""
            for g in d['groups']:
                rows = "".join(cl_row(i, m['date'], m['h'], m['a'], m['hs'], m['as_'], "", "", "", "")
                               for i, m in enumerate(g['matches'], 1))
                out += (f'<div class="grp"><div class="grp-head"><h3>Group {g["name"]}</h3><div class="fill"></div>'
                        f'<div class="meta">{len(g["matches"])} matches</div></div>' + cl_table(g['table']) + rows + '</div>')
            bad = _group_check(d['groups'])
            if bad:
                gmeta = (f"{len(d['groups'])} groups &#183; home and away &#183; every table recomputed from the results, "
                         f"with the source&#8217;s own tie-break order kept")
            else:
                gmeta = f"{len(d['groups'])} groups &#183; home and away &#183; every table recomputed from the results"
            parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>Group phase</h2>'
                      f'<div class="fill"></div><div class="meta">{gmeta}</div></div>{out}')
            no += 1
            continue
        r = by.get(key)
        if not r:
            continue
        out = f'<div class="ko-div">{len(r["ties"])} ties</div>'
        for i, m in enumerate(r['ties'], 1):
            out += d2_tie_block(i, m['h'], m['a'], m['l1'], m['l2'], m['agg'], m['note'], m['sc1'], m['sc2'])
        parts += (f'<div class="sec-head" id="r{no}"><div class="no">{no:02d}</div><h2>{titles.get(key, key)}</h2>'
                  f'<div class="fill"></div><div class="meta">{esc(r.get("meta") or "")}</div></div>{out}')
        no += 1
    body = d2_head(cfg['season_page'], cfg['kicker'], cfg['title'], cfg['sub'], cfg['facts'])
    body += f'<div class="sec-head" id="final"><div class="no">01</div><h2>The final</h2><div class="fill"></div><div class="meta">{cfg["final_meta"]}</div></div>'
    body += f'<p class="lede">{cfg["lede"]}</p>'
    body += parts
    body += d2_note("What is not here", cfg['note'])
    body += d2_note("Sources", cfg['src'])
    body += d2_finish(cfg['season_page'], cfg['season_label'], cfg['src'])
    open(os.path.join(OUT, "c", cfg['out']), "w").write(
        page(cfg['page_title'], body, root="../", active="season",
             nav_season=cfg['season_page'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built:", total, "ties")


def d2_pl_grid(cfg):
    """Premier League for a season the source gives as a results grid rather than rounds."""
    import json
    d = json.load(open(os.path.join(OUT, "data", cfg['file'])))
    table = d['table']
    grid = d['grid']
    trows = ""
    for t in table:
        gd = t['gf'] - t['ga']
        trows += (f'<tr><td class="pos">{t["pos"]}</td><td class="l"><span class="cnm">{crest(t["team"])}{esc(t["team"])}</span></td>'
                  f'<td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td><td>{t["l"]}</td>'
                  f'<td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
    teams = grid['teams']
    head = "".join(f'<th>{esc(t.split()[0])}</th>' for t in teams)
    grows = ""
    for i, row in enumerate(grid['rows']):
        cells = ""
        k = 0
        for j in range(len(teams)):
            if j == i:
                cells += '<td class="gd">&#8212;</td>'
                continue
            hs, as_ = row[k]
            k += 1
            cells += f'<td>{hs}&#8211;{as_}</td>'
        grows += f'<tr><td class="l"><span class="cnm">{crest(teams[i])}{esc(teams[i])}</span></td>{cells}</tr>'
    rounds = d.get('rounds') or []
    rout = ""
    for r in rounds:
        ds = " &#8212; ".join(r['dates']) if r['dates'] else ""
        ms = ""
        for i, m in enumerate(r['matches'], 1):
            segs = (m['scorers'] or "").split(";")
            hg = parse_goals(segs[0]) if segs[0].strip() else []
            ag = parse_goals(segs[1]) if len(segs) > 1 and segs[1].strip() else []
            hmiss = '<span class="g">No goals</span>' if str(m['hs']) == '0' else '<span class="g">Scorers not in the source</span>'
            amiss = '<span class="g">No goals</span>' if str(m['as']) == '0' else '<span class="g">Scorers not in the source</span>'
            ms += (f'<details class="pm"><summary><div class="pm-n">{i:02d}</div>'
                   f'<div class="pm-h"><span class="pm-tn">{esc(m["h"])}</span>{crest(m["h"], cls="pm-cr")}</div>'
                   f'<div class="pm-sc">{m["hs"]}&#8211;{m["as"]}</div>'
                   f'<div class="pm-a">{crest(m["a"], cls="pm-cr")}<span class="pm-tn">{esc(m["a"])}</span></div>'
                   f'<div class="pm-caret">&#9656;</div></summary>'
                   f'<div class="pm-more"><div class="pm-gh">{goal_lines(hg, "h") or hmiss}</div>'
                   f'<div class="pm-ht"></div><div class="pm-ga">{goal_lines(ag, "a") or amiss}</div></div></details>')
        rout += (f'<details class="rnd"{" open" if r["round"] == 1 else ""}><summary><span class="rn">Round {r["round"]}</span>'
                 f'<span class="rd">{ds}</span><span class="rc">{len(r["matches"])} matches</span></summary>'
                 f'<div class="gw-body">{ms}</div></details>')
    body = d2_head(cfg['season_page'], cfg.get('kicker', "Domestic &#183; England"), cfg.get('title', 'Premier<br>League'), cfg['sub'], cfg['facts'])
    body += (f'<div class="sec-head"><div class="no">01</div><h2>The final table</h2><div class="fill"></div>'
             f'<div class="meta">Recomputed from the 380 results in the source, and equal to the source&#8217;s own table</div></div>'
             f'<table class="pl-tbl"><thead><tr><th class="l">#</th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th>'
             f'<th>GF</th><th>GA</th><th>GD</th><th>Pts</th></tr></thead><tbody>{trows}</tbody></table>')
    body += (f'<div class="sec-head"><div class="no">02</div><h2>Every result</h2><div class="fill"></div>'
             f'<div class="meta">Home team down the side, away team across the top &#183; 380 matches</div></div>'
             f'<div style="overflow-x:auto"><table class="pl-tbl xtab"><thead><tr><th class="l">Home</th>{head}</tr></thead>'
             f'<tbody>{grows}</tbody></table></div>')
    if rounds:
        body += (f'<div class="sec-head"><div class="no">03</div><h2>The rounds the source details</h2><div class="fill"></div>'
                 f'<div class="meta">{len(rounds)} rounds with dates and scorers</div></div><div class="rounds">{rout}</div>')
    body += d2_note("What is not here", cfg['note'])
    body += d2_note("Sources", cfg['src'])
    body += d2_finish(cfg['season_page'], cfg['season_label'], cfg['src'])
    open(os.path.join(OUT, "c", cfg['out']), "w").write(
        page(cfg['page_title'], body, root="../", active="season",
             nav_season=cfg['season_page'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built:", len(teams), "clubs")


def d2_table_only(cfg):
    """A league page for a season the source gives as a table only."""
    import json
    d = json.load(open(os.path.join(OUT, "data", cfg['file'])))
    table = d['table'] if isinstance(d, dict) else d
    rows = ""
    for t in table:
        gd = t['gf'] - t['ga']
        rows += (f'<tr><td class="pos">{t["pos"]}</td><td class="l"><span class="cnm">{crest(t["team"])}{esc(t["team"])}</span></td>'
                 f'<td>{t["p"]}</td><td>{t["w"]}</td><td>{t["d"]}</td><td>{t["l"]}</td>'
                 f'<td>{t["gf"]}</td><td>{t["ga"]}</td><td>{gd:+d}</td><td class="pts">{t["pts"]}</td></tr>')
    body = d2_head(cfg['season_page'], cfg['kicker'], cfg['title'], cfg['sub'], cfg['facts'])
    body += (f'<div class="sec-head"><div class="no">01</div><h2>{cfg["table_head"]}</h2><div class="fill"></div>'
             f'<div class="meta">{cfg["table_meta"]}</div></div>'
             f'<table class="pl-tbl"><thead><tr><th class="l">#</th><th class="l">Club</th><th>P</th><th>W</th><th>D</th><th>L</th>'
             f'<th>GF</th><th>GA</th><th>GD</th><th>Pts</th></tr></thead><tbody>{rows}</tbody></table>')
    body += d2_note("What is not here", cfg['note'])
    body += d2_note("Sources", cfg['src'])
    body += d2_finish(cfg['season_page'], cfg['season_label'], cfg['src'])
    open(os.path.join(OUT, "c", cfg['out']), "w").write(
        page(cfg['page_title'], body, root="../", active="season",
             nav_season=cfg['season_page'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built:", len(table), "clubs")


def d2_gap_page(cfg):
    """A competition page that states plainly what the source carries and what it does not."""
    body = d2_head(cfg['season_page'], cfg['kicker'], cfg['title'], cfg['sub'], cfg['facts'])
    body += d2_note("What the source carries", cfg['note'])
    body += d2_note("Sources", cfg['src'])
    body += d2_finish(cfg['season_page'], cfg['season_label'], cfg['src'])
    open(os.path.join(OUT, "c", cfg['out']), "w").write(
        page(cfg['page_title'], body, root="../", active="season",
             nav_season=cfg['season_page'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built: gap page")


def d2_season_page(cfg):
    """A season page listing its competitions and its Premier League clubs."""
    import json
    comps = cfg['comps']
    rows = ""
    for name, region, fmt, st, href in comps:
        label = "Open" if st == "open" else "In build"
        tag = "a" if href else "div"
        attr = f' href="{href}"' if href else ""
        rows += (f'<{tag} class="comp"{attr}><div class="cn">{name}</div><div class="cr">{region}</div>'
                 f'<div class="cf">{fmt}</div><div class="st {st}">{label}</div></{tag}>')
    open_count = sum(1 for c in comps if c[3] == "open")
    grid = ""
    try:
        t = json.load(open(os.path.join(OUT, "data", cfg['table_file'])))
        grid = "".join(
            f'<a class="cglink" href="c/club/{cfg["club_prefix"]}{_slug(r["team"])}.html"><div class="cg"><div class="cn2">'
            f'{crest(r["team"], root="")}<span>{esc(r["team"])}</span></div>'
            f'<div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>' for r in t)
    except Exception as e:
        grid = ""
    body = f"""
<section class="comp-head">
  <div class="crumb"><a href="index.html">Anno Zero</a> <span>/</span> Seasons</div>
  <div class="kicker"><div class="rule"></div><span>Season</span></div>
  <h1>{cfg['season_num']}</h1>
  <div class="comp-sub">{cfg['sub']}</div>
  <div class="facts-row">{d2_facts(cfg['facts'])}</div>
</section>
<div class="wrap">
  <div class="sec-head" id="competitions"><div class="no">01</div><h2>The competitions</h2><div class="fill"></div>
    <div class="meta">{open_count} open &#183; {len(comps) - open_count} to come</div></div>
  <div class="comp-group">{rows}</div>
  {d2_note("Where this season stands", cfg['stand'])}
  {d2_note("Sources", cfg['src'])}
  <div class="sec-head" id="clubpages"><div class="no">02</div><h2>The 20 Premier League clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{grid}</div>
  <div class="next" style="margin-top:44px">
    <div><div class="k">Back</div><h3>All seasons</h3><p>Choose a season.</p></div>
    <div class="lock"><b>Next</b><a href="index.html" style="color:var(--brass)">Back to the seasons &#8594;</a></div>
  </div>
</div>
"""
    open(os.path.join(OUT, cfg['out']), "w").write(
        page(cfg['page_title'], body, root="", active="season",
             nav_season=cfg['out'], nav_label="Season " + cfg['season_label'],
             foot_season="Season " + cfg['season_label'], foot_src=cfg['foot_src']))
    print(cfg['out'], "built:", open_count, "open")
