p = 'scripts/parse_facup06.py'
s = open(p).read()
old = """HDR = re.compile(r'(?i)^(1st|2nd|3rd|third|4th|fourth|5th|fifth)\\s+r(?:ou)?nd\\b|^(quarter|semi)[\\s-]*finals?\\b|^final\\b')"""
new = """HDR = re.compile(r'(?i)^(1st|2nd|3rd|third|4th|fourth|5th|fifth|first|second)\\s+r(?:ou)?nd\\b|^(quarter|semi)[\\s-]*finals?\\b|^final\\b')"""
assert old in s
s = s.replace(old, new, 1)
old2 = """    m = re.match(r'^(1st|2nd|3rd|third|4th|fourth|5th|fifth)\\s+r(?:ou)?nd', k)
    if m:
        base = {'1st':'1st','2nd':'2nd','3rd':'3rd','third':'3rd','4th':'4th','fourth':'4th','5th':'5th','fifth':'5th'}[m.group(1)] + ' Round'"""
new2 = """    m = re.match(r'^(1st|2nd|3rd|third|4th|fourth|5th|fifth|first|second)\\s+r(?:ou)?nd', k)
    if m:
        base = {'1st':'1st','2nd':'2nd','3rd':'3rd','third':'3rd','4th':'4th','fourth':'4th','5th':'5th','fifth':'5th',
                'first':'1st','second':'2nd'}[m.group(1)] + ' Round'"""
assert old2 in s
s = s.replace(old2, new2, 1)
old3 = """raw = txt.split('\\n')"""
new3 = """_all = txt.split('\\n')
_fr = next(i for i, l in enumerate(_all) if l.strip() == 'First Round')
raw = _all[_fr:]"""
assert old3 in s
s = s.replace(old3, new3, 1)
open(p, 'w').write(s)
print('patched')
