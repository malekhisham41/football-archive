import re

b = open('build.py').read()
start = b.index('def build_cl_2005():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_cl_2005():', 'def build_cl_2006():')
new = new.replace('"""UEFA Champions League 2004/05 - Liverpool in Istanbul."""',
                  '"""UEFA Champions League 2005/06 - Barcelona beat ten-man Arsenal in Paris."""')
new = new.replace('cl2005.json', 'cl2006.json')
new = new.replace('club/cl2004-', 'club/cl2005-')
new = new.replace('print("cl 2005 built:', 'print("cl 2006 built:')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Stade de France, Saint-Denis &#183; 17 May 2006 &#183; 79,610</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Barcelona</span>{crest("FC Barcelona", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">2&#8211;1</div>',
    '        <div class="fc-t">{crest("Arsenal", root="../", cls="fc-cr")}<span>Arsenal</span></div>',
    '      </div>',
    '      <div class="fc-sub">Arsenal led with ten men after Jens Lehmann was sent off on 18 minutes</div>',
    '      <div class="fc-goals"><span>Eto&#8217;o 76&#8242;, Belletti 81&#8242;</span><span>Campbell 37&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Stade de France, Saint-Denis &#183; 17 May", "FC Barcelona", "Arsenal", 2, 1, "", "", *es_scorers("Etoo 76, Belletti 81; Campbell 37", 2, 1))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)

new = new.replace('("Opened", "14 September 2004"), ("Final", "25 May 2005 &#183; Istanbul"),\n             ("Champions", "Liverpool")',
                  '("Opened", "13 September 2005"), ("Final", "17 May 2006 &#183; Saint-Denis"),\n             ("Champions", "Barcelona")')
new = new.replace('season-2004-05.html', 'season-2005-06.html')
new = new.replace('champions-league-2004-05.html', 'champions-league-2005-06.html')
new = new.replace('2004/05', '2005/06')
new = new.replace('SRC_2004', 'SRC_2005')

b = b[:nxt] + '\n' + new + b[nxt + 1:]

calls = ('build_cl_2006(); build_cl_club_pages_2002("cl2006.json", "cl2005-", "2005/06", '
         '"champions-league-2005-06.html", SRC_2005); ')
anchor = 'build_season_2006(); '
assert anchor in b
if 'build_cl_2006()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace(anchor, anchor + calls, 1)
b = b.replace('  ("Champions League", "Europe", "Not built yet", "mapped", ""),',
              '  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Paris", "open", "c/champions-league-2005-06.html"),', 1)
open('build.py', 'w').write(b)
print('cl 2006 added')
