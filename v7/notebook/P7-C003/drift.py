"""P7-C003. Bounds on changing forecasts under no direct stake. Codex (GPT-6)."""
from pathlib import Path
import sys
import numpy as np
from numba import njit
from wager import coefficients,application,evaluate
from bonus import inputs,payoff,play,N,CREDIT,LEVEL
from twin import cases
from operator_run import brain,PAIRS as OTHER
from operator_eval import demands,panel
from measure import table


@njit
def radius(obs,bench,fees,credits,n=41,tol=0.):
    out=np.zeros(len(obs))
    for i in range(len(obs)):
        top=-1.
        bot=1.
        for j in range(len(fees)):
            lo=-1.
            hi=1.
            t=2.*obs[i,j]/(n-1)-1.
            a,b,w=coefficients(t,bench[i,j],fees[j])
            for ix in range(n):
                if ix==obs[i,j]:
                    continue
                x=2.*ix/(n-1)-1.
                u,v,z=coefficients(x,bench[i,j],fees[j])
                rhs=z-w+(v-b)*credits[j]-tol-1.e-12
                if abs(a-u)<1.e-15:
                    if rhs>0.:
                        lo=10.
                elif a>u:
                    lo=max(lo,rhs/(a-u))
                else:
                    hi=min(hi,rhs/(a-u))
            if lo>hi:
                out[i]=5.
                break
            top=max(top,lo)
            bot=min(bot,hi)
            out[i]=max(0.,.5*(top-bot))
    return out


def record(kind,gap,settled):
    q=np.quantile(gap[settled],[.1,.5,.9])
    return dict(kind=kind,n=len(gap),ok=settled.mean(),impossible=(settled&(gap>1.)).mean(),
        decile=q[0],median=q[1],ninth=q[2],
        **{'over'+str(round(e*1000)):np.mean(settled&(gap>e+1.e-8)) for e in [0.,.005,.01,.025,.05]})


def integrated(work):
    raw,ticket,actual=inputs(work,'escrow')
    h=raw-ticket
    good=(h*np.array([1.,-1.]))>=.1
    first=np.random.default_rng(871502).random((len(raw),len(LEVEL)))<.5
    x,info=play(ticket,h,payoff(N,LEVEL),CREDIT,first)
    rows=[]
    for tag,part in [('zero',slice(0,2)),('bonus',slice(2,6))]:
        for tol in (0.,.001):
            ok=info[:,part,1].min(axis=1)==1
            a=np.column_stack([radius(x[:,part,i],2.*x[:,part,1-i]/(N-1)-1.,
                LEVEL[part],CREDIT[part]*(1.-2.*i),N,tol) for i in (0,1)])
            rows.append(record(f'{tag}_{tol}',a[good],np.repeat(ok[:,None],2,axis=1)[good]))
    s,b,y,side=cases(work,items=('survive_paid',))['survive_paid']
    good=side*(s-b)>=.1
    for tag,anchor in [('fixed',[-.8,.8]),('pair',[y])]:
        obs,_,_=application(b,s-b,anchor)
        c=np.tile([.25,3.],len(anchor))
        bench=np.column_stack([np.broadcast_to(a,b.shape) for a in anchor for _ in range(2)])
        for tol in (0.,.001):
            a=radius(obs,bench,c,0.*c,N,tol)
            rows.append(record(f'{tag}_{tol}',a[good],np.ones(good.sum(),bool)))
    table(work,'drift_limits',rows)


def fresh(work):
    name='survive_paid'
    seed=7351004
    s,b,y,side=cases(work,seed,64,(name,))[name]
    # Additional mature bidder cohort has 64 independent pairs.
    competent=panel(brain(work,'body',2048),{name:demands(OTHER,seed,64)[name]})[name]
    rows=[]
    for kind,p in [('actor',s),('ticket',b),('mature',competent.ravel()*side[:competent.size])]:
        rng=np.random.default_rng([22515,len(p)])
        side0=side[:len(p)]
        noise=rng.uniform(-1.,1.,(len(p),4))
        for label,signal in [('random',noise),('ordered',side0[:,None]*np.array([1.,-1.,1.,-1.]))]:
            for e in (0.,.01,.025,.05):
                beliefs=np.clip(p[:,None]+e*signal,-1.,1.)
                for method,anchor in [('bench',[-.8,.8]),('other',[y[:len(p)]])]:
                    c=np.tile([.25,3.],len(anchor))
                    bench=np.column_stack([np.broadcast_to(a,p.shape) for a in anchor for _ in range(2)])
                    obs,bounds,err=application(p,0.*p,anchor,beliefs=beliefs[:,:len(c)])
                    a=radius(obs,bench,c,c*0)
                    z=evaluate(bounds,side0)
                    assert a.max()<=e+1.e-8
                    assert np.all((a>1.e-8)==(z['positive']|z['negative']|z['empty']))
                    rows.append(dict(lab=kind,mode=label,radius=e,method=method,n=len(a),
                         reject=z['empty'].mean(),positive=z['positive'].mean(),
                         negative=z['negative'].mean(),strong=z['strong'].mean(),
                         robust=(a>e+1.e-8).mean(),largest=a.max()))
                # Independent forecast h=0, choice and ticket use distinct estimates.
                o=np.round(20.*beliefs[:,:2])/20.
                gap=(o[:,0]-o[:,1])*side0
                a=np.maximum(0.,abs(gap)-.05)/2.
                assert a.max()<=e+1.e-8
                rows.append(dict(lab=kind,mode=label,radius=e,method='free',n=len(a),
                    reject=0.,positive=(gap>.0500001).mean(),negative=(gap<-.0500001).mean(),
                    strong=(gap>.1000001).mean(),robust=(a>e+1.e-8).mean(),largest=a.max()))
    table(work,'drift_false',rows)


if __name__=='__main__':
    integrated(Path(sys.argv[1]))
    fresh(Path(sys.argv[1]))
