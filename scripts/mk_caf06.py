import re

b = open('build.py').read()
start = b.index('def build_caf_2005():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_caf_2005():', 'def build_caf_2006():')
new = new.replace('"""CAF Champions League 2005 - Al Ahly beat Etoile du Sahel over two legs."""',
                  '"""CAF Champions League 2006 - Al Ahly beat CS Sfaxien over two legs."""')
new = new.replace('cafcl2005.json', 'cafcl2006.json')
new = new.replace('season-2004-05.html', 'season-2005-06.html')
new = new.replace('caf-champions-league-2005.html', 'caf-champions-league-2006.html')
new = new.replace('2004/05', '2005/06')
new = new.replace('SRC_2004', 'SRC_2005')
new = new.replace('caf 2005 built', 'caf 2006 built')
new = new.replace('titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}',
                  'titles = {"Preliminary Round": "Preliminary round", "1/16 Finals": "Last 32", "1/8 Finals": "Last 16"}')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; two legs &#183; Sfax and Cairo &#183; 3 and 11 November 2006</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>CS Sfaxien</span>{crest("CS Sfaxien", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">1&#8211;2</div>',
    '        <div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>',
    '      </div>',
    '      <div class="fc-sub">Al Ahly won 2&#8211;1 on aggregate &#183; their fifth African title and second in a row</div>',
    '      <div class="fc-goals"><span>Aboutreika 27&#8242; (first leg)</span><span>Aboutreika 90+2&#8242; (second leg)</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "first leg &#183; Sfax &#183; 3 Nov", "CS Sfaxien", "Al Ahly", 1, 1, "", "", *es_scorers("Aboutreika 27; Frimpong 53", 1, 1))}',
    '      {cl_row(2, "second leg &#183; Cairo &#183; 11 Nov", "Al Ahly", "CS Sfaxien", 1, 0, "", "", *es_scorers("Aboutreika 90", 1, 0))}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = re.sub(r'    facts = \[[\s\S]*?\]\n',
             '    facts = [("Winner", "Al Ahly"), ("Final", "2&#8211;1 on aggregate v CS Sfaxien"),\n'
             '             ("First leg", "1&#8211;1 in Sfax, 3 November"), ("Second leg", "1&#8211;0 in Cairo, 11 November"),\n'
             '             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]\n', new, count=1)

lede = ('  <p class="lede" style="margin-top:26px">Al Ahly won the 2006 CAF Champions League 2&#8211;1 on aggregate '
        'against CS Sfaxien, drawing 1&#8211;1 in Sfax and winning 1&#8211;0 in Cairo with a goal from Mohamed '
        'Aboutreika in stoppage time. It was Al Ahly&#8217;s fifth African title and their second in a row.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_caf_2006()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_caf_2005();', 'build_caf_2005(); build_caf_2006();', 1)
b = b.replace('  ("CAF Champions League 2006", "Africa", "Not built yet", "mapped", ""),',
              '  ("CAF Champions League 2006", "Africa", "51 ties &#183; two groups &#183; final in Cairo", "open", "c/caf-champions-league-2006.html"),', 1)
open('build.py', 'w').write(b)
print('caf 2006 added')
