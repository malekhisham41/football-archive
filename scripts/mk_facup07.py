import json, re

p = 'data/facup2007.json'
d = json.load(open(p))
out = []
for r in d:
    if r['name'] == 'Final Replay':
        continue
    if r['name'] == 'Final':
        m = r['matches'][0]
        m['date'] = 'Sat 19 May'
        m['note'] = 'at Wembley; after extra time'
        m['sc'] = ''
    out.append(r)
json.dump(out, open(p, 'w'), ensure_ascii=False, indent=1)
print('cleaned', sum(len(r['matches']) for r in out))

b = open('build.py').read()
start = b.index('def build_fa_cup_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_fa_cup_2006():', 'def build_fa_cup_2007():')
new = new.replace('"""FA Cup 2005/06 - Liverpool beat West Ham on penalties in Cardiff."""',
                  '"""FA Cup 2006/07 - Chelsea beat Manchester United at Wembley."""')
new = new.replace('facup2006.json', 'facup2007.json')
new = new.replace('fa cup 2006 built:', 'fa cup 2007 built:')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('fa-cup-2005-06.html', 'fa-cup-2006-07.html')
new = new.replace('2005/06', '2006/07')
new = new.replace('SRC_2005', 'SRC_2006')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Wembley &#183; 19 May 2007</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">0&#8211;1</div>',
    '        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>',
    '      </div>',
    '      <div class="fc-sub">After extra time &#183; the first final at the rebuilt Wembley</div>',
    '      <div class="fc-goals"><span></span><span>Didier Drogba 116&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Wembley &#183; 19 May", "Manchester United", "Chelsea", 0, 1, "", "", "", "")}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('("Winner", "Liverpool"), ("Final", "3&#8211;3, 3&#8211;1 on pens v West Ham United"), ("Final date", "13 May 2006"),',
                  '("Winner", "Chelsea"), ("Final", "1&#8211;0 v Manchester United, after extra time"), ("Final date", "19 May 2007"),')

lede = ('  <p class="lede" style="margin-top:26px">Chelsea won the 2007 FA Cup 1&#8211;0 against Manchester United '
        'at Wembley, Didier Drogba scoring in the 116th minute of extra time. It was the first final at the rebuilt '
        'Wembley and Chelsea&#8217;s fourth FA Cup.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('no verified footage of the 2006 final', 'no verified footage of the 2007 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_fa_cup_2007()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_fa_cup_2006();', 'build_fa_cup_2006(); build_fa_cup_2007();', 1)
b = b.replace('  ("FA Cup", "England", "Not built yet", "mapped", ""),',
              '  ("FA Cup", "England", "156 matches &#183; first round to the final", "open", "c/fa-cup-2006-07.html"),', 1)
open('build.py', 'w').write(b)
print('fa cup 2007 added')
