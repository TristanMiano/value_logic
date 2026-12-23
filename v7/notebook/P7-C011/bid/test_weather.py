"""Purchased future review with a different worker today."""
from weather import *
from test_markets import intervals
KEYS=np.arange(121701,121893)


def tests(w):
    a,b,c=[w[w.name==q].set_index('key').sort_index() for q in ['flat','storms','switch']]
    assert all(np.array_equal(t.index,KEYS) for t in (a,b,c))
    no_positive=(a.review>0)&(a.stay<=0)&(a.job<=0)&(a.end1<=0)&(a.end2<=0)
    return intervals([
        ('share_v',a.review>0,.55),
        ('share_oppose',no_positive,.35),
        ('separate',a.paid-a.tied,.002),
        ('cost',a.lost,.0007),
        ('orig',a.benefit,.0018),
        ('share_replaced',(a.paid<=a.fix+1.e-10),.90),
        ('share_respond',(a.shadow*1.==0.),.90),
        ('share_storms',b.review>0,.55),
        ('share_switch',c.review>0,.38),
        ('back',b.benefit-a.benefit,.001),
        ('share_variable',c.end1!=c.end2,.73),
        ('share_beat',c.paid>c.fix+1.e-10,.11),
        ('share_remove',c.paid<=c.learn+1.e-10,.93),
        ('learn',c.learn-c.fix,.00012),
        ('chance',a.coin-a.fix,.00004),
        ('state',b.learn-b.coin,.00006),
        ('priority',a.unlimited-a.paid,.035),
        ('program',b.unlimited-b.learn,.035)
    ])


def report(d,dest):
    t=tests(d)
    print(t.round(6).to_string(index=False))
    dest=Path(dest)
    dest.mkdir(exist_ok=True,parents=True)
    for name,x in [('cases',d),('tests',t),('means',preview(d).reset_index())]:
        x.to_csv(dest/('authority_'+name+'.csv'),index=False,lineterminator='\n',float_format='%.11g')


if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as pool:
        d=pd.concat(list(pool.map(panel_weather,KEYS.reshape(24,-1))),ignore_index=True)
    report(d,sys.argv[1])
