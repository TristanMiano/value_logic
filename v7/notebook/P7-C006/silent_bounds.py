"""Post-plan sandwich on integrated Bayes error using the same 40 draws.

With even n, fit on n-1, predict the last draw by majority. Except for
an n-way tie, the mean leave-one-out loss equals the empirical minimum.
In a tie, every leave-one-out vote is wrong.
"""
from pathlib import Path
import sys
from silent_read import np, REPS, SD, PAIRS, act, event, rhs, LABELS
from support import grade, table, meanrow


def bracket(y):
    # Average remaining test axes within fit.
    n=y.shape[1]
    assert n%2==0
    z=y.sum(1)
    lower=np.minimum(z,n-z)/n
    upper=lower+.5*(2*z==n)
    # Direct leave-one-out check, also proves the claimed relationship
    # in the executable evaluation, for every decision.
    check=((z[:,None]-y>n//2-1)!=y).mean(1)
    assert np.max(abs(check-upper))<1.e-10
    return np.array([a.reshape(2,-1,REPS,*a.shape[1:]).reshape(2,len(a)//2//REPS,-1).mean(-1)
                     for a in (lower,upper)])


def block(keys,hist,work,i,width,step):
    with np.load(work/f's{width}_{i}.npz') as ckpt:
        assert np.array_equal(keys,ckpt['keys'])
        p=[ckpt[f'p{j}_{step}'].astype(float) for j in range(6 if width else 2)]
    x,d=rhs(keys,hist)
    size=len(x)//2
    prng=np.random.default_rng([3261,width,int(keys[0])])
    delta=prng.normal(0,SD,size=(size,2*PAIRS,2,width or 1))
    delta=np.concatenate((delta,delta),0)
    y,_=act((x@p[0]+p[1])[:,None]+d[:,None]@delta,p)
    return np.stack([bracket(a) for a in event(y)])


def run(work,batch=12):
    with np.load(work/'records.npz') as f:
        keys,hist=f['keys'],f['gains']
    parts=[]
    values={}
    for age in (0,40,400,800):
        res=np.concatenate([block(keys[i:i+batch],hist[i:i+batch],work,i,16,age)
                            for i in range(0,len(keys),batch)],-1)
        for j,tag in enumerate(LABELS):
            for m,k in enumerate(('buy','vote')):
                lo,hi=res[m,:,j]
                values[age,tag,k]=(lo,hi)
                parts.append(dict(updates=age,target=tag,question=k,lower=lo.mean(),
                                  upper=hi.mean(),gap=(hi-lo).mean()))
    table(work,'silent_extra',parts)
    cases=[]
    for tag in LABELS:
        for k in ['buy','vote']:
            a=values[800,tag,k]
            b=values[0,tag,k]
            cases.append((tag+'_'+k+'_lo',a[0]-b[1],'>',0.))
            cases.append((tag+'_'+k+'_hi',a[1]-b[0],'<',0.))
    # The two directions diagnose growth or shrinkage of irreducible
    # error. Neither clearing is a possible inconclusive result.
    grade(work,'silent_moves',cases,keys)


if __name__=='__main__':
    run(Path(sys.argv[1]))
