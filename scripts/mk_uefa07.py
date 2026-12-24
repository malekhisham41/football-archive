import re

b = open('build.py').read()
start = b.index('def build_uefa_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_uefa_2006():', 'def build_uefa_2007():')
new = new.replace('"""UEFA Cup 2005/06 - Sevilla beat Middlesbrough in Eindhoven."""',
                  '"""UEFA Cup 2006/07 - Sevilla beat Espanyol on penalties in Glasgow."""')
new = new.replace('uefa2006.json', 'uefa2007.json')
new = new.replace('uefa 2006 built:', 'uefa 2007 built:')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('uefa-cup-2005-06.html', 'uefa-cup-2006-07.html')
new = new.replace('2005/06', '2006/07')
new = new.replace('SRC_2005', 'SRC_2006')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Hampden Park, Glasgow &#183; 16 May 2007</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Sevilla</span>{crest("Sevilla", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">2&#8211;2</div>',
    '        <div class="fc-t">{crest("Espanyol", root="../", cls="fc-cr")}<span>Espanyol</span></div>',
    '      </div>',
    '      <div class="fc-sub">2&#8211;2 after extra time &#183; Sevilla won 3&#8211;1 on penalties &#183; their second UEFA Cup in a row</div>',
    '      <div class="fc-goals"><span>Adriano 18&#8242;, Kanout&#233; 105&#8242;</span><span>Riera 28&#8242;, J&#244;natas 115&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Hampden Park, Glasgow &#183; 16 May", "Sevilla FC", "RCD Espanyol", 2, 2, "", "", *es_scorers("Adriano 18, Kanoute 105; Riera 28, Jonatas 115", 2, 2))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('facts = [("Winner", "Sevilla"), ("Final", "4&#8211;0 v Middlesbrough"),\n             ("Venue", "Philipsstadion, Eindhoven"), ("Date", "10 May 2006"),',
                  'facts = [("Winner", "Sevilla"), ("Final", "2&#8211;2, 3&#8211;1 on pens v Espanyol"),\n             ("Venue", "Hampden Park, Glasgow"), ("Date", "16 May 2007"),')

lede = ('  <p class="lede" style="margin-top:26px">Sevilla won their second UEFA Cup in a row, beating Espanyol '
        '2&#8211;2 and then 3&#8211;1 on penalties at Hampden Park in Glasgow. Adriano scored early and Fr&#233;d&#233;ric '
        'Kanout&#233; restored the lead in extra time before J&#244;natas equalised again; Antonio Puerta saved '
        'Sevilla in the shoot-out.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('July 2005 &#8212; 10 May 2006', 'July 2006 &#8212; 16 May 2007')
new = new.replace('no verified footage of the 2006 final', 'no verified footage of the 2007 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_uefa_2007()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_uefa_2006();', 'build_uefa_2006(); build_uefa_2007();', 1)
b = b.replace('  ("UEFA Cup", "Europe", "Not built yet", "mapped", ""),',
              '  ("UEFA Cup", "Europe", "126 ties &#183; group phase &#183; final in Glasgow", "open", "c/uefa-cup-2006-07.html"),', 1)
open('build.py', 'w').write(b)
print('uefa 2007 added')
