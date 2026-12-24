import json, re

p = 'data/leagcup2007.json'
d = json.load(open(p))
for r in d:
    if r['name'] == 'Final':
        m = r['matches'][0]
        m['date'] = 'Feb 25'
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('tidied')

b = open('build.py').read()
start = b.index('def build_league_cup_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_league_cup_2006():', 'def build_league_cup_2007():')
new = new.replace('"""League Cup 2005/06 - Manchester United beat Wigan 4-0."""',
                  '"""League Cup 2006/07 - Chelsea beat Arsenal in Cardiff."""')
new = new.replace('leagcup2006.json', 'leagcup2007.json')
new = new.replace('league cup 2006 built:', 'league cup 2007 built:')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('league-cup-2005-06.html', 'league-cup-2006-07.html')
new = new.replace('2005/06', '2006/07')
new = new.replace('SRC_2005', 'SRC_2006')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 25 February 2007</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Arsenal</span>{crest("Arsenal", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">1&#8211;2</div>',
    '        <div class="fc-t">{crest("Chelsea", root="../", cls="fc-cr")}<span>Chelsea</span></div>',
    '      </div>',
    '      <div class="fc-sub">Didier Drogba twice after Theo Walcott had given Arsenal the lead</div>',
    '      <div class="fc-goals"><span>Walcott 12&#8242;</span><span>Drogba 20&#8242;, 84&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Millennium Stadium, Cardiff &#183; 25 Feb", "Arsenal", "Chelsea", 1, 2, "", "", *es_scorers("Walcott 12; Drogba 20, 84", 1, 2))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('facts = [("Winner", "Manchester United"), ("Final", "4&#8211;0 v Wigan Athletic"),\n             ("Attendance", "66,866"), ("Final date", "26 February 2006"),',
                  'facts = [("Winner", "Chelsea"), ("Final", "2&#8211;1 v Arsenal"),\n             ("Venue", "Millennium Stadium, Cardiff"), ("Final date", "25 February 2007"),')

lede = ('  <p class="lede" style="margin-top:26px">Chelsea won the 2007 League Cup 2&#8211;1 against Arsenal in '
        'Cardiff, Theo Walcott scoring early for Arsenal and Didier Drogba equalising and then winning it six '
        'minutes from time. Arsenal finished with ten men after Kolo Toure was sent off late on.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('August 2005 &#8212; 26 February 2006', 'August 2006 &#8212; 25 February 2007')
new = new.replace('26 February 2006', '25 February 2007')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_league_cup_2007()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_league_cup_2006();', 'build_league_cup_2006(); build_league_cup_2007();', 1)
b = b.replace('  ("League Cup", "England", "Not built yet", "mapped", ""),',
              '  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2006-07.html"),', 1)
open('build.py', 'w').write(b)
print('league cup 2007 added')
