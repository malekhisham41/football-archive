import re

b = open('build.py').read()
start = b.index('def build_copa_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_copa_2006():', 'def build_copa_2007():')
new = new.replace('"""Copa del Rey 2005/06 - Espanyol beat Zaragoza in Madrid."""',
                  '"""Copa del Rey 2006/07 - Sevilla beat Getafe in Madrid."""')
new = new.replace('copadelrey2006.json', 'copadelrey2007.json')
new = new.replace('copa 2006 built:', 'copa 2007 built:')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('copa-del-rey-2005-06.html', 'copa-del-rey-2006-07.html')
new = new.replace('2005/06', '2006/07')
new = new.replace('SRC_2005', 'SRC_2006')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Estadio Santiago Bernab&#233;u, Madrid &#183; 23 June 2007</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Sevilla</span>{crest("Sevilla", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">1&#8211;0</div>',
    '        <div class="fc-t">{crest("Getafe", root="../", cls="fc-cr")}<span>Getafe</span></div>',
    '      </div>',
    '      <div class="fc-sub">Fr&#233;d&#233;ric Kanout&#233; on 11 minutes &#183; Sevilla&#8217;s fourth Copa del Rey</div>',
    '      <div class="fc-goals"><span>Kanout&#233; 11&#8242;</span><span></span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Bernab&#233;u, Madrid &#183; 23 Jun", "Sevilla", "Getafe", 1, 0, "", "", *es_scorers("Kanoute 11", 1, 0))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('facts = [("Winner", "Espanyol"), ("Final", "4&#8211;1 v Real Zaragoza"),\n             ("Final venue", "Estadio Santiago Bernab&#233;u, Madrid"), ("Final date", "12 April 2006"),',
                  'facts = [("Winner", "Sevilla"), ("Final", "1&#8211;0 v Getafe"),\n             ("Final venue", "Estadio Santiago Bernab&#233;u, Madrid"), ("Final date", "23 June 2007"),')

lede = ('  <p class="lede" style="margin-top:26px">Sevilla won the 2007 Copa del Rey 1&#8211;0 against Getafe at the '
        'Bernab&#233;u, Fr&#233;d&#233;ric Kanout&#233; scoring on 11 minutes. It was Sevilla&#8217;s fourth Copa and '
        'came in the same season they retained the UEFA Cup.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('August 2005 &#8212; 12 April 2006', 'August 2006 &#8212; 23 June 2007')
new = new.replace('no verified footage of the 2006 final', 'no verified footage of the 2007 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_copa_2007()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_copa_2006();', 'build_copa_2006(); build_copa_2007();', 1)
b = b.replace('  ("Copa del Rey", "Spain", "Not built yet", "mapped", ""),',
              '  ("Copa del Rey", "Spain", "82 ties &#183; first round to the final", "open", "c/copa-del-rey-2006-07.html"),', 1)
open('build.py', 'w').write(b)
print('copa 2007 added')
