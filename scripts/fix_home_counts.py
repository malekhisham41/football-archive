p = '/workspace/site/build.py'
src = open(p).read()

# 1. open the 2008/09 season on the homepage
old = 'OPEN = {2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007}'
new = 'OPEN = {2000, 2001, 2002, 2003, 2004, 2005, 2006, 2007, 2008}'
assert old in src
src = src.replace(old, new, 1)

# 2. the hero note and the selector counter were hardcoded to five seasons; derive them
old = ('        <div class="hero-note" id="selNote"><b>Five seasons are open.</b><a href="season-2001-02.html" '
       'style="color:var(--brass);margin-left:6px">2001/02 &#8594;</a><a href="season-2002-03.html" '
       'style="color:var(--brass);margin-left:10px">2002/03 &#8594;</a><a href="season-2003-04.html" '
       'style="color:var(--brass);margin-left:10px">2003/04 &#8594;</a><a href="season-2004-05.html" '
       'style="color:var(--brass);margin-left:10px">2004/05 &#8594;</a><br>The rest open when their research is done.</div>')
new = '        <div class="hero-note" id="selNote"><b>{len(OPEN)} seasons are open.</b>{open_links}<br>The rest open when their research is done.</div>'
assert old in src
src = src.replace(old, new, 1)

old = 'def hero_home():\n    years = ""'
new = ('def hero_home():\n'
       '    late = sorted(y for y in OPEN if y != 2000)[-3:]\n'
       '    open_links = "".join(\n'
       '        f\'<a href="season-{y}-{(y+1)%100:02d}.html" style="color:var(--brass);margin-left:10px">\'\n'
       '        f\'{y}/{(y+1)%100:02d} &#8594;</a>\' for y in late)\n'
       '    years = ""')
assert old in src
src = src.replace(old, new, 1)

old = '  <div class="sel-note"><b>27 seasons</b><br>2 open<br>25 in research</div>'
new = ('  <div class="sel-note"><b>{len(SEASONS)} seasons</b><br>{len(OPEN)} open<br>'
       '{len(SEASONS)-len(OPEN)} in research</div>')
assert old in src
src = src.replace(old, new, 1)

open(p, 'w').write(src)
print('homepage patched')
