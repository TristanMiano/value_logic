"""Sensitivity to pilot vote variation and direct integration checks."""
from itertools import permutations
from collections import defaultdict
import sys
import numpy as np
from vote_data import load, shuffle, strata
from votes import predictions, score, law, pay, optimized


def checks():
    n=0.
    # Brute force ordered distinct draws, including an early pair
    for a in [[0,0,1,1,2,2],[1,0,0,0,0,2],[1,1,0,1,1,2,3]]:
        rows=list(strata(np.array([a]),np.array([0])))
        for i,(name,m,row) in enumerate(rows):
            X=[]
            num=0.
            for v,w,x,y,z in permutations(a,5):
                num+=1
                if i and i!=(1 if v==w else 2):continue
                X.append([x!=y,x!=0,(x!=0 and x!=y),(x!=y and x!=z)])
            n=max(n,float(np.max(np.abs(row-np.mean(X,axis=0)))),abs(m-len(X)/num))
    # Independent tangent formula under a wrong estimated q.
    rng=np.random.default_rng(1357)
    for j in range(2000):
        p,h=rng.uniform(.001,.999,2)
        E=np.sort(rng.uniform(0,1,2))
        A=np.sort(rng.uniform(0,1,2))
        x,l=E
        b,m=A
        e=(1-p)*x+p*l
        z=(1-h)*b+h*m
        v=h*(1-h)
        dv=1-2*h
        k=m-b
        # Affine coordinates for supporting value are q, expected error,
        # and joint probability of error and dispute.
        s=h*m-h*z
        ds=p*l-h*m-z*(p-h)-h*(e-z)
        alt=z**2/2+z*(e-z)+2*s**3/(3*v)+2*s**2*ds/v-2*s**3*dv*(p-h)/(3*v*v)
        n=max(n,abs(pay((h,z,k),(p,e,l-x))-alt))
    print("Maximum absolute check error",n)
    assert n<1e-10


def summary(x,g,n_pilots=512):
    result=defaultdict(list)
    row=next(strata(x[5000:],g[5000:]))[2]
    truth=law(row)
    other=law(row,True)
    def assess(k,u):
        gain,r=score(u,truth)
        # At a fourfold upper fee, decisions conditional on buying unchanged.
        # Total payoff is 1/4 of old payoff plus 3/4 of never-buy using u.
        delta=(u[1]-truth[1])**2/2
        full=r-3*delta/optimized(*truth)[1]
        result[k].append([r,score(u,other)[1],full])
    for seed in range(5005,5005+n_pilots):
        s=shuffle(x[:5000],np.random.default_rng(seed),n=10)
        rules=dict(predictions(s,g[:5000]))
        for k,r in rules.items():
            assess(k,r)
        p,e,h=rules["third"]
        # Center adjustment uses only disagreement, still no reference.
        assess("center", (p,.65*p,min(.65,h)))
        # Baseline with one pilot pair and a simpler preset rule.
        q=rules["fixed"][0]
        assess("half",(q,q/2,.5))
        assess("plain",(q,.625*q,.5))
    print("512 pilot draws, reference retained mean 5/50/95%, third mean, high-fee retained mean")
    for key,vals in result.items():
        r,t,h=np.array(vals).T
        print(key,*["%.6f"%x for x in [np.mean(r),*np.quantile(r,[.05,.5,.95]),np.mean(t),np.mean(h)]])
    print("fraction fixed better than panel",np.mean(np.array(result["fixed"])[:,0]>np.array(result["panel"])[:,0]))
    print("q,e,k; given agreement/dispute")
    for q,e,k in [truth,other]:
        print(q,e,k,e-q*k,e+(1-q)*k)
    print("hold out own optimum on other task",score(other,truth),score(truth,other))
    for q in [truth[0],.0798]:
        print("fixed with q",q,score((q,.65*q,.53),truth))
    # Pair classifier with fee averaged over observed Q, compared to always paying for a second.
    q,e,k=truth
    print("always buy net gain at mean fee",q*(1-q)*k*k/2-.125)


if __name__=="__main__":
    checks()
    summary(*load(sys.argv[1])[0])
