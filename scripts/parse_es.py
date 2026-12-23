"""Parse an RSSSF Spain season page into the es JSON shape used by build.py.

Usage: python3 scripts/parse_es.py data/sources/spain2001-02.html data/es2001-02.json
"""
import html
import io
import json
import re
import sys

NAMES = {
    "Madrid": "Real Madrid", "Sociedad": "Real Sociedad", "Athletic": "Athletic Bilbao",
    "Deportivo": "Deportivo La Coruña", "Celta": "Celta Vigo", "Betis": "Real Betis",
    "Alavés": "Deportivo Alavés", "Barcelona": "Barcelona", "Valencia": "Valencia",
    "Mallorca": "Mallorca", "Las Palmas": "Las Palmas", "Osasuna": "Osasuna",
    "Valladolid": "Real Valladolid", "Espanyol": "Espanyol", "Zaragoza": "Real Zaragoza",
    "Málaga": "Málaga", "Sevilla": "Sevilla", "Rayo": "Rayo Vallecano",
    "Villarreal": "Villarreal", "Tenerife": "Tenerife",
}
ROW = re.compile(r'^(\S.{0,20}?)\s{2,}(\d+)-(\d+)\s+(\S.+?)\s*$')
TBL = re.compile(r'^\s*(\d+)\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)')


FULL = [
    ("Valencia CF", "Valencia"), ("RC Deportivo (La Coruña)", "Deportivo La Coruña"),
    ("Real Madrid", "Real Madrid"), ("FC Barcelona", "Barcelona"), ("RC Celta (Vigo)", "Celta Vigo"),
    ("Real Betis Balompié (Sevilla)", "Real Betis"), ("Deportivo Alavés (Vitoria)", "Deportivo Alavés"),
    ("Athletic de Bilbao", "Athletic Bilbao"), ("Sevilla FC", "Sevilla"), ("Málaga CF", "Málaga"),
    ("Rayo Vallecano (Madrid)", "Rayo Vallecano"), ("Real Valladolid", "Real Valladolid"),
    ("Real Sociedad (San Sebastián)", "Real Sociedad"), ("Real Zaragoza", "Real Zaragoza"),
    ("RCD Espanyol (Barcelona)", "Espanyol"), ("CA Osasuna (Pamplona)", "Osasuna"),
    ("RCD Mallorca (Palma)", "Mallorca"), ("Villarreal CF", "Villarreal"),
    ("CD Tenerife (Santa Cruz)", "Tenerife"), ("UD Las Palmas", "Las Palmas"),
]


def norm(name):
    name = name.strip()
    if name in NAMES:
        return NAMES[name]
    for full, short in FULL:
        if name.startswith(full):
            return short
    return name


def main():
    src, out = sys.argv[1], sys.argv[2]
    raw = io.open(src, encoding='latin-1').read()
    t = html.unescape(re.sub(r'<[^>]+>', '', raw))
    table = []
    for line in t[t.find('Final Table'):t.find('Final Table') + 3000].split('\n'):
        m = TBL.match(line)
        if m:
            table.append({"pos": int(m.group(1)), "team": norm(m.group(2)), "p": int(m.group(3)),
                          "w": int(m.group(4)), "d": int(m.group(5)), "l": int(m.group(6)),
                          "gf": int(m.group(7)), "ga": int(m.group(8)), "pts": int(m.group(9))})
    rounds, cur, date = [], None, ""
    for line in t[t.find('Round 1'):].split('\n'):
        st = line.strip()
        if not st:
            continue
        m = re.match(r'^Round (\d+)$', st)
        if m:
            n = int(m.group(1))
            if rounds and n == 1:
                break
            cur = {"n": n, "matches": []}
            rounds.append(cur)
            continue
        m = re.match(r'^\[(.+)\]$', st)
        if m:
            date = m.group(1)
            continue
        m = ROW.match(line.rstrip())
        if m and cur is not None and sum(len(r["matches"]) for r in rounds) < 380:
            cur["matches"].append({"d": date, "h": norm(m.group(1)), "a": norm(m.group(4)),
                                   "hg": int(m.group(2)), "ag": int(m.group(3)), "sc": ""})
            continue
        if st.startswith('[') and cur and cur["matches"]:
            cur["matches"][-1]["sc"] = (cur["matches"][-1]["sc"] + " " + st.strip('[]')).strip()
    json.dump({"rounds": rounds, "table": table}, open(out, 'w'), ensure_ascii=False, indent=1)
    print(len(rounds), "rounds,", sum(len(r["matches"]) for r in rounds), "matches,", len(table), "clubs")


if __name__ == "__main__":
    main()
