p = '/workspace/site/build.py'
s = open(p).read()

old_load = """    _t = _j.load(open(os.path.join(OUT, "data", "pl2003_table.json")))
    CLUBGRID_2004 = "".join("""
new_load = """    _t = _j.load(open(os.path.join(OUT, "data", "pl2003_table.json")))
    _e = _j.load(open(os.path.join(OUT, "data", "es2003-04.json")))["table"]
    _g = _j.load(open(os.path.join(OUT, "data", "eg2003-04.json")))["table"]
    CLUBGRID_EG_2004 = "".join(
        f'<a class="cglink" href="c/club/eg2003-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _g)
    CLUBGRID_ES_2004 = "".join(
        f'<a class="cglink" href="c/club/es2003-{_slug(r["team"])}.html"><div class="cg"><div class="cn2">{crest(r["team"], root="")}'
        f'<span>{r["team"]}</span></div><div class="g">Finished {r["pos"]}<b>{r["pts"]} pts</b></div></div></a>'
        for r in _e)
    CLUBGRID_2004 = "".join("""
if 'CLUBGRID_ES_2004' not in s:
    s = s.replace(old_load, new_load, 1)

old_grid = """  <div class="clubgrid">{CLUBGRID_2004}</div>
  <div class="next" style="margin-top:44px">"""
new_grid = """  <div class="clubgrid">{CLUBGRID_2004}</div>
  <div class="sec-head" id="clubpages-es"><div class="no">03</div><h2>The 20 La Liga clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_ES_2004}</div>
  <div class="sec-head" id="clubpages-eg"><div class="no">04</div><h2>The 14 Egyptian clubs</h2><div class="fill"></div>
    <div class="meta">A page each, from this season's results</div></div>
  <div class="clubgrid">{CLUBGRID_EG_2004}</div>
  <div class="next" style="margin-top:44px">"""
if 'CLUBGRID_EG_2004}</div>' not in s:
    s = s.replace(old_grid, new_grid, 1)

open(p, 'w').write(s)
print('ok')
