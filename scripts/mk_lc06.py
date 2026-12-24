import json, re

# tidy the final's scorer string (drop the lineup block) and record the venue gap
p = 'data/leagcup2006.json'
d = json.load(open(p))
for r in d:
    if r['name'] == 'Final':
        m = r['matches'][0]
        m['sc'] = 'Rooney 33, 61, Saha 55, Ronaldo 59'
        m['date'] = 'Feb 26'
json.dump(d, open(p, 'w'), ensure_ascii=False, indent=1)
print('final tidied')

b = open('build.py').read()
start = b.index('def build_league_cup_2005():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_league_cup_2005():', 'def build_league_cup_2006():')
new = new.replace('"""League Cup 2004/05 - Chelsea beat Liverpool after extra time in Cardiff."""',
                  '"""League Cup 2005/06 - Manchester United beat Wigan 4-0."""')
new = new.replace('leagcup2005.json', 'leagcup2006.json')
new = new.replace('league cup 2005 built:', 'league cup 2006 built:')
new = new.replace('season-2004-05.html', 'season-2005-06.html')
new = new.replace('league-cup-2004-05.html', 'league-cup-2005-06.html')
new = new.replace('2004/05', '2005/06')
new = new.replace('SRC_2004', 'SRC_2005')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; 26 February 2006 &#183; att. 66,866</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Manchester United</span>{crest("Manchester United", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">4&#8211;0</div>',
    '        <div class="fc-t">{crest("Wigan Athletic", root="../", cls="fc-cr")}<span>Wigan Athletic</span></div>',
    '      </div>',
    '      <div class="fc-sub">Wayne Rooney scored twice &#183; United&#8217;s second League Cup in three seasons</div>',
    '      <div class="fc-goals"><span>Rooney 33&#8242;, 61&#8242;, Saha 55&#8242;, Ronaldo 59&#8242;</span><span></span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "26 Feb &#183; att. 66,866", "Manchester United", "Wigan Athletic", 4, 0, "", "", *es_scorers("Rooney 33, 61, Saha 55, Ronaldo 59", 4, 0))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = new.replace('facts = [("Winner", "Chelsea"), ("Final", "3&#8211;2 v Liverpool, after extra time"),\n             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "27 February 2005"),',
                  'facts = [("Winner", "Manchester United"), ("Final", "4&#8211;0 v Wigan Athletic"),\n             ("Attendance", "66,866"), ("Final date", "26 February 2006"),')

lede = ('  <p class="lede" style="margin-top:26px">Manchester United won the 2006 League Cup 4&#8211;0 against Wigan '
        'Athletic, Wayne Rooney scoring either side of a Louis Saha goal and Cristiano Ronaldo adding the fourth. '
        'Wigan, in their first top-flight season, had beaten Arsenal over two legs in the semi-final. The source for '
        'this page gives the date, the attendance and the scorers but not the venue, so none is stated here.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)
new = new.replace('August 2004 &#8212; 27 February 2005', 'August 2005 &#8212; 26 February 2006')
new = new.replace('Millennium Stadium, Cardiff &#183; 27 February 2005', '26 February 2006')

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_league_cup_2006()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_league_cup_2005();', 'build_league_cup_2005(); build_league_cup_2006();', 1)
b = b.replace('  ("League Cup", "England", "Not built yet", "mapped", ""),',
              '  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2005-06.html"),', 1)
open('build.py', 'w').write(b)
print('league cup 2006 added')
