p = '/workspace/site/scripts/parse_cl05.py'
s = open(p).read()
old = r"""    m = re.match(r'^(.+?)\s{2,}([A-Za-z]{3})\s+(.+?)\s{2,}([A-Za-z]{3})\s+(\d+)-(\d+)\s*$', fin['raw'][0]) if fin['raw'] else None"""
new = r"""    m = re.match(r'^(.+?)\s{2,}([A-Za-z]{3})\s+(.+?)\s{2,}([A-Za-z]{3})\s+(\d+)-(\d+)(?:\s+(\d+-\d+)p)?\s*$', fin['raw'][0]) if fin['raw'] else None"""
assert old in s
s = s.replace(old, new, 1)
old2 = """        final = {'h': m.group(1).strip(), 'a': m.group(3).strip(), 'hs': int(m.group(5)), 'as_': int(m.group(6)),
                 'pens': '', 'venue': venue, 'date': (date.group(1) + ' 2004') if date else '', 'att': '', 'sc': sc}"""
new2 = """        final = {'h': m.group(1).strip(), 'a': m.group(3).strip(), 'hs': int(m.group(5)), 'as_': int(m.group(6)),
                 'pens': m.group(7) or '', 'venue': venue, 'date': (date.group(1) + ' 2005') if date else '', 'att': '', 'sc': sc}"""
assert old2 in s
s = s.replace(old2, new2, 1)
open(p, 'w').write(s)
print('ok')
