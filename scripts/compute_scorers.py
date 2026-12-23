"""Derive a top-scorer list from parsed match scorer strings.

Usage: python3 scripts/compute_scorers.py data/pl2001.json data/pl2001_scorers.json [limit]

Each match's scorers field is "home scorers; away scorers", each side a list
like "Henry 43, Pires 87 pen, Bergkamp 88, 90". A bare number repeats the last
name. Own goals are skipped: they are credited to nobody in this list.
"""
import json
import re
import sys
from collections import Counter

TOKEN = re.compile(r'([A-Z][^,;]*?)\s(\d+(?:\+\d+)?)(\s*pen)?(\s*og)?(?=,|;|$)')


def side_goals(text, goals):
    text = (text or "").strip()
    if not text:
        return
    last = None
    for part in [p.strip() for p in text.split(',') if p.strip()]:
        m = re.match(r'^(\d+(?:\+\d+)?)(\s*pen)?$', part)
        if m and last:
            goals[last] += 1
            continue
        m = re.match(r'^(.*?)\s(\d+(?:\+\d+)?)(\s*pen)?(\s*og)?$', part)
        if not m:
            continue
        name, mins, pen, og = m.group(1).strip(), m.group(2), m.group(3), m.group(4)
        if og:
            last = None
            continue
        last = name
        goals[name] += 1


def main():
    src, out = sys.argv[1], sys.argv[2]
    limit = int(sys.argv[3]) if len(sys.argv) > 3 else 20
    rounds = json.load(open(src))
    goals = Counter()
    for r in rounds:
        for m in r["matches"]:
            segs = m["scorers"].split(";")
            side_goals(segs[0], goals)
            if len(segs) > 1:
                side_goals(segs[1], goals)
    top = goals.most_common(limit)
    json.dump([{"name": n, "goals": g} for n, g in top], open(out, "w"), ensure_ascii=False, indent=1)
    print(len(goals), "scorers;", top[:5])


if __name__ == "__main__":
    main()
