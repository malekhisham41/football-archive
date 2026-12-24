import re

b = open('build.py').read()
start = b.index('def build_league_cup_2004():')
end = b.index('def build_copa_2002():')
fn = b[start:end]

new = fn.replace('def build_league_cup_2004():', 'def build_league_cup_2005():')
new = new.replace('"""League Cup 2003/04 - Middlesbrough\'s first major trophy."""',
                  '"""League Cup 2004/05 - Chelsea beat Liverpool after extra time in Cardiff."""')
new = new.replace('leagcup2004.json', 'leagcup2005.json')
new = new.replace('league cup 2004 built:', 'league cup 2005 built:')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; Millennium Stadium, Cardiff &#183; 27 February 2005 &#183; 78,000</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Chelsea</span>{crest("Chelsea", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">3&#8211;2</div>',
    '        <div class="fc-t">{crest("Liverpool", root="../", cls="fc-cr")}<span>Liverpool</span></div>',
    '      </div>',
    '      <div class="fc-sub">After extra time &#183; Jose Mourinho\'s first trophy in England</div>',
    '      <div class="fc-goals"><span>Gerrard 79&#8242; og, Drogba 107&#8242;, Kezman 112&#8242;</span><span>Riise 1&#8242;, Nunez 113&#8242;</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "Millennium Stadium, Cardiff &#183; 27 Feb &#183; att. 78,000", "Chelsea", "Liverpool", 3, 2, "", "", *es_scorers("Gerrard 79og, Drogba 107, Kezman 112; Riise 1, Nunez 113", 3, 2))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)

new = new.replace('facts = [("Winner", "Middlesbrough"), ("Final", "2&#8211;1 v Bolton Wanderers"),\n             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "29 February 2004"),',
                  'facts = [("Winner", "Chelsea"), ("Final", "3&#8211;2 v Liverpool, after extra time"),\n             ("Final venue", "Millennium Stadium, Cardiff"), ("Final date", "27 February 2005"),')

lede = ('  <p class="lede" style="margin-top:26px">Chelsea won the 2005 League Cup with three goals in extra '
        'time against Liverpool, after John Arne Riise had given Liverpool the lead inside the first minute and '
        'Steven Gerrard had turned a cross into his own net on 79. Didier Drogba and Mateja Kezman scored in the '
        'added period before Antonio Nunez pulled one back. It was Jose Mourinho&#8217;s first trophy in England '
        'and Chelsea&#8217;s first League Cup since 1998.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)

new = new.replace('August 2003 — 29 February 2004', 'August 2004 &#8212; 27 February 2005')
new = new.replace('29 February 2004', '27 February 2005')
new = new.replace('season-2003-04.html', 'season-2004-05.html')
new = new.replace('league-cup-2003-04.html', 'league-cup-2004-05.html')
new = new.replace('2003/04', '2004/05')
new = new.replace('SRC_2002', 'SRC_2004')
new = new.replace('Not carried: attendances (the source does not print one for this final), lineups, and video',
                  'Not carried: lineups, the card count, and video')
new = new.replace('and the final\'s attendance from the RSSSF archive', 'and the final\'s attendance from the RSSSF archive')

b = b[:start] + new + b[end:]
b = b.replace('build_league_cup_2004(); build_fa_cup_2004()', 'build_league_cup_2004(); build_league_cup_2005(); build_fa_cup_2004()')
b = b.replace('  ("League Cup", "England", "Not built yet", "mapped", ""),',
              '  ("League Cup", "England", "93 matches &#183; first round to the final", "open", "c/league-cup-2004-05.html"),')
open('build.py', 'w').write(b)
print('ok')
