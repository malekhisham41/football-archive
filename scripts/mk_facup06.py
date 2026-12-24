import json, re

# clean the final entry
p = 'data/facup2006.json'
d = json.load(open(p))
for r in d:
    if r['name'] == 'Final':
        m = r['matches'][0]
        m['date'] = 'Sat 13 May'
        m['note'] = 'at Millennium Stadium, Cardiff; after extra time, Liverpool won 3-1 on penalties'
        m['sc'] = ''
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('final cleaned')

b = open('build.py').read()
start = b.index('def build_fa_cup_2005():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_fa_cup_2005():', 'def build_fa_cup_2006():')
new = new.replace('"""FA Cup 2004/05 - Arsenal beat Manchester United on penalties in Cardiff."""',
                  '"""FA Cup 2005/06 - Liverpool beat West Ham on penalties in Cardiff."""')
new = new.replace('facup2005.json', 'facup2006.json')
new = new.replace('fa cup 2005 built:', 'fa cup 2006 built:')
new = new.replace('season-2004-05.html', 'season-2005-06.html')
new = new.replace('fa-cup-2004-05.html', 'fa-cup-2005-06.html')
new = new.replace('2004/05', '2005/06')
new = new.replace('SRC_2004', 'SRC_2005')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 13 May 2006</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Liverpool</span>{crest("Liverpool", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">3&#8211;3</div>',
    '        <div class="fc-t">{crest("West Ham United", root="../", cls="fc-cr")}<span>West Ham United</span></div>',
    '      </div>',
    '      <div class="fc-sub">3&#8211;3 after extra time &#183; Liverpool won 3&#8211;1 on penalties</div>',
    '      <div class="fc-goals"><span>The source prints no scorer list for this final</span><span></span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Millennium Stadium, Cardiff &#183; 13 May", "Liverpool", "West Ham United", 3, 3, "", "", "", "")}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('("Winner", "Arsenal"), ("Final", "0&#8211;0, 5&#8211;4 on pens v Manchester United"), ("Final date", "21 May 2005"),',
                  '("Winner", "Liverpool"), ("Final", "3&#8211;3, 3&#8211;1 on pens v West Ham United"), ("Final date", "13 May 2006"),')

lede = ('  <p class="lede" style="margin-top:26px">Liverpool won the 2006 FA Cup in Cardiff on penalties after a '
        '3&#8211;3 draw with West Ham United that went to extra time, taking the shoot-out 3&#8211;1. It was the '
        'last final played at the Millennium Stadium. The source for this page prints the score, the extra time and '
        'the shoot-out but no scorer list, so none is shown here rather than a guessed one.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('no verified footage of the 2005 final', 'no verified footage of the 2006 final')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_fa_cup_2006()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_fa_cup_2005();', 'build_fa_cup_2005(); build_fa_cup_2006();', 1)
b = b.replace('  ("FA Cup", "England", "Not built yet", "mapped", ""),',
              '  ("FA Cup", "England", "151 matches &#183; first round to the final", "open", "c/fa-cup-2005-06.html"),', 1)
open('build.py', 'w').write(b)
print('fa cup 2006 added')
