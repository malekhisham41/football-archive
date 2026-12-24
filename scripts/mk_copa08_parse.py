s = open('/workspace/site/scripts/parse_copa07b.py').read()
s = s.replace('spancup07.txt', 'spancup08.txt').replace('copadelrey2007.json', 'copadelrey2008.json')
old = "HDR = re.compile(r'^(Round [1-4]|1/8 Finals|Quarterfinals|Semifinals|Final)\\b"
new = "HDR = re.compile(r'^(Round [1-4]|1/16 Finals|1/8 Finals|Quarterfinals|Semifinals|Final)\\b"
assert old in s
s = s.replace(old, new)
old2 = "end = next(k for k, l in enumerate(lines) if k > start and 'Copa Real Federaci' in l)"
new2 = "end = next((k for k, l in enumerate(lines) if k > start and l.strip().startswith('2006/07.')), len(lines))"
assert old2 in s
s = s.replace(old2, new2)
open('/workspace/site/scripts/parse_copa08.py', 'w').write(s)
print('written')
