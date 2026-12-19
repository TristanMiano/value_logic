"""Ask constituencies about the same physical intervention.
No operating choices are changed during a hypothetical measurement.
"""
from recheck import *
from support import Path,table,grade
import sys

Q=.25
PRICE=.01


def read(value,bits,positive=False):
    # One yes/no vote per bisection. Include rebates unless stated.
    lo=np.full_like(value,0. if positive else -2.)
    hi=np.full_like(value,2.)
    assert abs(value).max()<2
    for t in range(bits):
        mid=(lo+hi)*.5
        approve=value>mid
        lo=np.where(approve,mid,lo)
        hi=np.where(approve,hi,mid)
    return (hi+lo)*.5


def prices(p,env):
    w,U,F,D,bend=value_data(p,env)
    x=p[:,1]
    # Feasible change under the flat versus threshold pair. Include even
    # markets with zero supply or zero use.
    benefit=np.minimum(x*x,.96*U*F/w)
    m0=-.5*x*x
    # Matched alternatives can be calculated from service and expense alone.
    cliff=np.divide(w*benefit,U,out=np.zeros_like(U),where=(U>0))
    assert (cliff<=F+1.e-8).all()
    for r in [.25,.40,.50,.75,1.]:
        lost=F-(F-np.minimum(1.,r/Q)*cliff)
        assert np.max(abs(lost*U/w-benefit))<1.e-9
    # Responses at normal and severe supply changes.
    x2=x*x
    service=Q*x*D-Q**2*w*x2*bend
    many=x*D-w*x2*bend
    # In the matched pair ordinary ballots are computed from the *same*
    # exact utility to avoid transmitting roundoff.
    return x,m0,benefit,service,many


def line(label,A,H,wide,shock,exposure,scope,bits,method):
    # Two questions with exactly as many observations per question.
    # Group A has 1/4 of positions, other comparable quarters are equally
    # exposed to H. The mean exposure across all districts is one.
    a=exposure
    third=(a+(4-a)/3.)*.5
    small=A+a*H
    joint=Q*A+H
    test=.5*A+third*H
    ordinary=A+wide
    if method=='ordinary':
        # Linear extrapolation by total effect, assuming zero at zero.
        x=read(small,bits)
        y=read(ordinary,bits)
        est=(x-Q*y)/(1-Q)
        predicted=.5*est+(x-est)
    else:
        no=method=='censor'
        x=read(small,bits,no)
        y=read(joint,bits,no)
        b=a if method=='known' else 1.
        est=(x-b*y)/(1-b*Q)
        predicted=.5*est+((b+(4-b)/3.)*.5)*(y-Q*est)
    approve=est>PRICE
    v=abs(A-PRICE)*(approve!=(A>PRICE))
    paid=abs(test-PRICE)*((test>PRICE)!=(predicted>PRICE))
    return dict(task=label,design=scope,bits=bits,method=method,
            absolute=np.mean(abs(est-A)),wrong=np.mean(approve!=(A>PRICE)),
            loss=v.mean(),direct=(A>PRICE).mean(),chosen=approve.mean(),
            audit=np.mean(abs(predicted-test)),err=np.mean((test>PRICE)!=(predicted>PRICE)),
            price_loss=paid.mean(),opportunity=np.maximum(A-PRICE,0.).mean(),
            success=np.maximum(test-PRICE,0.).mean(),feasible=shock)


def inspect(seed,p,env):
    x,m0,b,s,t=prices(p,env)
    tr=np.random.default_rng(seed+460000)
    private=tr.choice([0.,.25,.5,.75,1.],len(x))*x*x
    feasible=((b==x*x)&(x>0)).mean()
    rows=[]
    for bits in [7,10,14]:
        for label,A,H,long in [('flat',m0+b,0.*s,0.*s),('cliff',m0,b,b),
                  ('ordinary',m0+private,s,t),('mixed',m0+private,.5*s+.5*b,.5*t+.5*b)]:
            for scope,a in [('equal',1.),('high',2.25),('low',.35)]:
                for method in ['ordinary','same','known','censor']:
                    rows.append(dict(index=seed,**line(label,A,H,long,feasible,a,scope,bits,method)))
    return rows


def unit(seed):
    dna=evolve(seed,16,20,20,np.array([3072]),1.)[-1]
    env=panels(seed+500000,512)[1]
    p=panel(dna,16,env)
    return inspect(seed,p,env)


def run(out,start,n,workers):
    from concurrent.futures import ProcessPoolExecutor
    import pandas as pd
    path=Path(out)
    path.mkdir(parents=True,exist_ok=True)
    units=np.arange(start,start+n)
    with ProcessPoolExecutor(max_workers=workers) as pool:
        rows=[v for z in pool.map(unit,units.tolist()) for v in z]
    z=pd.DataFrame(rows)
    z.to_csv(path/'all.csv',index=False)
    avg=z.drop(columns='index').groupby(['task','design','bits','method'],
                         sort=False).mean().reset_index()
    table(out,'ballot_match',avg.to_dict('records'))
    return z,units


if __name__=='__main__':run(sys.argv[1],*map(int,sys.argv[2:]))
