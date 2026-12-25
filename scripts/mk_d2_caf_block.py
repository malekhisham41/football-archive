import json, os, re

SEASONS = [
    (2011, '2010/11', '2011'), (2012, '2011/12', '2012'), (2013, '2012/13', '2013'),
    (2014, '2013/14', '2014'), (2015, '2014/15', '2015'), (2016, '2015/16', '2016'),
    (2017, '2016/17', '2017'), (2018, '2017/18', '2018'), (2019, '2018/19', '2018/19'),
    (2020, '2019/20', '2019/20'), (2021, '2020/21', '2020/21'), (2022, '2021/22', '2021/22'),
    (2023, '2022/23', '2022/23'),
]

ORDER = ['Preliminary Round', 'First Round', 'Second Round', 'GROUP', 'Quarter-Finals', 'Semifinals']
TITLES = {'Preliminary Round': 'Preliminary round', 'First Round': 'First round',
          'Second Round': 'Second round', 'Quarter-Finals': 'Quarter-finals', 'Semifinals': 'Semi-finals'}

SPECIAL = {
    2014: 'ES Sétif',        # 3-3, away goals
    2019: 'Espérance (Tunis)',  # second leg awarded
}


def winner_of(t):
    if t['agg'] == 'bye' or not t['l1']:
        return None
    if not t['l2']:
        a, b = [int(x) for x in t['l1'].split('-')]
        return t['h'] if a > b else t['a']
    legs = [t['l1'], t['l2']] if t['l2'] else [t['l1']]
    tot_h = tot_a = 0
    away_a = away_h = 0
    for k, sc in enumerate(legs):
        if sc == 'w/o':
            return None
        a, b = [int(x) for x in sc.split('-')]
        tot_h += a
        tot_a += b
        if k == 0:
            away_a += b
        else:
            away_h += a
    if tot_h > tot_a:
        return t['h']
    if tot_a > tot_h:
        return t['a']
    if 'penalties' in t['note']:
        return None
    return t['a'] if away_a > away_h else t['h']


def build_cfgs():
    out = []
    for year, label, edition in SEASONS:
        d = json.load(open('/workspace/site/data/cafcl%d.json' % year))
        fr = [r for r in d['rounds'] if r['name'] == 'Final'][0]
        t = fr['ties'][0]
        w = SPECIAL.get(year) or winner_of(t)
        loser = t['a'] if w == t['h'] else t['h']
        if t['l2']:
            hh = sum(int(x.split('-')[0]) for x in [t['l1'], t['l2']])
            aa = sum(int(x.split('-')[1]) for x in [t['l1'], t['l2']])
            if w == t['h']:
                disp = '%d-%d' % (hh, aa)
            else:
                disp = '%d-%d' % (aa, hh)
            final_line = '%s on aggregate' % disp
            lede = ('%s won the %s CAF Champions League %s on aggregate against %s, after %s in the first leg '
                    'and %s in the second.' % (w, edition, disp, loser, t['l1'], t['l2']))
        else:
            a, b = [int(x) for x in t['l1'].split('-')]
            disp = t['l1'] if w == t['h'] else '%d-%d' % (b, a)
            final_line = disp
            lede = '%s won the %s CAF Champions League %s against %s.' % (w, edition, disp, loser)
        if year == 2014:
            lede += (' The tie finished 3&#8211;3 and ES S&#233;tif took it on away goals, having scored twice in Kinshasa.')
        if year == 2019:
            lede = ('Esp&#233;rance won the 2018/19 CAF Champions League after the second leg of the final in Tunis was '
                    'abandoned at 1&#8211;0 to them when Wydad walked off in protest at a disallowed goal, and CAF&#8217;s '
                    'disciplinary board later declared Esp&#233;rance winners of the leg and the tie.')
        if 'penalties' in t['note']:
            lede += ' The tie was decided on penalties.'
        ties = sum(len(r['ties']) for r in d['rounds'])
        venue = fr.get('venue') or ''
        out.append(dict(
            file='cafcl%d.json' % year, out='caf-champions-league-%s.html' % label.replace('/', '-'),
            season_page='season-%s.html' % label.replace('/', '-'), season_label=label,
            page_title='CAF Champions League %s — Anno Zero' % edition,
            foot_src='Every tie and date from the RSSSF archive of the African club competitions %d.' % year,
            kicker='Africa &#183; CAF Champions League', title='CAF Champions<br>League',
            sub='%s edition &#183; every tie from the preliminary round to the final' % edition,
            facts=[('Winner', w), ('Final', final_line), ('Ties', str(ties)), ('Edition', edition)],
            final_meta=(fr['meta'] + (' &#183; ' + venue if venue else '')),
            lede=lede, titles=TITLES, order=ORDER,
            note=('Every tie of the competition, both legs with the aggregate and the dates, and the group stage with '
                  'all its matches and tables. Where the source marks a tie as won on away goals, on penalties, by '
                  'walkover or by an awarded score, the page says so. Not carried: goalscorers, lineups, attendances and video.'),
            src=('Every result, table and date from the RSSSF archive of the African club competitions %d. Single source: '
                 'no second archive was found to check it against, so figures here rest on that one file.' % year),
        ))
    return out


def main():
    cfgs = build_cfgs()
    js = '/workspace/site/scripts/_caf_cfgs.json'
    json.dump(cfgs, open(js, 'w'), ensure_ascii=False)
    for c in cfgs:
        print(c['out'], '|', c['facts'][0][1], '|', c['facts'][1][1])
    print(len(cfgs), 'configs')


if __name__ == '__main__':
    main()
