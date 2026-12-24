p = '/workspace/site/scripts/parse_caf08.py'
s = open(p).read()
anchor = "    if cur is not None:\n        tie = parse_tie(t)\n"
assert anchor in s
walk = ("    if cur is not None and ' w/o' in t and re.search(r'\\bw/o\\b', t):\n"
        "        f = re.split(r'\\s{2,}', t.strip())\n"
        "        if len(f) >= 4:\n"
        "            cur['ties'].append({'h': f[0], 'hc': f[1], 'a': f[2], 'ac': f[3], 'l1': '', 'l2': '',\n"
        "                                'agg': 'walkover', 'sc1': '', 'sc2': '',\n"
        "                                'note': 'the source records this tie as a walkover; its footnote says Al-Tahrir withdrew before the first leg'})\n"
        "            i += 1\n"
        "            continue\n")
s = s.replace(anchor, walk + anchor, 1)
open(p, 'w').write(s)
print('patched')
