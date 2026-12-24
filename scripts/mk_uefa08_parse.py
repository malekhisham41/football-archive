s = open('/workspace/site/scripts/parse_uefa07.py').read()
s = s.replace('ec200607.txt', 'ec200708.txt').replace('uefa2007.json', 'uefa2008.json')
old = ("stop = next((k for k, l in enumerate(lines) if 'About this document' in l and k > start), len(lines))")
new = ("stop = next(k for k, l in enumerate(lines) if k > start and l.strip().startswith('Final ('))")
assert old in s
s = s.replace(old, new)
open('/workspace/site/scripts/parse_uefa08.py', 'w').write(s)
print('written')
