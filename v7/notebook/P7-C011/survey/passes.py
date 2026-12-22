"""P7-C011. Settlement trials, one generation per deadline. No persistent state beyond traits."""
from pathlib import Path
import math
import numpy as np
import pandas as pd
from numba import njit
from scipy.optimize import brentq

N,Q,A,M = 6,.38,4.,10
F=.05

def ideal(q=Q,a=A,n=N,m=M):
    return brentq(lambda p:n*a*q*(1-q*p)**(n-1)-(n+m)*p,0.,1.)

def h(p,q=Q,a=A,n=N):
    return a*(1-(1-q*p)**n)-n*p**2/2


@njit(cache=True)
def reflect(t):
    u=t%2
    return min(u,2-u)


@njit(cache=True)
def choose(p,w,f,m,editable):
    if editable and .5*m*((1-w)*p)**2>f:
        return p*w,1.
    return p,0.


NAMES="p w adult pay surplus survey wins actual b c d fit founder top paid_parent block restoration".split()


@njit(cache=True)
def trial(seed,sel,edit,carry,fix=-1.,f=F,sigma=.06,rate=.15,pop=192,gens=600,
          n=N,q=Q,a=A,m=M,benefit=True):
    # f is a real charge, including in the reproductive lottery.
    # Same slots use the same offers, discoveries and mutation noise in all arms.
    np.random.seed(seed)
    base=np.random.random((pop,2))
    ancestor=np.arange(pop)
    log=np.empty((gens,17))
    adult=np.empty(pop)
    payment=np.empty(pop)
    weights=np.empty(pop)
    for g in range(gens):
        p0=base[:,0]
        w0=base[:,1]
        offers=np.random.random((pop,n+m))
        # Counterfactual success also drawn for unpurchased surveys.
        prospect=np.random.random((pop,n))
        actual=0.
        surplus=0.
        buy=0.
        wins=0.
        total=0.
        dormant=0.
        for i in range(pop):
            p=p0[i]
            w=w0[i] if fix<0 else fix
            z,I=choose(p,w,f,m,edit)
            adult[i]=z
            payment[i]=I
            bill=I*f
            pass_found=False
            for j in range(n):
                if offers[i,j]<p:
                    bill+=offers[i,j]
                    if prospect[i,j]<q:
                        pass_found=True
            for j in range(n,n+m):
                if offers[i,j]<z:
                    bill+=offers[i,j]
                    buy+=1
            if pass_found:
                wins+=1
            project=a*pass_found
            income=project-bill
            # Reproductive lottery has a strictly positive endowment.
            gross=n+m+1.+(project if benefit else 0.)-bill
            assert gross>0
            total+=gross
            weights[i]=total
            actual+=income
            surplus+=a*(1-(1-p*q)**n)-.5*(n*p*p+m*z*z)-I*f
            if p>.25 and (1-w)*p<math.sqrt(2*f/m):
                dormant+=1
        # Draw a parent and mutate per *offspring*, independent of slot earnings.
        draws=np.random.random(pop)
        shock=np.random.normal(0.,1.,(pop,2))
        mask=np.random.random((pop,2))
        nextgen=np.empty_like(base)
        lineage=np.empty(pop,np.int64)
        b=c=d=old=back=0.
        counts=np.zeros(pop,np.int64)
        for i in range(pop):
            j=np.searchsorted(weights,total*draws[i]) if sel else i
            if sel==2: # equal expected children, also permit drift
                j=int(pop*draws[i])
            j=min(j,pop-1)
            lineage[i]=ancestor[j]
            counts[ancestor[j]]+=1
            x=p0[j]
            w=w0[j]
            before=adult[j] if carry else x
            changed=reflect(before+sigma*shock[i,0]) if mask[i,0]<rate else before
            nextgen[i,0]=changed
            nextgen[i,1]=reflect(w+sigma*shock[i,1]) if mask[i,1]<rate else w
            b+=x
            c+=before-x
            d+=changed-before
            old+=payment[j]
            back+=before-adult[j]
        mu=p0.mean()
        assert abs(nextgen[:,0].mean()-(b+c+d)/pop)<1.e-12
        log[g,:]=np.array([mu,w0.mean() if fix<0 else fix,adult.mean(),
                  payment.mean(),surplus/pop,buy/(m*pop),wins/pop,
                  actual/pop,b/pop-mu,c/pop,d/pop,total/pop,
                  float((counts>0).sum()),counts.max()/pop,old/pop,dormant/pop,back/pop])
        base=nextgen
        ancestor=lineage
    return log,base


MAIN=dict(equal={},selected=dict(sel=True),
     private=dict(edit=True),both=dict(sel=True,edit=True),
     copy=dict(edit=True,carry=True),copy_sel=dict(edit=True,sel=True,carry=True),
     original_cash=dict(edit=True,sel=True,fix=0.),
     copy_cash=dict(edit=True,sel=True,carry=True,fix=0.),
     no_stake=dict(sel=True,benefit=False))


def run(keys,arms=MAIN,bins=((0,1),(1,50),(50,200),(200,500),(500,600)),**kw):
    rows=[]
    for k in keys:
        for arm,args in arms.items():
            params=dict(sel=False,edit=False,carry=False)
            params.update(kw)
            params.update(args)
            arr,_=trial(k,**params)
            for first,last in bins:
                v=arr[first:last].mean(0)
                rows.append(dict(seed=k,arm=arm,start=first,end=last,**dict(zip(NAMES,v))))
    return pd.DataFrame(rows)


if __name__=='__main__':
    print(ideal(),ideal(m=0),h(ideal())-5*ideal()**2,h(ideal(m=0))-F)
    data=run(range(10))
    print(data[data.start==500].groupby("arm").mean().round(4).to_string())
