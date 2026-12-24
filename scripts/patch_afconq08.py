p = 'scripts/parse_afconq08.py'
s = open(p).read()
s = s.replace("MATCH = re.compile(r'^(\\S.*?)\\s{2,}(\\d+)-(\\d+)\\s{2,}(\\S.*?)\\s*$')",
              "MATCH = re.compile(r'^(\\S.*?)\\s{2,}(\\d+)-(\\d+)\\s+(\\S.*?)\\s*$')")
open(p, 'w').write(s)
print('ok')
