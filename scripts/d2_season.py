"""Parse one season of the 2010/11 - 2019/20 decade into the JSON files the builders read.

usage: python3 scripts/d2_season.py 2010-11
"""
import json, os, sys
import d2parse as P
import d2euro as E

DATA = '/workspace/site/data'


def save(obj, name):
    json.dump(obj, open(os.path.join(DATA, name), 'w'), indent=1, ensure_ascii=False)
    print('wrote', name)


def season_parts(arg):
    a, b = arg.split('-')
    y1 = int(a)
    y2 = y1 + 1 if len(b) == 2 else int(b)
    return y1, y2


def main(arg):
    y1, y2 = season_parts(arg)
    lab = f'{y1}/{str(y2)[2:]}'
    Y = str(y2)

    # Premier League
    pl = P.pl_parse('eng' + Y)
    save(pl, f'pl{Y}.json')
    save(pl['table'], f'pl{Y}_table.json')
    res = P.pl_results_from_grid(pl['grid']) if pl.get('grid') else P.pl_results_from_rounds(pl['rounds'])
    calc, bad = P.check_table(pl['table'], res, 'PL')
    print('  PL table check:', len(bad), 'mismatches', bad[:3])

    # La Liga
    try:
        es = P.es_parse('span' + Y, {'Madrid': 'Real Madrid CF', 'Atletico': 'Atlético de Madrid',
                                     'Deportivo': 'RC Deportivo (La Coruña)',
                                     'Alavés': 'Deportivo Alavés (Vitoria)',
                                     'Alaves': 'Deportivo Alavés (Vitoria)',
                                     'Dep. La Coruña': 'RC Deportivo (La Coruña)'})
        save(es, f'es{y1}-{str(y2)[2:]}.json')
        r = [(m['h'], m['a'], m['hg'], m['ag']) for x in es['rounds'] for m in x['matches']]
        _, bad = P.check_table(es['table'], r, 'ES')
        print('  ES table check:', len(bad), 'mismatches', bad[:3])
    except Exception as e:
        print('  ES failed:', e)

    # Egyptian Premier League
    try:
        eg = P.eg_parse('egy' + Y)
        save(eg, f'eg{y1}-{str(y2)[2:]}.json')
        if eg['rounds']:
            r = [(m['h'], m['a'], m['hs'], m['as_']) for x in eg['rounds'] for m in x['matches']]
            _, bad = P.check_table(eg['table'], r, 'EG')
            print('  EG table check:', len(bad), 'mismatches', bad[:3])
        else:
            print('  EG: table only, no results in source')
    except Exception as e:
        print('  EG failed:', e)

    # FA Cup and League Cup
    for nm, start, stop, out in (('FA Cup', r'^FA Cup$', [r'^League Cup$'], f'facup{Y}.json'),
                                 ('League Cup', r'^League Cup$', [r'^Championship$', r'^Division 1$'], f'leagcup{Y}.json')):
        try:
            d = P.cup_parse('eng' + Y, start, stop)
            save(d, out)
            print(' ', nm, len(d), 'rounds,', sum(len(x.get('matches', [])) + sum(len(l['matches']) for l in x.get('legs', [])) for x in d), 'matches')
        except Exception as e:
            print(' ', nm, 'failed:', e)

    # Copa del Rey
    try:
        d = P.cup_parse('span' + Y, r'^Copa del Rey$', [r'^Segunda'], 'utf-8')
        save(d, f'copadelrey{y1}-{str(y2)[2:]}.json')
        print('  Copa', len(d), 'rounds')
    except Exception as e:
        print('  Copa failed:', e)

    # Champions League and Europa League
    try:
        cl = E.ec_parse('ec' + str(y1) + str(y2)[2:], r'^UEFA Champions League \d{4}-\d{2}$',
                        r'^Europa League \d{4}-\d{2}$')
        save(cl, f'cl{Y}.json')
        print('  CL', [(r['name'], len(r['ties'])) for r in cl['rounds']], 'groups', len(cl['groups']),
              'bad', E.check_groups(cl['groups'])[:2])
    except Exception as e:
        print('  CL failed:', e)
    try:
        el = E.ec_parse('ec' + str(y1) + str(y2)[2:], r'^Europa League \d{4}-\d{2}$',
                        r'^(Europa League \d{4}-\d{2} \||Super Cup|Europa League 20\d\d/\d\d \|)')
        save(el, f'europa{Y}.json')
        print('  EL', [(r['name'], len(r['ties'])) for r in el['rounds']], 'groups', len(el['groups']),
              'bad', E.check_groups(el['groups'])[:2])
    except Exception as e:
        print('  EL failed:', e)


if __name__ == '__main__':
    main(sys.argv[1])
