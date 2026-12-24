import re

b = open('build.py').read()
start = b.index('def build_uefa_2005():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_uefa_2005():', 'def build_uefa_2006():')
new = new.replace('"""UEFA Cup 2004/05 - CSKA Moskva beat Sporting in Lisbon, the first Russian winner."""',
                  '"""UEFA Cup 2005/06 - Sevilla beat Middlesbrough in Eindhoven."""')
new = new.replace('uefa2005.json', 'uefa2006.json')
new = new.replace('uefa 2005 built:', 'uefa 2006 built:')
new = new.replace('season-2004-05.html', 'season-2005-06.html')
new = new.replace('uefa-cup-2004-05.html', 'uefa-cup-2005-06.html')
new = new.replace('2004/05', '2005/06')
new = new.replace('SRC_2004', 'SRC_2005')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Philipsstadion, Eindhoven &#183; 10 May 2006</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Middlesbrough</span>{crest("Middlesbrough", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">0&#8211;4</div>',
    '        <div class="fc-t">{crest("Sevilla", root="../", cls="fc-cr")}<span>Sevilla</span></div>',
    '      </div>',
    '      <div class="fc-sub">Sevilla&#8217;s first European trophy &#183; Middlesbrough&#8217;s first European final</div>',
    '      <div class="fc-goals"><span></span><span>Luis Fabiano 27&#8242;, Maresca 78&#8242;, 84&#8242;, Kanout&#233; 89&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Philipsstadion, Eindhoven &#183; 10 May", "Middlesbrough", "Sevilla FC", 0, 4, "", "", *es_scorers("Luis Fabiano 27, Maresca 78, 84, Kanoute 89", 0, 4))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('facts = [("Winner", "CSKA Moskva"), ("Final", "3&#8211;1 v Sporting CP"),\n             ("Venue", "Est&#225;dio Jos&#233; Alvalade, Lisboa"), ("Date", "18 May 2005"),',
                  'facts = [("Winner", "Sevilla"), ("Final", "4&#8211;0 v Middlesbrough"),\n             ("Venue", "Philipsstadion, Eindhoven"), ("Date", "10 May 2006"),')

lede = ('  <p class="lede" style="margin-top:26px">Sevilla won the 2006 UEFA Cup 4&#8211;0 against Middlesbrough in '
        'Eindhoven, Luis Fabiano scoring before half time and Enzo Maresca adding two more late on. It was '
        'Sevilla&#8217;s first European trophy and the start of a run that took them to two more UEFA Cups in the '
        'next two seasons. Middlesbrough had come from behind in both the quarter-final and the semi-final to reach '
        'their first European final.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('July 2004 &#8212; 18 May 2005', 'July 2005 &#8212; 10 May 2006')
new = new.replace('no verified footage of the 2005 final', 'no verified footage of the 2006 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_uefa_2006()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_uefa_2005();', 'build_uefa_2005(); build_uefa_2006();', 1)
b = b.replace('  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),',
              '  ("UEFA Cup", "Europe", "126 ties &#183; group phase &#183; final in Eindhoven", "open", "c/uefa-cup-2005-06.html"),', 1)
open('build.py', 'w').write(b)
print('uefa 2006 added')
