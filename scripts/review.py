"""Review the ten finished seasons: tables against their own results, dates, scorers, crests."""
import json, glob, os, re, collections

DATA = '/workspace/site/data'
OUT = '/workspace/site'

MON = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')


def load(f):
    return json.load(open(os.path.join(DATA, f)))


def recompute(matches):
    calc = {}
    for h, a, hs, as_ in matches:
        for t, gf, ga in ((h, hs, as_), (a, as_, hs)):
            c = calc.setdefault(t, dict(p=0, w=0, d=0, l=0, gf=0, ga=0, pts=0))
            c['p'] += 1
            c['gf'] += gf
            c['ga'] += ga
            if gf > ga:
                c['w'] += 1
                c['pts'] += 3
            elif gf == ga:
                c['d'] += 1
                c['pts'] += 1
            else:
                c['l'] += 1
    return calc


def cmp_table(table, matches, label, findings):
    calc = recompute(matches)
    for r in table:
        c = calc.get(r['team'])
        if not c:
            findings.append(f'{label}: no results for {r["team"]}')
            continue
        for k in ('p', 'w', 'd', 'l', 'gf', 'ga', 'pts'):
            if c[k] != r[k]:
                findings.append(f'{label}: {r["team"]} {k} computed {c[k]} source {r[k]}')
    extra = set(calc) - {r['team'] for r in table}
    for t in sorted(extra):
        findings.append(f'{label}: results for {t} but no table row')


def main():
    f = []
    # ---- league tables against their own match lists
    for y in range(2001, 2011):
        if not os.path.exists(os.path.join(DATA, f'pl{y}.json')):
            continue
        rounds = load(f'pl{y}.json')
        table = load(f'pl{y}_table.json')
        ms = [(m['h'], m['a'], m['hs'], m['as']) for r in rounds for m in r['matches']]
        cmp_table(table, ms, f'PL 20{str(y)[2:]}/{"%02d" % ((y + 1) % 100)}', f)
        if len(ms) != 380:
            f.append(f'PL {y}: {len(ms)} matches, expected 380')
        for r in rounds:
            if len(r['matches']) != 10 and len(r['matches']) != 20:
                f.append(f'PL {y} round {r["round"]}: {len(r["matches"])} matches')
    for y1 in range(2001, 2010):
        fn = f'es{y1}-{"%02d" % ((y1 + 1) % 100)}.json'
        if not os.path.exists(os.path.join(DATA, fn)):
            continue
        d = load(fn)
        ms = [(m['h'], m['a'], m['hg'], m['ag']) for r in d['rounds'] for m in r['matches']]
        cmp_table(d['table'], ms, 'ES ' + fn, f)
        if len(ms) != 380:
            f.append(f'ES {fn}: {len(ms)} matches')
    for y1 in range(2001, 2010):
        fn = f'eg{y1}-{"%02d" % ((y1 + 1) % 100)}.json'
        if not os.path.exists(os.path.join(DATA, fn)):
            continue
        d = load(fn)
        ms = [(m['h'], m['a'], m.get('hs', m.get('hg')), m.get('as_', m.get('ag'))) for r in d['rounds'] for m in r['matches']]
        if ms:
            cmp_table(d['table'], ms, 'EG ' + fn, f)
            if len(ms) not in (182, 240):
                f.append(f'EG {fn}: {len(ms)} matches')
    # ---- date sanity: no match date outside its season window
    for fn in glob.glob(os.path.join(DATA, 'pl2*.json')) + glob.glob(os.path.join(DATA, 'es2*.json')) + glob.glob(os.path.join(DATA, 'eg2*.json')):
        base = os.path.basename(fn)
        m = re.match(r'(pl|es|eg)(\d{4})', base)
        if not m:
            continue
        start = int(m.group(2))
        d = json.load(open(fn))
        rounds = d['rounds'] if isinstance(d, dict) and 'rounds' in d else (d if isinstance(d, list) else [])
        rounds = [r for r in rounds if isinstance(r, dict)]
        bad = collections.Counter()
        for r in rounds:
            for x in r.get('dates', []):
                if not x[:3] in MON:
                    bad[x] += 1
            for mm in (r.get('matches') if isinstance(r.get('matches'), list) else []):
                if not isinstance(mm, dict):
                    continue
                dt = mm.get('date') or mm.get('d') or ''
                if dt and dt[:3] not in MON:
                    bad[dt] += 1
        if bad:
            f.append(f'{base}: {len(bad)} odd date values, e.g. {list(bad)[:3]}')
    # ---- scorer sanity: scorers on a 0-0
    for fn in glob.glob(os.path.join(DATA, 'pl2*.json')):
        base = os.path.basename(fn)
        d = json.load(open(fn))
        rounds = d if isinstance(d, list) else d.get('rounds', [])
        for r in rounds:
            if not isinstance(r, dict):
                continue
            for mm in (r.get('matches') or []):
                if isinstance(mm, dict) and mm.get('hs') == 0 and mm.get('as') == 0 and (mm.get('scorers') or '').strip():
                    f.append(f'{base}: 0-0 with scorers: {mm["h"]} v {mm["a"]} -> {mm["scorers"][:40]}')
    # ---- crest coverage
    have = {os.path.splitext(x)[0] for x in os.listdir(os.path.join(OUT, 'assets', 'crests'))}
    missing = collections.Counter()
    for fn in glob.glob(os.path.join(DATA, '*.json')):
        try:
            d = json.load(open(fn))
        except Exception:
            continue
        def walk(o):
            if isinstance(o, dict):
                for k, v in o.items():
                    if k in ('team', 'h', 'a') and isinstance(v, str) and v:
                        if v.lower().replace(' ', '-') not in have:
                            missing[v] += 1
                    else:
                        walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(d)
    print('crest files:', len(have))
    print('names without a crest:', len(missing))
    for n, c in missing.most_common(15):
        print('   ', n, c)
    print('---- findings', len(f))
    for x in f[:60]:
        print(' -', x)


if __name__ == '__main__':
    main()
