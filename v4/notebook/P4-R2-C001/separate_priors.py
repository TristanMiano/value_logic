"""Common-support schools with independent priors and small real portfolios."""
from fractions import Fraction as F
from itertools import combinations,product

import numpy as np

from stakeholder_cuts import gap


def ordered_split(values,indices):
    for col in values.T:
        x=col[list(indices)]
        if len(set(x))>1 and (np.all(np.diff(x)>=0) or np.all(np.diff(x)<=0)):
            return [tuple(i for i in indices if col[i]==v) for v in sorted(set(x))]
    return None


def peel(values):
    todo=[tuple(range(len(values)))]
    for ids in todo:
        if len(ids)>1:
            parts=ordered_split(values,ids)
            if parts is None:
                return False
            todo.extend(parts)
    return True


def exact():
    v=np.array([[1,2],[2,3],[3,2],[2,1]])/4
    print("common-prior hull distances",[gap(v[:k],v[k:]) for k in range(1,4)],
          "independent-prior criterion",peel(v))
    old=[7,7,70,51]
    def cov(v,w):
        mu=sum(i*a for i,a in enumerate(w))/F(sum(w))
        return sum(a*(i-mu)*p for i,(p,a) in enumerate(zip(v,w)))/sum(w)
    for val,w in (([1,2,3,2],old),([2,3,2,1],old[::-1])):
        assert cov(val,w)==0
    mix=(v[:,0]+1-v[:,1])/2
    print("fair A-success / B-failure job",mix,"robust",peel(np.column_stack((v,mix))))
    cnt={}
    for columns in combinations(list(product(range(2),repeat=4)),2):
        a=np.array(columns).T
        p=peel(a)
        subsets=[s for n in range(2,5) for s in combinations(range(4),n)]
        assert p==all(ordered_split(a,s) is not None for s in subsets)
        key=(all(gap(a[:k],a[k:])>1e-7 for k in range(1,4)),p)
        cnt[key]=cnt.get(key,0)+1
    print("120 distinct binary job portfolios (common-prior,all-priors)",cnt)


def market():
    base=np.array([1,3,3,1])/8
    raw=np.array([7,7,70,51])/135
    u=np.linspace(.1,.9,4)
    a=np.array([1,2,3,2])/4
    b=np.array([2,3,2,1])/4
    uses=np.array([a,b,(a+1-b)/2])
    rng=np.random.default_rng(8127)
    n,steps=320,8192
    truth=rng.choice(4,n,p=base)
    labels=rng.random((steps,n))
    trade=rng.random((steps,n))
    for alias,supply,priors in [
            ("common prior",[.5,.5,0],[base,base,base]),
            ("different priors",[.5,.5,0],[raw,raw[::-1],base]),
            ("1% insurance",[.495,.495,.01],[raw,raw[::-1],base]),
            ("25% insurance",[.375,.375,.25],[raw,raw[::-1],base])]:
        ratios=np.array(priors)/base
        public=np.tile(base,(n,1))
        paid=0
        for t in range(steps):
            idx=np.searchsorted(np.cumsum(supply),labels[t])
            subject=public*ratios[idx]
            subject/=subject.sum(axis=1,keepdims=True)
            q,m=(subject*uses[idx]).sum(axis=1),subject@u
            cov=(subject*uses[idx]*(u-m[:,None])).sum(axis=1)
            prob_buy=np.minimum(1,cov**2/(2*m*(1-m)*.0005))
            paid+=np.mean(prob_buy)
            pred=q[:,None]+(prob_buy*cov/(m*(1-m)))[:,None]*(u-m[:,None])
            hit=trade[t]<pred[np.arange(n),truth]
            public*=np.where(hit[:,None],pred,1-pred)
            public/=public.sum(axis=1,keepdims=True)
        # Factual regret for a future buyer of the untraded alternating event.
        err=np.mean((public[:,1]+public[:,3]-truth%2)**2)/2
        print(alias, "mean physical acquisitions",round(float(paid),2),
              "untraded parity regret per 1000",round(float(1000*err),3))


if __name__=="__main__":
    exact()
    market()
