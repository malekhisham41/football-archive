import json, re

# 1. clean the parsed data
p = 'data/facup2005.json'
d = json.load(open(p))
for r in d:
    for m in r['matches']:
        if r['name'] == 'Semi-finals':
            m['note'] = 'both at Millennium Stadium, Cardiff'
        if r['name'] == 'Final':
            m['date'] = 'Sat 21 May'
            m['note'] = 'at Millennium Stadium, Cardiff; after extra time, Arsenal won 5-4 on penalties'
            m['att'] = '71,876'
            m['sc'] = ''
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('data cleaned')

b = open('build.py').read()
start = b.index('def build_fa_cup_2004():')
end = b.index('def build_cl_2002():')
fn = b[start:end]

new = fn.replace('def build_fa_cup_2004():', 'def build_fa_cup_2005():')
new = new.replace('"""FA Cup 2003/04 - Manchester United beat Millwall in Cardiff."""',
                  '"""FA Cup 2004/05 - Arsenal beat Manchester United on penalties in Cardiff."""')
new = new.replace('facup2004.json', 'facup2005.json')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 21 May 2005 &#183; 71,876</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">0&#8211;0</div>',
    '        <div class="fc-t">{crest("Manchester United", root="../", cls="fc-cr")}<span>Manchester United</span></div>',
    '      </div>',
    '      <div class="fc-sub">Goalless after extra time &#183; Arsenal won 5&#8211;4 on penalties &#183; their tenth FA Cup</div>',
    '      <div class="fc-goals"><span>No goals in 120 minutes; Patrick Vieira scored the winning penalty</span><span></span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Millennium Stadium, Cardiff &#183; 21 May &#183; att. 71,876", "Arsenal", "Manchester United", 0, 0, "", "", "", "")}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)

new = new.replace('("Winner", "Manchester United"), ("Final", "3&#8211;0 v Millwall"), ("Final date", "22 May 2004"),',
                  '("Winner", "Arsenal"), ("Final", "0&#8211;0, 5&#8211;4 on pens v Manchester United"), ("Final date", "21 May 2005"),')
new = new.replace('season-2003-04.html', 'season-2004-05.html')
new = new.replace('fa-cup-2003-04.html', 'fa-cup-2004-05.html')
new = new.replace('November 2003 — 22 May 2004', 'November 2004 &#8212; 21 May 2005')
new = new.replace('2003/04', '2004/05')
new = new.replace('SRC_2002', 'SRC_2004')
new = new.replace('fa cup 2004 built:', 'fa cup 2005 built:')
new = new.replace('no verified footage of the 2004 final', 'no verified footage of the 2005 final')

lede = ('  <p class="lede" style="margin-top:26px">Arsenal won the 2005 FA Cup on penalties after a '
        'goalless 120 minutes against Manchester United in Cardiff, Patrick Vieira converting the decisive '
        'kick in the shoot-out. It was Arsenal&#8217;s tenth FA Cup and the last final played at the '
        'Millennium Stadium before the new Wembley opened. United, who had beaten Newcastle 4&#8211;1 in the '
        'semi-final, finished with ten men after Jose Antonio Reyes was sent off in extra time.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)

b = b[:start] + new + b[end:]
b = b.replace('build_fa_cup_2004(); build_cl_2004()', 'build_fa_cup_2004(); build_fa_cup_2005(); build_cl_2004()')
open('build.py', 'w').write(b)
print('builder added')
