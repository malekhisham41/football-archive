p = '/workspace/site/scripts/d2pages.py'
s = open(p).read()
assert 'def d2_caf' not in s
add = '''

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

'''
s = s.replace('\ndef d2_pl_grid(cfg):', add + '\ndef d2_pl_grid(cfg):', 1)
open(p, 'w').write(s)
print('d2_caf added')
