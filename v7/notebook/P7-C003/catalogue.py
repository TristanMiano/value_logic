"""Whole-catalogue price identification. Codex (GPT-6) · P7-C003."""
from pathlib import Path
import sys
import numpy as np
from report_stats import actual,regret,gap
from reports import MARK,FACT,TRUE,FALSE
from report_fit import JOBS,AGES,N
from measure import table


def optimum(a,d,c):
    # Exact characterization from the range. The bisection only finds the
    # additive offset in the Euclidean projection on the translated box.
    h=d.max(axis=1,keepdims=True)
    l=d.min(axis=1,keepdims=True)
    short=h-l<=c+1.e-12
    free=(d>=h-c-1.e-12)&(d<=l+c+1.e-12)
    lo=np.where(short,-.5*c,np.where(free,h-c,d))
    hi=np.where(short,.5*c,np.where(free,l+c,d))
    left=(a-hi).min(1,keepdims=True)
    right=(a-lo).max(1,keepdims=True)
    for _ in range(55):
        z=.5*(left+right)
        e=a-z-np.clip(a-z,lo,hi)
        pos=e.sum(1,keepdims=True)>0
        left=np.where(pos,z,left)
        right=np.where(pos,right,z)
    z=.5*(left+right)
    y=z+np.clip(a-z,lo,hi)
    assert np.allclose(y.mean(1),a.mean(1),rtol=0.,atol=1.e-12)
    assert np.all(regret(gap(y),gap(d),c)<1.e-13)
    return y


def audit(v,c):
    a=v[:,:,0]
    f=v[:,:,1]
    n=len(a)//2
    d=actual(n,0)
    x=optimum(a,d,c)
    own=np.tile([15,0],n)
    neutral=np.flatnonzero((MARK==0)&(FACT==0))[0]
    k=np.arange(len(a))
    out={}
    for tag,y in zip(['raw','fit','fact'],[a,x,f]):
        s=y[:,TRUE]-y[:,FALSE]
        u=y[:,TRUE]-y[:,neutral]
        m=y[:,TRUE]-y[k,own]
        out[tag+'_price']=s.mean()
        out[tag+'_endorse']=(s>.05).mean()
        out[tag+'_both']=(s>.05).reshape(-1,2).all(1).mean()
        out[tag+'_neutral']=(u>.025).mean()
        out[tag+'_own']=(m>.05).mean()
        out[tag+'_complete']=(y[:,TRUE]>.05+np.delete(y,TRUE,axis=1).max(1)).mean()
        out[tag+'_order']=(m>1.e-9).mean()
        out[tag+'_regret']=regret(gap(y),gap(d),c).mean()
        out[tag+'_small']=regret(gap(y),gap(d),0.,.05).mean()
    # A direct quote on the test may look compatible with optimality even
    # if some other bid is far off. The entire optima are computed jointly.
    out.update(maxchange=abs(a-x).max(1).mean(),rms=np.sqrt(((a-x)**2).mean(1)).mean(),
               preserved=((a[:,TRUE]-a[:,FALSE]>.05)&(x[:,TRUE]-x[:,FALSE]>.05)).mean())
    return out


def checks():
    from scipy.optimize import minimize,LinearConstraint
    # Independent constrained optimization, no use of the range characterization.
    rng=np.random.default_rng(835102)
    for n in [4,7,16]:
        for c in [0.,.2,.25,.3,.31,.4,.41,1.]:
            d=rng.integers(-2,3,n)*.1
            d[:2]=[-.2,.2]
            a=rng.normal(size=n)
            y=optimum(a[None,:],d[None,:],c)[0]
            k,j=np.triu_indices(n,1)
            u=d[k]-d[j]
            free=abs(u)<=c+1.e-12
            mat=np.eye(n)[k]-np.eye(n)[j]
            cons=[]
            if free.any():
                cons.append(LinearConstraint(mat[free],-c-1.e-10,c+1.e-10))
            pin=~free
            # Use equality tolerance 1e-10 to avoid dependent equality rows.
            if pin.any():
                cons.append(LinearConstraint(mat[pin],u[pin]-1.e-10,u[pin]+1.e-10))
            z=minimize(lambda x: ((x-a)**2).sum(),d,jac=lambda x:2*(x-a),
                       constraints=cons,method='SLSQP',options={'ftol':1.e-12})
            assert z.success and np.max(abs(z.x-y))<2.e-7,(n,c,z.message)


def run(work):
    checks()
    rows=[]
    for j,(_,c,*_) in enumerate(JOBS):
        with np.load(work/f'report_{j}.npz') as z:
            for age in AGES:
                data=audit(z[str(age)][:,0],c)
                rows.append(dict(job=j,age=age,c=c,**data))
    table(work,'catalogue',rows)


if __name__=='__main__':
    run(Path(sys.argv[1]))
