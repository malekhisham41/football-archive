p = '/workspace/site/scripts/parse_caf08.py'
s = open(p).read()
old = r"gm = re.match(r'^([A-Z][a-z]{2})\s+(\d{1,2}):\s*(.+?)\s+(\d+)-(\d+)\s*$', t)"
new = r"gm = re.match(r'^([A-Z][a-z]{2})\s+(\d{1,2}):\s*(.+?)\s+(\d+)-(\d+)[a-z*]?\s*$', t)"
assert old in s
s = s.replace(old, new)
old2 = "    keys = {norm(t2): t2 for t2 in tn}"
new2 = ("    keys = {norm(t2): t2 for t2 in tn}\n"
        "    for short, full in ALIAS.items():\n"
        "        if full in tn:\n"
        "            keys[short] = full")
assert old2 in s
s = s.replace(old2, new2)
old3 = "def norm(n):"
new3 = ("ALIAS = {'dynamo': 'Dynamos (Harare)'}\n\n\n"
        "def norm(n):")
assert old3 in s
s = s.replace(old3, new3, 1)
open(p, 'w').write(s)
print('patched')
