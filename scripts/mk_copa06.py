import re

b = open('build.py').read()
start = b.index('def build_copa_2005():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_copa_2005():', 'def build_copa_2006():')
new = new.replace('"""Copa del Rey 2004/05 - Betis beat Osasuna in extra time in Madrid."""',
                  '"""Copa del Rey 2005/06 - Espanyol beat Zaragoza in Madrid."""')
new = new.replace('copadelrey2005.json', 'copadelrey2006.json')
new = new.replace('copa 2005 built:', 'copa 2006 built:')
new = new.replace('season-2004-05.html', 'season-2005-06.html')
new = new.replace('copa-del-rey-2004-05.html', 'copa-del-rey-2005-06.html')
new = new.replace('2004/05', '2005/06')
new = new.replace('SRC_2004', 'SRC_2005')
new = new.replace('"Preliminary Round": "Preliminary round", "1/32 Finals": "Last 64",\n              "Round 3": "Last 32", "Round 4": "Last sixteen",',
                  '"Preliminary Round": "Preliminary round", "Round 1": "Round 1", "Round 2": "Round 2",\n              "Round 3": "Round 3", "Round 4": "Round 4",')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 12 April 2006 &#183; 78,500</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Espanyol</span>{crest("Espanyol", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">4&#8211;1</div>',
    '        <div class="fc-t">{crest("Real Zaragoza", root="../", cls="fc-cr")}<span>Real Zaragoza</span></div>',
    '      </div>',
    '      <div class="fc-sub">Espanyol&#8217;s fourth Copa del Rey, and their first since 2000</div>',
    '      <div class="fc-goals"><span>Tamudo 2&#8242;, Luis Garc&#237;a 33&#8242;, 86&#8242;, Coro 71&#8242;</span><span>Ewerthon 28&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Bernab&#233;u, Madrid &#183; 12 Apr &#183; att. 78,500", "Espanyol", "Real Zaragoza", 4, 1, "", "", *es_scorers("Tamudo 2, Luis Garcia 33, 86, Coro 71; Ewerthon 28", 4, 1))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('facts = [("Winner", "Real Betis"), ("Final", "2&#8211;1 v Osasuna, after extra time"),\n             ("Final venue", "Estadio Vicente Calder&#243;n, Madrid"), ("Final date", "11 June 2005"),',
                  'facts = [("Winner", "Espanyol"), ("Final", "4&#8211;1 v Real Zaragoza"),\n             ("Final venue", "Estadio Santiago Bernab&#233;u, Madrid"), ("Final date", "12 April 2006"),')

lede = ('  <p class="lede" style="margin-top:26px">Espanyol won the 2006 Copa del Rey 4&#8211;1 against Real Zaragoza '
        'at the Bernab&#233;u, Ra&#250;l Tamudo scoring after two minutes and Luis Garc&#237;a twice. It was '
        'Espanyol&#8217;s fourth Copa. The final was played in Madrid, at Real Madrid&#8217;s ground, rather than at '
        'a neutral venue chosen in advance.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('September 2004 &#8212; 11 June 2005', 'August 2005 &#8212; 12 April 2006')
new = new.replace('no verified footage of the 2005 final', 'no verified footage of the 2006 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_copa_2006()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_copa_2005();', 'build_copa_2005(); build_copa_2006();', 1)
b = b.replace('  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),',
              '  ("Copa del Rey", "Spain", "79 ties &#183; preliminary round to the final", "open", "c/copa-del-rey-2005-06.html"),', 1)
open('build.py', 'w').write(b)
print('copa 2006 added')
