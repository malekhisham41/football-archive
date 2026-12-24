import re, json
txt = open('/workspace/src/engcup10.txt', encoding='utf-8').read()
for a, b in [('\x91', "'"), ('\x92', "'"), ('\x93', '"'), ('\x94', '"'), ('\x96', '\u2013'), ('\x97', '\u2014')]:
    txt = txt.replace(a, b)
_all = txt.split('\n')
_fr = next(i for i, l in enumerate(_all) if l.strip() == 'Fourth Qualifying Round')
raw = _all[_fr:]
_cs = next((i for i, l in enumerate(raw) if l.strip().startswith('Community Shield')), None)
if _cs: raw = raw[:_cs]
# join wrapped lines: a physical line that starts with whitespace continues the previous record
logical = []
for ln in raw:
    if ln[:1] in (' ', '\t') and ln.strip() and logical:
        logical[-1] = logical[-1].rstrip() + ' ' + ln.strip()
    elif ln.strip():
        logical.append(ln.rstrip())
HDR = re.compile(r'(?i)^(1st|2nd|3rd|third|4th|fourth|5th|fifth|first|second)\s+r(?:ou)?nd\b|^1/8\b|^round\s*4\b|^(quarter|semi)[\s-]*finals?\b|^final\b')
DATE = re.compile(r'^\[([^\]]+)\]\s*(.*)$')
MATCH = re.compile(r'^(.+?)\s*(?:\(([A-Za-z0-9]+)\))?\s+(\d+[-\u2013\u2016]\d+|[A-Za-z][-\u2013\u2016][A-Za-z])\s+(.+?)\s*(?:\(([A-Za-z0-9]+)\))?\s*(?:\[(.*))?$')
def rname(t):
    k = t.lower()
    m = re.match(r'^(1st|2nd|3rd|third|4th|fourth|5th|fifth|first|second)\s+r(?:ou)?nd', k)
    if re.match(r'^round\s*4\b', k):
        base = '4th Round'
    elif k.startswith('1/8'):
        base = '5th Round'
    elif m:
        base = {'1st':'1st','2nd':'2nd','3rd':'3rd','third':'3rd','4th':'4th','fourth':'4th','5th':'5th','fifth':'5th',
                'first':'1st','second':'2nd'}[m.group(1)] + ' Round'
    elif k.startswith('quarter'): base = 'Quarter-finals'
    elif k.startswith('semi'): base = 'Semi-finals'
    elif k.startswith('final'): base = 'Final'
    else: return None
    if 'replay' in k: base += ' Replay'
    return base
rounds, cur, date, venue, unmatched = [], None, '', '', []
HDRB = re.compile(r'^((?:Semi|Quarter)[\s-]*Finals?|Final)\s*\[([^\]]*)\]\s*$', re.I)
hdr_venue = {}
for t in logical:
    mb = HDRB.match(t)
    if mb:
        hdr_venue[mb.group(1).strip().lower()] = mb.group(2).strip()
        t = mb.group(1)
    if HDR.match(t) and not re.search(r'\d[-\u2013\u2016]\d', t) and len(t) < 200:
        cur = {'name': rname(t), 'matches': []}; rounds.append(cur)
        date = ''
        venue = hdr_venue.get(t.strip().lower(), '')
        continue
    m = DATE.match(t)
    if m and cur is not None:
        dt = m.group(1)
        if ' - at ' in dt: dt, venue = dt.split(' - at ', 1)
        date = dt.strip(); t = m.group(2).strip()
        if not t: continue
    if cur is None or not t: continue
    mm = MATCH.match(t)
    if not mm:
        m2 = re.match(r'^(.+?)\s{2,}(\d+)-(\d+)\s+(\S+)\s+(.*?)\s+(\d[\d,]*)\]\s*$', t)
        if m2:
            cur['matches'].append({'date': date, 'h': m2.group(1).strip(), 'a': m2.group(4).strip(),
                                   'hd': '', 'ad': '',
                                   'score': m2.group(2) + '-' + m2.group(3), 'sc': m2.group(5).strip(),
                                   'att': m2.group(6),
                                   'note': 'the source prints this line without its opening bracket'})
            continue
    if not mm:
        if '[' in t: unmatched.append(t[:120])
        continue
    h, hd, score, a, ad, br = mm.groups()
    br = br or ''
    score = score.replace('\u2013', '-').replace('\u2016', '-')
    brackets = [x.strip().rstrip(']').strip() for x in re.split(r'\]\s*\[', br)]
    note = ''
    sc = brackets[0].strip() if brackets else ''
    if re.search(r'(?i)switch|played at|police|abandon|postpon|behind closed', sc) and not re.match(r'^[\d,]+\s', sc):
        note = sc; sc = brackets[1].strip() if len(brackets) > 1 else ''
    att = ''
    if ' \u2013 ' in sc:
        sc, rest = sc.split(' \u2013 ', 1)
        bits = [b.strip() for b in rest.split(';') if b.strip()]
        if bits and re.match(r'^[\d,]+$', bits[0]): att = bits[0]; bits = bits[1:]
        note = '; '.join([x for x in ([note] + bits) if x])
    elif re.match(r'^[\d,]+$', sc):
        att, sc = sc, ''
    elif re.match(r'^[\d,]+\s+-\s+', sc):
        att, rest = sc.split(' - ', 1)
        att = att.strip(); note = '; '.join([x for x in [note, rest.strip()] if x])
        sc = ''
    if re.match(r'(?i)^aet\s+\d+-\d+\s*pens?:', sc):
        note = '; '.join([x for x in [sc.split(':')[0], note] if x]); sc = sc.split(':', 1)[1].strip()
    elif re.match(r'(?i)^aet\s*:', sc):
        note = '; '.join([x for x in ['after extra time', note] if x]); sc = sc.split(':', 1)[1].strip()
    if venue: note = '; '.join([x for x in [note, 'at ' + venue] if x])
    cur['matches'].append({'date': date, 'h': h.strip(), 'a': a.strip(), 'hd': hd or '', 'ad': ad or '',
                           'score': score, 'sc': sc.strip().strip(','), 'att': att, 'note': note.strip()})
# a later meeting of the same two teams inside one round is that round's replay
out, moved = [], {}
for r in rounds:
    seen, keep = set(), []
    for m in r['matches']:
        key = tuple(sorted([m['h'], m['a']]))
        if key in seen:
            moved.setdefault(r['name'] + ' Replay', []).append(m)
        else:
            seen.add(key); keep.append(m)
    r['matches'] = keep
    out.append(r)
    if r['name'] + ' Replay' in moved:
        extra = moved.pop(r['name'] + ' Replay')
        tgt = next((x for x in out if x['name'] == r['name'] + ' Replay'), None)
        if tgt: tgt['matches'].extend(extra)
        else: out.append({'name': r['name'] + ' Replay', 'matches': extra})
rounds = out
merged, idx = [], {}
for r in rounds:
    if r['name'] in idx:
        merged[idx[r['name']]]['matches'].extend(r['matches'])
    else:
        idx[r['name']] = len(merged); merged.append(r)
rounds = merged
json.dump(rounds, open('/workspace/site/data/facup2010.json','w'), indent=1)
print('rounds:', [(r['name'], len(r['matches'])) for r in rounds])
print('total:', sum(len(r['matches']) for r in rounds), 'unmatched:', len(unmatched))
for u in unmatched[:6]: print('  !', u)
