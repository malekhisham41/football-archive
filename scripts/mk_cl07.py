import re

b = open('build.py').read()
start = b.index('def build_cl_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_cl_2006():', 'def build_cl_2007():')
new = new.replace('"""UEFA Champions League 2005/06 - Barcelona beat ten-man Arsenal in Paris."""',
                  '"""UEFA Champions League 2006/07 - Milan beat Liverpool in Athens."""')
new = new.replace('cl2006.json', 'cl2007.json')
new = new.replace('club/cl2005-', 'club/cl2006-')
new = new.replace('cl 2006 built:', 'cl 2007 built:')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('champions-league-2005-06.html', 'champions-league-2006-07.html')
new = new.replace('2005/06', '2006/07')
new = new.replace('SRC_2005', 'SRC_2006')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Olympic Stadium, Athens &#183; 23 May 2007</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Milan</span>{crest("Milan AC", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">2&#8211;1</div>',
    '        <div class="fc-t">{crest("Liverpool", root="../", cls="fc-cr")}<span>Liverpool</span></div>',
    '      </div>',
    '      <div class="fc-sub">Filippo Inzaghi twice &#183; Milan&#8217;s seventh European Cup, two years after Istanbul</div>',
    '      <div class="fc-goals"><span>Inzaghi 45&#8242;, 82&#8242;</span><span>Kuyt 89&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Olympic Stadium, Athens &#183; 23 May", "Milan AC", "Liverpool", 2, 1, "", "", *es_scorers("Inzaghi 45, 82; Kuyt 89", 2, 1))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('("Opened", "13 September 2005"), ("Final", "17 May 2006 &#183; Saint-Denis"),\n             ("Champions", "Barcelona")',
                  '("Opened", "12 September 2006"), ("Final", "23 May 2007 &#183; Athens"),\n             ("Champions", "Milan")')

lede = ('  <p class="lede" style="margin-top:26px">Milan won the 2007 Champions League 2&#8211;1 against Liverpool in '
        'Athens, Filippo Inzaghi scoring in first-half stoppage time and again on 82 minutes before Dirk Kuyt pulled '
        'one back. It was Milan&#8217;s seventh European Cup and a rematch of the 2005 final in Istanbul, which '
        'Liverpool had won on penalties.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('no verified footage of the 2006 final', 'no verified footage of the 2007 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
call = ('build_cl_2007(); build_cl_club_pages_2002("cl2007.json", "cl2006-", "2006/07", '
        '"champions-league-2006-07.html", SRC_2006); ')
anchor = 'build_season_2007(); '
assert anchor in b
if 'build_cl_2007()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace(anchor, anchor + call, 1)
b = b.replace('  ("Champions League", "Europe", "Not built yet", "mapped", ""),',
              '  ("Champions League", "Europe", "32 clubs &#183; eight groups &#183; final in Athens", "open", "c/champions-league-2006-07.html"),', 1)
open('build.py', 'w').write(b)
print('cl 2007 added')
