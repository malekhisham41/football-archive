"""Parse an RSSSF Egypt season page into the eg JSON shape used by build.py.

Usage: python3 scripts/parse_eg.py data/sources/egypt2001-02.html data/eg2001-02.json
"""
import html
import io
import json
import re
import sys

ROW = re.compile(r'^(\S.{0,16}?)\s{2,}(\d+)-(\d+)\s+(\S.+?)\s*$')
TBL = re.compile(r'^\s*(\d+)\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)')
ALIAS = {"Al-Ahly": "Al Ahly", "Qanat": "Qanah", "Ghazl Al-Suez": "Suez"}
OVERRIDE = {
    "Ahly": "Al Ahly", "Zamalek": "Zamalek", "Ismaily": "Ismaily", "Masry": "Al-Masry",
    "G Mehalla": "Ghazl Al-Mehalla", "B Mehalla": "Baladiyyat Al-Mehalla",
    "Mokawloon": "Mokawloon al-Arab", "Tersana": "Al-Tersana", "Ittihad": "Ittihad",
    "Mansoura": "Mansoura", "Goldy": "Goldy", "Sohag": "Sohag",
    "G Suez": "Suez", "Qanat": "Qanah",
}


def clean(name):
    name = re.sub(r'\s*\([^)]*\)', '', name).strip()
    return name


def main():
    src, out = sys.argv[1], sys.argv[2]
    raw = io.open(src, encoding='latin-1').read()
    t = html.unescape(re.sub(r'<[^>]+>', '', raw))
    table = []
    for line in t[t.find('Final Table'):t.find('Final Table') + 3000].split('\n'):
        m = TBL.match(line)
        if m:
            table.append({"pos": int(m.group(1)), "team": clean(m.group(2)), "p": int(m.group(3)),
                          "w": int(m.group(4)), "d": int(m.group(5)), "l": int(m.group(6)),
                          "gf": int(m.group(7)), "ga": int(m.group(8)), "pts": int(m.group(9))})
    for r in table:
        r["team"] = ALIAS.get(r["team"], r["team"])
    names = [r["team"] for r in table]

    def norm(name):
        name = name.strip()
        if name in OVERRIDE:
            return OVERRIDE[name]
        for n in names:
            if n.lower().startswith(name.lower()[:4]):
                return n
        return name

    rounds, cur, date = [], None, ""
    for line in t[t.find('Round 1'):].split('\n'):
        st = line.strip()
        if not st:
            continue
        m = re.match(r'^Round (\d+)(?:\s*\[(.+)\])?$', st)
        if m:
            n = int(m.group(1))
            if rounds and n == 1:
                break
            cur = {"n": n, "matches": []}
            rounds.append(cur)
            if m.group(2):
                date = m.group(2)
            continue
        m = re.match(r'^\[(.+)\]$', st)
        if m:
            date = m.group(1)
            continue
        if TBL.match(line) or 'Relegated' in st:
            break
        sc = re.search(r'(\d+)-(\d+)\s+(\S)', line)
        if sc and cur is not None and not st.startswith('['):
            home = line[:sc.start()].strip()
            away = line[sc.end() - 1:].strip()
            if home and away and 'Att' not in away:
                cur["matches"].append({"d": date, "h": norm(home), "a": norm(away),
                                       "hg": int(sc.group(1)), "ag": int(sc.group(2)), "sc": ""})
                continue
        if st.startswith('[') and cur and cur["matches"]:
            cur["matches"][-1]["sc"] = (cur["matches"][-1]["sc"] + " " + st.strip('[]')).strip()
    json.dump({"rounds": rounds, "table": table}, open(out, 'w'), ensure_ascii=False, indent=1)
    teams = {m["h"] for r in rounds for m in r["matches"]} | {m["a"] for r in rounds for m in r["matches"]}
    print(len(rounds), "rounds,", sum(len(r["matches"]) for r in rounds), "matches,", len(table), "clubs,", len(teams), "names in rounds")


if __name__ == "__main__":
    main()
