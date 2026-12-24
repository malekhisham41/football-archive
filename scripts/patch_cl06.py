p = 'scripts/parse_cl06.py'
s = open(p).read()
old = "TBL = re.compile(r'^(.{3,28}?)\\s{2,}(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)(?:\\s+\\[(.*?)\\])?(?:\\s+(.*))?$')"
new = "TBL = re.compile(r'^(.{3,28}?)\\s{2,}(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)[a-z*]?(?:\\s+\\[(.*?)\\])?(?:\\s+(.*))?$')"
assert old in s, 'tbl'
s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('patched')
