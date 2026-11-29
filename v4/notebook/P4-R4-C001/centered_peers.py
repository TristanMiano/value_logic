"""Which agreement statistics support heterogeneous readers, checked on unseen images?"""
import numpy as np

from bird_challenges import sample
from judges_without_gold import agreements, latent_fit, one_factor, performance, select_tetrad


def covariance(x):
    signs=2.*x-1.
    centered=signs-signs.mean(axis=0)
    return centered.T@centered/len(x)


def independent_product(a,b,n,i,j):
    """Average the products of two pair kernels on *disjoint* pairs of observations."""
    incident=np.bincount(i,weights=b,minlength=n)+np.bincount(j,weights=b,minlength=n)
    permitted=b.sum()-incident[i]-incident[j]+b
    return a@permitted/(len(a)*((n-2)*(n-3)//2))


def quartets(x,quad):
    signs=2.*x[:,quad]-1.
    n=len(x)
    i,j=np.triu_indices(n,1)
    d=signs[i]-signs[j]
    all_stats=[]
    for a,b,c,e in ((0,1,2,3),(0,2,1,3),(0,3,1,2)):
        paired=d[:,a]*d[:,b]/2.
        other=d[:,c]*d[:,e]/2.
        all_stats.append(independent_product(paired,other,n,i,j))
    return np.array(all_stats)


def leave_one(x):
    vals=[]
    for j in range(x.shape[1]):
        other=np.delete(x,j,axis=1)
        skill=one_factor(agreements(other))
        prob,_,_,_=latent_fit(other,skill)
        y=x[:,j]
        t=(1.+prob@y)/(2.+prob.sum())
        f=(1.+(1.-prob)@y)/(2.+(1.-prob).sum())
        vals.append(t-f)
    return np.array(vals)


def main():
    x,y=sample()
    y=y.astype(bool)
    fold=np.arange(len(x))%2==0
    results={}
    rng=np.random.default_rng(34825)
    for train in (fold,~fold):
        v,held=x[train],x[~train]
        c=covariance(v)
        skill=one_factor(c)
        loo=leave_one(v)
        for method,vec in (("centered",skill),("leave-one-reader-out",loo),("centered row sum",c.sum(axis=1)-c.diagonal())):
            j=vec.argmax()
            results.setdefault(method,[]).append(held[:,j])
            print(method,j,performance(held[:,j],y[~train]))
        q,hi,lo,_=select_tetrad(c,len(v))
        contrast=lambda xs:np.diff(quartets(xs,q)[[lo,hi]])[0]
        boot=[contrast(held[rng.integers(0,len(held),len(held))]) for _ in range(1200)]
        print("centered quartet, training and held-out 4-distinct-draw contrasts, held-out image intervals",
              q,contrast(v),contrast(held),np.quantile(boot,[.025,.975]))
        # Exhaust all ordered four-draw choices on five images to check the kernel.
        from itertools import permutations
        small=2.*held[:5,q]-1.
        direct=[]
        for a,b,c1,e in permutations(range(5),4):
            d1,d2=small[a]-small[b],small[c1]-small[e]
            direct.append([d1[0]*d1[i]*d2[j]*d2[k]/4. for i,j,k in ((1,2,3),(2,1,3),(3,1,2))])
        assert np.allclose(np.mean(direct,axis=0),quartets(held[:5],q))
    actual=np.r_[y[~fold],y[fold]]
    for method,parts in results.items():
        print("pooled",method,performance(np.concatenate(parts),actual))


if __name__=="__main__":
    main()
