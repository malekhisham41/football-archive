p = '/workspace/site/scripts/parse_facup04.py'
s = open(p).read()
anchor = "    mm = MATCH.match(t)\n"
add = """    mm = MATCH.match(t)
    if not mm:
        m2 = re.match(r'^(.+?)\\s{2,}(\\d+)-(\\d+)\\s+(\\S+)\\s+(.*?)\\s+(\\d[\\d,]*)\\]\\s*$', t)
        if m2:
            cur['matches'].append({'date': date, 'h': m2.group(1).strip(), 'a': m2.group(4).strip(),
                                   'hd': '', 'ad': '',
                                   'score': m2.group(2) + '-' + m2.group(3), 'sc': m2.group(5).strip(),
                                   'att': m2.group(6),
                                   'note': 'the source prints this line without its opening bracket'})
            continue
"""
if 'without its opening bracket' not in s:
    s = s.replace(anchor, add, 1)
open(p, 'w').write(s)
print('ok')
