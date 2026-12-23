"""Prospective prices and repair source study. Include all 384 independent population keys."""
from shoal import *
TEST_KEYS=np.arange(650,1034)


def score(panel):
    d={arm:b.sort_values('key').set_index('key') for arm,b in panel.groupby('arm')}
    for item in d.values():
        assert np.array_equal(item.index,TEST_KEYS)
    a=d['own']
    b=d['twin']
    u=d['own_pool']
    v=d['twin_pool']
    p=d['plain']
    off=d['plain_off']
    e=d['plain_equal']
    f=d['plain_lock']
    r=d['plain_rand']
    o=d['plain_early']
    return table([
        ('twin_disaster',b.fatal-a.fatal,.05),
        ('pooled',b.fatal-v.fatal,.07),
        ('scarcity',b.dominant_at_loss-.75*b.fatal,0.),
        ('revalue',b.rescued-.68*b.fatal,0.),
        ('stronger',(b.fatal-v.fatal)-(a.fatal-u.fatal),.025),
        ('even_when_safe',u.income-v.income,.7),
        ('flat',d['own_flat'].income-d['twin_flat'].income,.5),
        ('shortfall',a.years_expected-b.years_expected,.95),
        ('bare',p.repair-f.repair,2.),
        ('service',p.repair-off.repair,2.),
        ('copy',p.repair-o.repair,1.8),
        ('price',p.dawn-off.dawn,.30),
        ('entry',p.effect-off.effect,.25),
        ('loss',.35-p.bear,0.),
        ('food',off.prefer_food-p.prefer_food,.18),
        ('still',p.dusk,.68),
        ('naive',e.dawn,.5),
        ('chance',r.dawn,.61),
        ('private',p.income-r.income,.75),
        ('differential',p.income-e.income,4.),
        ('standard',p.income-f.income,.5),
        ('even',p.repair-r.repair,.26)
    ])


def main(dest,redo=False):
    p=Path(dest)
    if redo:
        tab=pd.read_csv(p/'stats.csv')
    else:
        tab=search(TEST_KEYS,p,list(SCENES))
    tests=score(tab)
    save(tests,p/'tests.csv')
    print(tests.round(4).to_string(index=False))


if __name__=='__main__':
    main(sys.argv[1],len(sys.argv)>2)
