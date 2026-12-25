import json, re

p = '/workspace/site/build.py'
s = open(p).read()
assert 'CAF_BLOCK' not in s

block = '''
# CAF_BLOCK
import json as _cafj
_CAF_CFGS = _cafj.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'scripts', '_caf_cfgs.json')))
for _c in _CAF_CFGS:
    d2_caf(_c)
'''
anchor = 'if __name__ == "__main__":'
s = s.replace(anchor, block + '\n' + anchor, 1)

NAMES = {2011: '2011', 2012: '2012', 2013: '2013', 2014: '2014', 2015: '2015', 2016: '2016',
         2017: '2017', 2018: '2018', 2019: '2018/19', 2020: '2019/20', 2021: '2020/21',
         2022: '2021/22', 2023: '2022/23'}
LABELS = {2011: '2010/11', 2012: '2011/12', 2013: '2012/13', 2014: '2013/14', 2015: '2014/15',
          2016: '2015/16', 2017: '2016/17', 2018: '2017/18', 2019: '2018/19', 2020: '2019/20',
          2021: '2020/21', 2022: '2021/22', 2023: '2022/23'}
cfgs = {c['file']: c for c in json.load(open('/workspace/site/scripts/_caf_cfgs.json'))}
for y, nm in NAMES.items():
    c = cfgs['cafcl%d.json' % y]
    old = '  ("CAF Champions League %d", "Africa", "In build", "mapped", ""),' % y
    if old not in s:
        print('MISSING card for', y)
        continue
    new = ('  ("CAF Champions League %s", "Africa", "%s &#183; every tie", "open", "c/caf-champions-league-%s.html"),'
           % (nm, c['facts'][0][1].replace('&#233;', 'e').replace('é', '&#233;'), LABELS[y].replace('/', '-')))
    s = s.replace(old, new, 1)
open(p, 'w').write(s)
print('block added, cards rewritten')
