p = 'scripts/parse_copa06.py'
s = open(p).read()
s = s.replace("MATCH = re.compile(r'^(\\S.*?)\\s{2,}(\\d+)-(\\d+)\\s{2,}(\\S.*?)\\s*$')",
              "MATCH = re.compile(r'^(\\S.*?)\\s{2,}(\\d+)-(\\d+)\\s+(\\S.*?)\\s*$')")
s = s.replace("HDR = re.compile(r'^(Preliminary Round|Round [1-4]|1/8 Finals|Quarterfinals|Semifinals|Final)\\b\\s*(?:\\[(.*)\\])?\\s*$')",
              "HDR = re.compile(r'^(Preliminary Round|Round [1-4]|1/8 Finals|Quarterfinals|Semifinals|Final)\\b\\s*(?:\\[(.*)\\])?.*$')")
open(p, 'w').write(s)
print('ok')
