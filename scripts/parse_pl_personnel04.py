import json, re

txt = open('/workspace/src/pl0405.wiki', encoding='utf-8').read()
start = txt.index('===Personnel and kits===')
end = txt.index('|}', start)
block = txt[start:end]

def clean(c):
    c = re.sub(r'\{\{flagicon\|[^}]*\}\}', '', c)
    c = re.sub(r'<ref[^>]*>.*?</ref>', '', c, flags=re.S)
    c = re.sub(r'<ref[^>]*/>', '', c)
    c = re.sub(r'<sub>(.*?)</sub>', r'\1', c)
    c = re.sub(r'\[\[[^\]|]*\|([^\]]*)\]\]', r'\1', c)
    c = re.sub(r'\[\[([^\]]*)\]\]', r'\1', c)
    c = re.sub(r"'''?", '', c)
    return c.strip().strip('|').strip()

rows = [l for l in block.split('\n') if l.startswith('|') and not l.startswith('|-') and not l.startswith('|}')]
rows = [r for r in rows if 'Team' not in r]
out = {}
i = 0
while i + 4 < len(rows) + 1 and i + 4 <= len(rows) - 1:
    team, mgr, cap, kit, spon = (clean(rows[i + k]) for k in range(5))
    if team and mgr:
        out[team] = {'manager': mgr, 'captain': cap, 'kit': kit, 'sponsor': spon}
    i += 5
json.dump(out, open('/workspace/site/data/pl2003_personnel.json', 'w'), indent=1, ensure_ascii=False)
print(len(out), list(out)[:4])
print(out.get('Arsenal'))
