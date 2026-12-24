import re

b = open('build.py').read()
start = b.index('def build_caf_2006():')
nxt = b.index('\ndef ', start + 10)
fn = b[start:nxt]

new = fn.replace('def build_caf_2006():', 'def build_caf_2007():')
new = new.replace('"""CAF Champions League 2006 - Al Ahly beat CS Sfaxien over two legs."""',
                  '"""CAF Champions League 2007 - Etoile du Sahel beat Al Ahly over two legs."""')
new = new.replace('cafcl2006.json', 'cafcl2007.json')
new = new.replace('season-2005-06.html', 'season-2006-07.html')
new = new.replace('caf-champions-league-2006.html', 'caf-champions-league-2007.html')
new = new.replace('2005/06', '2006/07')
new = new.replace('SRC_2005', 'SRC_2006')
new = new.replace('caf 2006 built', 'caf 2007 built')

card = [
    '    final_html = f"""<div class="final-card">',
    '      <div class="fc-k">Final &#183; two legs &#183; 27 October and 9 November 2007</div>',
    '      <div class="fc-line">',
    '        <div class="fc-t"><span>Etoile du Sahel</span>{crest("Etoile du Sahel", root="../", cls="fc-cr")}</div>',
    '        <div class="fc-sc">3&#8211;1</div>',
    '        <div class="fc-t">{crest("Al Ahly", root="../", cls="fc-cr")}<span>Al Ahly</span></div>',
    '      </div>',
    '      <div class="fc-sub">Etoile du Sahel won 3&#8211;1 on aggregate &#183; their first African title</div>',
    '      <div class="fc-goals"><span>0&#8211;0 in the first leg</span><span>3&#8211;1 in the second leg</span></div>',
    '    </div>',
    '    <div style="margin-top:22px">',
    '      {cl_row(1, "first leg &#183; 27 Oct", "Etoile du Sahel", "Al Ahly", 0, 0, "", "", "", "")}',
    '      {cl_row(2, "second leg &#183; 9 Nov", "Al Ahly", "Etoile du Sahel", 1, 3, "", "", "", "")}',
    '    </div>"""',
    '',
]
new = re.sub(r'    final_html = f"""[\s\S]*?"""\n', '\n'.join(card), new, count=1)
new = re.sub(r'    facts = \[[\s\S]*?\]\n',
             '    facts = [("Winner", "Etoile du Sahel"), ("Final", "3&#8211;1 on aggregate v Al Ahly"),\n'
             '             ("First leg", "0&#8211;0, 27 October"), ("Second leg", "3&#8211;1, 9 November"),\n'
             '             ("Ties", str(sum(len(r["ties"]) for r in d["qual"]) + len(d["semis"]) + 1))]\n', new, count=1)

lede = ('  <p class="lede" style="margin-top:26px">Etoile du Sahel won the 2007 CAF Champions League 3&#8211;1 on '
        'aggregate against Al Ahly, after a goalless first leg and a 3&#8211;1 win in the second. It was Etoile&#8217;s '
        'first African title and it denied Al Ahly a third in a row.</p>')
new = re.sub(r'  <p class="lede" style="margin-top:26px">.*?</p>', lambda m: lede, new, count=1)

b = b[:nxt] + '\n' + new + b[nxt + 1:]
if 'build_caf_2007()' not in b.split('build_home(); build_season()')[1]:
    b = b.replace('build_caf_2006();', 'build_caf_2006(); build_caf_2007();', 1)
b = b.replace('  ("CAF Champions League 2007", "Africa", "Not built yet", "mapped", ""),',
              '  ("CAF Champions League 2007", "Africa", "50 ties &#183; two groups &#183; final over two legs", "open", "c/caf-champions-league-2007.html"),', 1)
open('build.py', 'w').write(b)
print('caf 2007 added')
