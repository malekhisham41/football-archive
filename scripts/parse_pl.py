"""Parse an RSSSF England season page into the pl JSON shape used by build.py.

Usage: python3 scripts/parse_pl.py data/sources/eng2001-02.html data/pl2001.json data/pl2001_table.json

The RSSSF file lists the Premiership first, as a final table followed by round
blocks. Two of its blocks can carry two gameweeks at once, so blocks of 20
matches are split and every block is renumbered 1..N in order.
"""
import html
import io
import json
import re
import sys

ROW = re.compile(r'^(\S.{0,20}?)\s{2,}(\d+)-(\d+)\s+(\S.+?)\s*$')
TABLE = re.compile(r'^\s*(\d+)\.(.+?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s+(\d+)\s*(.*)$')


def text(path):
    raw = io.open(path, encoding='latin-1').read()
    return html.unescape(re.sub(r'<[^>]+>', '', raw))


def parse_table(t):
    i = t.find('Final Table')
    rows = []
    for line in t[i:i + 2500].split('\n'):
        m = TABLE.match(line)
        if m:
            rows.append({"pos": int(m.group(1)), "team": m.group(2).strip(), "p": int(m.group(3)),
                         "w": int(m.group(4)), "d": int(m.group(5)), "l": int(m.group(6)),
                         "gf": int(m.group(7)), "ga": int(m.group(8)), "pts": int(m.group(9)),
                         "note": m.group(10).strip()})
    return rows


def parse_rounds(t, want=380):
    seg = t[t.find('Round 1'):]
    rounds, cur, date, total = {}, None, "", 0
    for line in seg.split('\n'):
        st = line.strip()
        if not st:
            continue
        if total >= want:
            break
        m = re.match(r'^Round (\d+)$', st)
        if m:
            n = int(m.group(1))
            if n not in rounds:
                rounds[n] = {"round": n, "dates": [], "matches": []}
            cur = rounds[n]
            continue
        m = re.match(r'^\[(.+)\]$', st)
        if m:
            date = m.group(1)
            if cur and date not in cur["dates"]:
                cur["dates"].append(date)
            continue
        m = ROW.match(line.rstrip())
        if m and cur is not None:
            away = re.sub(r'\s*Att:.*$', '', m.group(4)).strip()
            att = ''
            am = re.search(r'Att:\s*([\d,]+)', line)
            if am:
                att = am.group(1)
            cur["matches"].append({"h": m.group(1).strip(), "a": away, "att": att,
                                   "hs": int(m.group(2)), "as": int(m.group(3)),
                                   "date": date, "scorers": "", "ht": "", "ko": ""})
            total += 1
            continue
        if st.startswith('(') and cur and cur["matches"]:
            txt = re.sub(r'\s*Att:.*$', '', st).strip()
            if 'Sent Off' in txt:
                continue
            if txt.startswith('('):
                txt = txt[1:]
            if txt.endswith(')'):
                txt = txt[:-1]
            joined = (cur["matches"][-1]["scorers"] + " " + txt.replace('(pen)', 'pen')).strip()
            joined = re.sub(r',?\s+-\s+', '; ', joined)
            cur["matches"][-1]["scorers"] = joined
    out = []
    for n in sorted(rounds):
        r = rounds[n]
        if len(r["matches"]) == 20:
            out.append({"round": 0, "dates": r["dates"], "matches": r["matches"][:10]})
            out.append({"round": 0, "dates": r["dates"], "matches": r["matches"][10:]})
        else:
            out.append(r)
    for i, r in enumerate(out, 1):
        r["round"] = i
    return out


if __name__ == "__main__":
    src, out_rounds, out_table = sys.argv[1], sys.argv[2], sys.argv[3]
    t = text(src)
    json.dump(parse_rounds(t), open(out_rounds, 'w'), ensure_ascii=False, indent=1)
    json.dump(parse_table(t), open(out_table, 'w'), ensure_ascii=False, indent=1)
    print('wrote', out_rounds, out_table)
