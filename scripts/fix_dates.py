"""Repair the 2002/03 - 2009/10 data where a scorer bracket was stored as a match date.

The old per-season parsers matched every bracketed line as a date, so the scorer list
that follows a match ended up in the date slot, and the running date value was then
copied onto following matches that had no bracket of their own.

Two alignments exist:
  pl*, es*, leagcup*  the bracket was stored on the NEXT match
  eg*                 the bracket was stored on the match it follows

Rules applied per round:
  - a value that really is a date stays where it is;
  - a value equal to the previous match's value is a stale copy and is cleared;
  - any other text is that match's (or the previous match's) scorer list and moves
    into the scorers field of the right match.
Real dates in other formats ("3 Aug", "31/05/2002", "7 March 2010", "10-1-10") are
recognised and left alone.
"""
import json, glob, os, re

MONTHS = {'jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'}
FULL = {'january', 'february', 'march', 'april', 'june', 'july', 'august', 'september',
        'october', 'november', 'december'}

SHIFT = {'pl': 1, 'es': 1, 'leagcup': 1, 'eg': 1}


def is_date(v):
    s = v.strip()
    if not s:
        return True
    toks = re.split(r'[^A-Za-z]+', s.lower())
    if any(t in MONTHS or t in FULL for t in toks):
        return True
    if re.match(r'^\d{1,2}[/-]\d{1,2}[/-]\d{2,4}$', s):
        return True
    if re.match(r'^\d{1,2}[/-]\d{1,2}[/-]\d{1,2}$', s):
        return True
    if re.match(r'^\d{1,2}\s+\w+\s+\d{4}$', s):
        return True
    return False


def has_letters(v):
    return bool(re.search(r'[A-Za-z]{2}', v))


def add_scorer(m, txt):
    keys = [k for k in ('sc', 'scorers') if k in m]
    if not keys:
        m['sc'] = txt
        keys = ['sc']
    for k in keys:
        if txt and txt not in m[k]:
            m[k] = (m[k] + ('; ' if m[k] else '') + txt).strip()


def fix_matches(ms, shift, st, prev_last=None):
    for fld in ('date', 'd'):
        if not any(fld in m for m in ms):
            continue
        orig = [m.get(fld, '') or '' for m in ms]
        for i, m in enumerate(ms):
            if fld not in m:
                continue
            v = orig[i]
            if not v.strip() or is_date(v) or not has_letters(v):
                continue
            if i > 0 and orig[i - 1] == v:
                m[fld] = ''
                st['stale'] += 1
                continue
            j = i - shift
            if 0 <= j < len(ms):
                add_scorer(ms[j], v.strip())
                st['moved'] += 1
            elif shift == 1 and prev_last is not None:
                add_scorer(prev_last, v.strip())
                st['moved'] += 1
            else:
                st['dropped'] += 1
            m[fld] = ''


def walk(o, shift, st):
    if isinstance(o, dict):
        if isinstance(o.get('matches'), list):
            fix_matches(o['matches'], shift, st)
        if isinstance(o.get('dates'), list):
            keep = [d for d in o['dates'] if is_date(d) or not has_letters(d)]
            if len(keep) != len(o['dates']):
                st['dates'] += len(o['dates']) - len(keep)
                o['dates'] = keep
        for v in o.values():
            walk(v, shift, st)
    elif isinstance(o, list):
        rounds = [v for v in o if isinstance(v, dict) and isinstance(v.get('matches'), list)]
        if rounds and len(rounds) == len(o):
            prev_last = None
            for r in o:
                fix_matches(r['matches'], shift, st, prev_last)
                if r['matches']:
                    prev_last = r['matches'][-1]
                if isinstance(r.get('dates'), list):
                    keep = [d for d in r['dates'] if is_date(d) or not has_letters(d)]
                    if len(keep) != len(r['dates']):
                        st['dates'] += len(r['dates']) - len(keep)
                        r['dates'] = keep
            return
        for v in o:
            walk(v, shift, st)


def main():
    total = {'moved': 0, 'dropped': 0, 'dates': 0, 'stale': 0}
    for f in sorted(glob.glob('/workspace/site/data/*.json')):
        base = os.path.basename(f)
        shift = None
        for k, v in SHIFT.items():
            if base.startswith(k):
                shift = v
                break
        if shift is None:
            continue
        d = json.load(open(f))
        st = {'moved': 0, 'dropped': 0, 'dates': 0, 'stale': 0}
        walk(d, shift, st)
        if any(st.values()):
            json.dump(d, open(f, 'w'), indent=1)
            print(base, st)
            for k in total:
                total[k] += st[k]
    print('total', total)


if __name__ == '__main__':
    main()
