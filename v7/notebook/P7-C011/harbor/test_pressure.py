"""Prospective inference tests in fresh artificial harbors."""
from robust import *
from scipy.stats import t as student

KEYS=np.arange(11001,11513)
TRAIN=np.arange(200,520)
GALLERY={**OPTIONS,
         'new_law':dict(design='sharp'),
         'new_short':dict(N=512,stages=4,fresh=True),
         'double':dict(k=24,attempts=132)}


def intervals(tests):
    rows=[]
    m=len(tests)
    for name,x,target in tests:
        x=np.asarray(x)
        n=x.size
        assert np.all(np.isfinite(x))
        deviation=x.std(ddof=1)
        mean=x.mean()
        radius=student.isf(.025/m,n-1)*deviation/n**.5
        rows.append((name,n,mean,deviation,mean-radius,mean+radius,target,int(mean-radius>target)))
    return pd.DataFrame(rows,columns='name n mean sd low high target pass_test'.split())


def score(d):
    q={k:a.set_index("key").sort_index() for k,a in d.groupby("case")}
    assert all(np.array_equal(a.index,KEYS) for a in q.values())
    m,h,l,r,w,g,a,f,c,b,z,x,wide,big=[q[k] for k in
       ['long','hostile','ledger','split','short','coarse','one','fine','capacity','blur','blank','new_short','new_law','double']]
    return intervals([
        ('raw',m.hit-m.raw,.110),
        ('rank',.0002-(m.actual-m.hit),0.),
        ('direction',m.hit-m.late,.020),
        ('opposition',h.hit-h.raw,.29),
        ('aligned',.0001-(z.hit-z.raw).abs(),0.),
        ('rise',m.hit-a.hit,.035),
        ('decimals',f.hit-g.hit,.022),
        ('read',.001-l.direct+l.hit,0.),
        ('fresh',.004-r.direct+r.hit,0.),
        ('split_pressure',r.hit-r.late,.060),
        ('storage',r.joint-r.brier_price,.010),
        ('regularize',r.brier_fit-r.joint,.030),
        ('signed',.0001-m.brier_fit,0.),
        ('calibrate',r.brier_prior-r.interview256,.014),
        ('weak',b.interview64-b.brier_prior,.008),
        ('alternative',w.joint-w.ml_trees,.010),
        ('paper',w.brier_price-w.ml_trees,.0015),
        ('all',m.brier_prior-m.brier_price,.022),
        ('anticipated',.0005-m.brier_price,0.),
        ('demand',r.pay_price-r.pay_prior,.009),
        ('single',r.choose_price-r.choose_prior,.11),
        ('labels',m.interview256-m.ml_trees,.001),
        ('saturation',c.brier_fit-c.brier_price,.010),
        ('interview',m.interview64-m.interview1024,.006),
        ('error',.001-m.original_error,0.),
        ('new',x.hit-x.raw,.095),
        ('new_joint',x.brier_prior-x.interview256,.015),
        ('more_classes',.001-big.actual+big.hit,0.),
        ('different',wide.hit-wide.raw,.13)
    ])


def report(d,dest):
    info=score(d)
    dest=Path(dest)
    dest.mkdir(exist_ok=True,parents=True)
    by=['case']
    for marker,cols in [('laws',by),('attitudes',['case','origin'])]:
        t=d.drop(columns='key').groupby(cols).mean().reset_index()
        t.to_csv(dest/(marker+'.csv'),index=False,lineterminator='\n',float_format='%.11g')
    info.to_csv(dest/'tests.csv',index=False,lineterminator='\n',float_format='%.11g')
    keep=['key','case','origin','hit','actual','raw','direct','late','joint','brier_fit',
          'brier_price','interview64','interview256','interview1024','brier_prior',
          'ml_trees','pay_price','pay_prior','choose_price','choose_prior','original_error']
    d[keep].to_csv(dest/'outcomes.csv',index=False,lineterminator='\n',float_format='%.11g')
    print(info.round(6).to_string(index=False))


if __name__=='__main__':
    dest=Path(sys.argv[1])
    dest.mkdir(exist_ok=True,parents=True)
    if len(sys.argv)>2:
        d=pd.read_csv(dest/'all.csv')
    else:
        d=whole(KEYS,TRAIN,GALLERY)
        d.to_csv(dest/'all.csv',index=False,lineterminator='\n')
    report(d,dest)
