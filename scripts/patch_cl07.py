p = 'scripts/parse_cl07.py'
s = open(p).read()
old = "TBL = re.compile(r'^(.{3,28}?)\\s{2,}(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)[a-z*]?(?:\\s+\\[(.*?)\\])?(?:\\s+(.*))?$')"
new = "TBL = re.compile(r'^(.{3,34}?)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)\\s+(\\d+)[a-z*]?(?:\\s+\\[(.*?)\\])?(?:\\s+(.*))?$')"
assert old in s, 'tbl'
s = s.replace(old, new, 1)
old2 = "    final['date'] = 'May 17 2006'\n    final['venue'] = 'Stade de France, Saint-Denis'"
new2 = "    final['date'] = 'May 23 2007'\n    final['venue'] = 'Olympic Stadium, Athens'"
assert old2 in s, 'final'
s = s.replace(old2, new2, 1)
open(p, 'w').write(s)
print('ok')
