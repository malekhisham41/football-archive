import json, re, urllib.request

def clean(s):
    s = s.strip()
    s = re.sub(r'^\|+\s*', '', s)
    s = re.sub(r"^'''|'''$", "", s)
    s = re.sub(r"^''|''$", "", s)
    # [[A F.C.|A]] -> A ; [[A]] -> A
    s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
    s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
    s = re.sub(r"\[https?://\S+\s+([^\]]+)\]", r"\1", s)
    s = re.sub(r"\s*\(\d\)\s*$", "", s)
    s = re.sub(r"\{\{[^}]*\}\}", "", s)
    return s.strip()

src = open('/workspace/src/facup0910.wiki', encoding='utf-8').read()
lines = src.split('\n')

ROUNDS = {'First round proper': 'First round', 'Second round proper': 'Second round',
          'Third round proper': 'Third round', 'Fourth round proper': 'Fourth round',
          'Fifth round proper': 'Fifth round', 'Sixth round proper': 'Sixth round',
          'Semi-finals': 'Semi-finals', 'Final': 'Final'}
out, cur = [], None
i = 0
while i < len(lines):
    t = lines[i].strip()
    m = re.match(r'^==\s*(.+?)\s*==$', t)
    if m and m.group(1) in ROUNDS:
        cur = {'name': ROUNDS[m.group(1)], 'matches': []}
        out.append(cur)
        i += 1
        continue
    if m and cur is not None and m.group(1) not in ROUNDS:
        cur = None
        i += 1
        continue
    if cur is None:
        i += 1
        continue
    # wikitables: | 12  /  | ''replay''
    mr = re.match(r"^\|\s*(\d+|''replay'')\s*$", t)
    if mr:
        nxt = []
        j = i + 1
        while j < len(lines) and len(nxt) < 4:
            v = lines[j].strip()
            if v and not v.startswith('|-') and not v.startswith('|}'):
                nxt.append(v)
            j += 1
        if len(nxt) == 4:
            home, score, away, att = nxt
            sm = re.search(r'(\d+)\s*[\u2013-]\s*(\d+)', clean(score))
            if sm:
                cur['matches'].append({'date': '', 'h': clean(home), 'a': clean(away), 'hd': '', 'ad': '',
                                       'score': sm.group(1) + '-' + sm.group(2), 'sc': '',
                                       'att': att.replace('|', '').strip(),
                                       'note': 'replay' if 'replay' in mr.group(1) else ''})
            i = j
            continue
    # football box templates (semi-finals and final)
    if t.startswith('{{football box') or t.startswith('{{Football box'):
        box, j = {}, i + 1
        while j < len(lines) and not lines[j].strip().startswith('}}'):
            kv = lines[j].strip()
            mm = re.match(r'^\|\s*([a-z0-9_]+)\s*=(.*)$', kv)
            if mm:
                box[mm.group(1)] = mm.group(2).strip()
            j += 1
        sc = re.search(r'(\d+)\s*[\u2013-]\s*(\d+)', box.get('score', ''))
        if sc and 'team1' in box and 'team2' in box:
            note = 'after extra time' if box.get('aet') else ''
            cur['matches'].append({'date': box.get('date', ''), 'h': clean(box['team1']), 'a': clean(box['team2']),
                                   'hd': '', 'ad': '', 'score': sc.group(1) + '-' + sc.group(2), 'sc': '',
                                   'att': box.get('attendance', '').strip(), 'note': note})
        i = j + 1
        continue
    i += 1

# the final is transcluded from its own article
try:
    fin = open('/workspace/src/facup2010final.wiki', encoding='utf-8').read()
    box = {}
    for line in fin.split('\n'):
        mm = re.match(r'^\|\s*([a-z0-9_]+)\s*=(.*)$', line.strip())
        if mm:
            box[mm.group(1)] = mm.group(2).strip()
    if 'team1' in box and 'team1score' in box and 'team2score' in box:
        f = next((r for r in out if r['name'] == 'Final'), None)
        if f is not None:
            f['matches'] = [{'date': box.get('date', ''), 'h': clean(box['team1']), 'a': clean(box['team2']),
                             'hd': '', 'ad': '',
                             'score': box['team1score'] + '-' + box['team2score'], 'sc': '',
                             'att': box.get('attendance', '').strip(), 'note': ''}]
            print('final:', f['matches'][0])
except Exception as e:
    print('final read failed:', e)

json.dump(out, open('/workspace/site/data/facup2010w.json', 'w'), indent=1, ensure_ascii=False)
print([(r['name'], len(r['matches'])) for r in out])
print('total', sum(len(r['matches']) for r in out))
