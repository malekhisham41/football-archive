p = 'scripts/parse_eg07.py'
s = open(p).read()
s = s.replace("MATCH = re.compile(r'^(\\S.*?)\\s{2,}(\\d+)-(\\d+)\\s+(\\S.*?)\\s*$')",
              "MATCH = re.compile(r'^([^\\d]+?)\\s+(\\d+)-(\\d+)\\s+(\\S.*?)\\s*$')")
s = s.replace("MATCH2 = re.compile(r'^(\\S.*?)\\s+(\\d+)-(\\d+)\\s{2,}(\\S.*?)\\s*$')",
              "MATCH2 = re.compile(r'^(\\S.*?)\\s+(\\d+)-(\\d+)\\s{2,}(\\S.*?)\\s*$')")
open(p, 'w').write(s)
print('ok')
