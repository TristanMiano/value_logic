"""Price intervals for strictly voluntary renewal and conditional coordinated release."""
from incumbent import *
from tunnel_grade import exact
from summary import table,interval

PRESSURE=.08
DUE=.0003
CHANGE=.002
KEYS=list(range(401,437))


def install(pay,match,menu):
    ids=MENU[menu]
    net=pay.mean((0,1))-PRESSURE*(1.-match.mean(0).diagonal())
    return int(ids[net[ids].argmax()])


def prices(pay,match,chosen):
    # For every possible deviation collect intercept and slope of the
    # incumbent advantage. Intersect the half-lines of strict improvement.
    rivals=[i for i in MENU['open'] if i!=chosen]
    base=pay[:,chosen]-DUE
    gap=base[:,None]-pay[:,rivals]
    now=match[chosen,chosen]
    slope=now-np.stack((match[rivals,chosen],match[chosen,rivals]))
    lo,hi=0.,np.inf
    for a,b in zip(gap.flatten(),slope.flatten()):
        if b>0:
            lo=max(lo,-a/b)
        elif b<0:
            hi=min(hi,-a/b)
        elif a<=0:
            return np.inf,-np.inf
    return lo,hi


def grade(work):
    records,events,summary=[],[],[]
    for n in (8,12):
        pilots=[np.stack(q) for q in zip(*load(work,n,range(1,5)))]
        pay,match,_=[np.stack(q) for q in zip(*load(work,n,KEYS))]
        chosen=install(*pilots[:2],'neural')
        direct=install(*pilots[:2],'open')
        assert chosen==(4 if n==8 else 7) and direct==11
        stats=renew(pay,match,'open',chosen,PRESSURE)
        def task(j):
            return pay[:,:,j].mean(1)
        def social(j):
            return task(j)-PRESSURE*(1.-match[:,j,j])
        before=pay[:,:,chosen]-DUE-PRESSURE*(1.-match[:,chosen,chosen,None])
        after=pay[:,:,direct]-CHANGE
        diff=after-before
        consent=(diff>0.).all(1)
        steps=stats[:,0]>0
        switched=steps&consent
        for test,values,target in [('founder',social(chosen)>social(3),.60),
                                ('depends',stats[:,7],.55),('reform',switched,.55)]:
            iv=exact(values,.05/6)
            events.append(dict(nboard=n,test=test,**iv,target=target,cleared=int(iv['lower']>target)))
        bands=np.array([prices(y,m,chosen) for y,m in zip(pay,match)])
        for p in COSTS[1:]:
            strict=(bands[:,0]<p)&(bands[:,1]>p)
            np.testing.assert_array_equal(strict,renew(pay,match,'open',chosen,p)[:,0])
        old=pay[:,:,chosen].mean(1)
        items=dict(benefit=social(chosen)-social(3),sacrifice=task(3)-old,
                   public=social(direct)-social(chosen),match=match[:,chosen,chosen],
                   renew=steps,refused=stats[:,6],conditional=consent,both=switched,
                   saving=diff.mean(1)*switched,worst=diff.min(1),net=diff.mean(1))
        for j,k in enumerate(KEYS):
            l,r=bands[j]
            records.append(dict(nboard=n,world=k,program=CHOICES[chosen],early=CHOICES[direct],
                          **{t:x[j] for t,x in items.items()},exists=int(l<r),
                          low=l if l<r else '',high=r if l<r and np.isfinite(r) else ''))
        for tag,values in items.items():
            summary.append(dict(nboard=n,measure=tag,**interval(values.astype(float))))
    table(work,'commission',events)
    table(work,'commission_units',records)
    table(work,'commission_prices',summary)
    print(sum(t['cleared'] for t in events),6)


if __name__=='__main__':
    grade(Path(sys.argv[1]))
