"""Which service measurements would a larger firm buy from small firms?"""
from itertools import product
from pathlib import Path
import sys
import numpy as np


class Pool:
    def __init__(self,L=10):
        self.L=L
        w=np.array(list(product([-1,1],repeat=L)),dtype=int)
        self.w=w
        p=w.cumsum(1)
        a=np.maximum.accumulate(np.maximum(0,-p),axis=1)
        b=np.maximum.accumulate(np.maximum(0,p),axis=1)
        self.total=np.stack([a[:,-1],b[:,-1]])
        self.records=[]
        for j in range(1,L+1):
            step=np.minimum((a+b<j).sum(1),L-1)
            d=a[np.arange(len(w)),step]
            r=b[np.arange(len(w)),step]
            self.records.append(self.code(d,r))
        self.old=self.code(a[:,-1],b[:,-1],p[:,-1])
        self.options=[self.old]+[self.code(self.old,s) for s in self.records]
        self.names=['base']+['site'+str(i) for i in range(1,L+1)]
        # Other data products. The first action is also revealed by site 1.
        extras=[w[:,0],p[:,L//2-1],w[:,-1],
                np.sum(w[:,1:]!=w[:,:-1],1),np.sum(p,1)]
        self.options.extend([self.code(self.old,s) for s in extras])
        self.names.extend(['first','middle','last','changes','area'])
        self.options.append(self.code(*w.T))
        self.names.append('all')
        assert len(set(self.code(self.options[1],self.options[L+1])))==len(set(self.options[1]))==len(set(self.options[L+1]))
        assert np.unique(self.code(self.old,self.options[L])).size==np.unique(self.old).size
        self.hit=np.stack([a,b])
        self.waves=np.linspace(-1,1,L)

    @staticmethod
    def code(*v):
        _,z=np.unique(np.stack(v,1),axis=0,return_inverse=True)
        return z.ravel()

    def prices(self,level):
        beyond=self.hit>level
        full=np.any(beyond,axis=2).astype(float)
        score=beyond.mean(2)
        return score,full

    def density(self,rng):
        """Unobserved cycles of traffic with direction persistence or reversal."""
        base,slope,wave,stick=rng.uniform(-1,1,4)
        t=base*.75+slope*self.waves*1.5+wave*np.cos(np.arange(self.L)*np.pi/3)
        logits=np.broadcast_to(t,self.w.shape).copy()
        logits[:,1:]+=self.w[:,:-1]*stick*1.4
        prob=np.exp((-np.logaddexp(0,-self.w*logits)).sum(1))
        assert abs(prob.sum()-1)<1.e-10
        return prob,np.array([base,slope,wave,stick])


def reduction(labels,weight,n):
    return np.bincount(labels,weights=weight,minlength=n)


def forecast(pool,y,pay,train):
    """Estimate early credit in each receipt class. Late-only policy known.
    Pay is whether service was ever affected, visible from the old bill.
    """
    n=pool.old.max()+1
    # One physical reference: fair independent movements, conditional on the original bill.
    prior=reduction(pool.old,y,n)/np.bincount(pool.old,minlength=n)
    assert np.array_equal((y>0),pay.astype(bool))
    xs=[]
    optimal=[]
    for i,label in enumerate(pool.options):
        size=label.max()+1
        count=reduction(label,train,size)
        total=reduction(label,train*y,size)
        total_p=reduction(label,y,size)
        pred=(total[label]+6*prior[pool.old])/(count[label]+6)
        ideal=total_p[label]/np.bincount(label,minlength=size)[label]
        if i==0:
            baseline=pred.copy()
        else:
            # shrink rare refinements to the already learned conditional mean
            pred=(total[label]+6*baseline)/(count[label]+6)
            same=np.bincount(label)[label]==np.bincount(pool.old)[pool.old]
            pred[same]=baseline[same]
        xs.append(pred)
        optimal.append(ideal)
    return np.array(xs),np.array(optimal)


def forecast_cost(pool,y,prob,estimate):
    """Integrated regret against an independently uniform outside option."""
    return ((estimate-y)**2)@prob*.5


def bayes(pool,y,prob):
    row=[]
    for z in pool.options:
        size=z.max()+1
        score=reduction(z,prob*y,size)/reduction(z,prob,size)
        row.append(score[z])
    return np.array(row)


def practice(pool,roster,prob,fit,evaluate,validate):
    y,full=roster
    x,uniform=forecast(pool,y,full,fit)
    oracle=bayes(pool,y,prob)
    return np.stack([forecast_cost(pool,y,validate,x),forecast_cost(pool,y,evaluate,x),
                     forecast_cost(pool,y,evaluate,uniform),forecast_cost(pool,y,prob,oracle)])


LEVELS=(0,1,2,3)
DATA=(256,4096)
ESTIMATES=('validation','truth','fair','bayes')


def simulate(pool,index):
    rng=np.random.default_rng([510524,index])
    p,source=pool.density(rng)
    outcomes=[pool.prices(i) for i in LEVELS]
    result=[]
    for role in range(2):
        sample=rng.choice(len(p),size=max(DATA)+1024,p=p)
        counts=np.bincount(sample[:1024],minlength=len(p))/1024
        outcomes_role=[]
        for n in DATA:
            fit=np.bincount(sample[1024:1024+n],minlength=len(p))
            outcomes_role.append(np.stack([
                practice(pool,(y[role],full[role]),p,fit,p,counts)
                for y,full in outcomes]))
        result.append(outcomes_role)
    return np.stack(result),source


def run(work,keys):
    pool=Pool()
    dest=Path(work)/'toll'
    dest.mkdir(exist_ok=True)
    for index in keys:
        result,source=simulate(pool,index)
        np.savez(dest/f't{index}.npz',d=result,z=source,options=pool.names)


def load(work,keys):
    data=[]
    pool=Pool()
    for index in keys:
        with np.load(Path(work)/'toll'/f't{index}.npz') as f:
            assert list(f['options'])==pool.names
            data.append(f['d'])
    x=np.stack(data)*1000
    assert np.allclose(x[...,1],x[...,11])
    assert np.allclose(x[...,5:11],x[...,0:1])
    return x


if __name__=='__main__':
    run(sys.argv[1],list(map(int,sys.argv[2:])))
