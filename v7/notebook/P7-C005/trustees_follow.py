"""Exploratory genealogy and matched interventions on post-release inheritance."""
from trustees_grade import (Path,sys,np,IDS,CUT,AGE,SCHEMES,K,STEP,FINE,
                            POP,table,ndtr,DURATION)
from book import interval
from collections import defaultdict

NAMES=('observed','even','median','tape','forecast','none','continued')
AGES=(16,64,128,256)


def trace(work,n,i):
    with np.load(work/'trustee'/str(n)/f'{i}.npz') as f:
        w=f['record']
        roots=f['ancestor']
        assert tuple(f['names'])==SCHEMES
    assert (roots>=0).all() and (roots<POP).all()
    x=.8*w[...,K+1]  # reserve weight in the appointment adjustment
    b=.8*w[...,1]    # reserve weight in the forecast
    c=x+.8*w[...,K+3]
    sign=lambda y: (y>FINE).astype(int)-(y<-FINE).astype(int)
    for rule in NAMES:
        r=SCHEMES.index(rule)
        for t in AGES:
            j=AGE.index(t+DURATION)
            ix=roots[:,r,j]
            # ancestor at the end of the 256-generation second exposure
            def old(v):
                return np.take_along_axis(v[:,r,CUT],ix,axis=-1)
            y=b[:,r,j]+x[:,r,j]
            ancestry=sign(old(b)+old(x))
            buy=sign(y)
            start=old(x)
            ct=c[:,r,j]
            changes=(ct-old(c))/2
            z=x[:,r,j]-start-changes
            sd=.8*STEP*np.sqrt(t/2)
            base=b[:,r,j]+start+changes
            assert np.allclose(base+z,y,atol=1e-14,rtol=0.)
            parent=ancestry==0
            fresh=(buy!=0)&parent
            reset=y-start
            # Replace B0 by zero, F0 by C0 and/or split all increments
            # equally. The entire discretionary payoff history is invariant.
            # This argument fails for continued exposure (placebo only).
            neutral=ndtr((base-FINE)/sd)+ndtr((-base-FINE)/sd)
            m=(buy!=0).mean()
            same=(buy*ancestry==1).mean()
            flip=(buy*ancestry==-1).mean()
            assert abs(m-same-flip-fresh.mean())<1.e-13
            fields=dict(appointed=m,root_quiet=parent.mean(),new=fresh.mean(),
                    new_up=((buy==1)&parent).mean(),new_down=((buy==-1)&parent).mean(),
                    new_exact=(fresh&(sign(x[:,r,j])==buy)).mean(),
                    same=same,reversed=flip,expected_new=(parent*neutral).mean(),
                    remove_noise=(sign(base)!=0).mean(),remove_start=(sign(reset)!=0).mean(),
                    neither=(sign(b[:,r,j]+changes)!=0).mean(),
                    noise_only=(sign(z)!=0).mean(),
                    null_rate=2*ndtr(-FINE/sd),z_mean=z.mean()/sd,z2=(z*z).mean()/sd**2,
                    roots=np.mean([len(np.unique(a)) for a in ix]),
                    effect=m-(sign(base)!=0).mean(),
                    residual=fresh.mean()-(parent*neutral).mean())
            yield (rule,t),fields


def main(work):
    lines=[]
    details=[]
    tests=[]
    for n in (8,12):
        data=defaultdict(list)
        for i in IDS:
            for (rule,t),fields in trace(work,n,i):
                data[rule,t].append(fields)
                if t==256:
                    details.append(dict(n=n,rule=rule,i=i,**fields))
        for (rule,t),v in data.items():
            lines.append(dict(n=n,rule=rule,t=t,**{k:np.mean([a[k] for a in v]) for k in v[0]}))
            if rule in ('observed','even','continued') and t==256:
                for k in ('new','effect','residual','z2'):
                    tests.append(dict(n_board=n,rule=rule,stat=k,
                             **interval([a[k] for a in v],24)))
    table(work,'trust_descent',lines)
    table(work,'trust_descent_units',details)
    table(work,'trust_descent_intervals',tests)


if __name__=='__main__':
    main(Path(sys.argv[1]))
