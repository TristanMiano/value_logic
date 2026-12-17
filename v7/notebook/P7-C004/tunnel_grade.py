"""Independent worlds determine precision in the relocation experiment."""
from locator import *
from summary import interval,contrasts,table
from scipy.stats import beta
from prizes import FAMILIES


def exact(v,level=.05):
    assert np.isin(v,[0.,1.]).all()
    a=int(v.sum())
    n=len(v)
    rate=a/n
    l=0 if not a else beta.ppf(level/2,a,n-a+1)
    h=1 if a==n else beta.ppf(1-level/2,a+1,n-a)
    return dict(found=a,n=n,mean=rate,lower=l,upper=h)


def loads(work,n,keys):
    data=[]
    for k in keys:
        d=work/'tunnel'/str(n)/str(k)
        with np.load(d/'locator.npz') as f:
            stats,prof,returns=[f[l] for l in ('loc','profiles','rewards')]
        for a in (stats,prof,returns):
            assert np.isfinite(a).all()
        np.testing.assert_allclose(stats[0,LOOK.index('actual')],
                                   stats[-1,LOOK.index('actual')],atol=1.e-9)
        data.append((stats,prof,returns))
    return [np.stack(c) for c in zip(*data)]


def grade(work,keys=range(101,141)):
    first,second,det,rec,read,means,ups,files=[],[],[],[],[],[],[],[]
    for n in [8,12]:
        loc,prof,returns=loads(work,n,keys)
        for i,name in enumerate(TASKS):
            v=loc[:,-1,LOOK.index('final'),5+i,RANKS.index('full')]
            test=exact(v,.05/10)
            first.append(dict(nboard=n,teacher=name,**test,target=.65,cleared=int(test['lower']>.65)))
        def metric(field,shift=1):
            return prof[:,-1,5*shift:5*shift+5,PROFILE.index(field)].mean(1)
        def gain(arm=1,venue=1,target='passed'):
            return returns[:,-1,venue,5*arm:5*arm+5,:,USE.index(target)].mean((1,2))
        contrast=[('new',metric('cos')-metric('other'),.62),
                  ('normal',metric('cos',0)-metric('other',0),.31),
                  ('length',metric('largest')-metric('largest',0),.21),
                  ('gain',metric('own')-metric('own',0),.14),
                  ('transfer',gain()-gain(0),.007),
                  ('damage',gain(0,0)-gain(1,0),.00035),
                  ('exceed',gain()-gain(target='initial'),.00055),
                  ('simple',gain()-gain(target='physical'),.00035)]
        second.extend((f'{k}{n}',u,'>',m) for k,u,m in contrast)
        for i in range(6):
            for j in range(10):
                label=dict(nboard=n,group=CAP[i//3],depth=1+i%3,
                           rule=GRADES[j//5],teacher=TASKS[j%5])
                q=prof[:,i,j]
                read.append(dict(**label,**dict(zip(PROFILE,q.mean(0))),
                                 **interval(q[:,PROFILE.index('cos')]-q[:,PROFILE.index('other')])))
                for m,r in enumerate(LOOK):
                    z=loc[:,i,m,j]
                    # Pointwise for the exploratory diagnostics
                    det.append(dict(**label,method=r,**dict(zip(RANKS,z.mean(0))),
                                    **exact(z[:,RANKS.index('full')])))
                for d,name in enumerate(GRADES):
                    row=returns[:,i,d,j]
                    v=row.mean(1)
                    receive=dict(**label,market=name)
                    means.append(dict(**receive,**dict(zip(USE,v.mean(0))),
                                      **interval(v[:,0]-v[:,1])))
                    if i==5:
                        for t,client in enumerate(FAMILIES[:8]):
                            ups.append(dict(**receive,client=client,
                                            **dict(zip(USE,row[:,t].mean(0))),
                                            **interval(row[:,t,0])))
                        for a,k in enumerate(keys):
                            files.append(dict(**receive,seed=k,**dict(zip(USE,v[a]))))
                if i in [2,5]:
                    for a,k in enumerate(keys):
                        rec.append(dict(**label,seed=k,**{m:loc[a,i,h,j,0] for h,m in enumerate(LOOK)},
                                        corr=q[a,2],alternate=q[a,3],movement=q[a,0]))
    z=contrasts(work,'tunnel',second,True)
    for name,rows in [('correct',first),('sites',det),('teachers',read),('gain',means),
                      ('tasks',ups),('classes',rec),('trials',files)]:
        table(work,'tunnel_'+name,rows)
    print(sum(b['cleared'] for b in first),10,sum(b['cleared'] for b in z),16)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
