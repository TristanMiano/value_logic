"""A binary bulletin for two prices. A design optimizes on the indicated prior."""
from itertools import product
from pathlib import Path
import sys
import numpy as np
from toll import Pool

DESIGNS=('first','take','park','courtesy_take','courtesy_park','pooled','oracle_take','oracle_park',
         'oracle_joint','full')
RESERVES=(0,1,2,3)


class Sender:
    def __init__(self,pool,b):
        self.pool=pool
        self.y=pool.prices(b)[0]
        self.idx=[]
        self.pt=[]
        self.changes=[]
        for e in range(pool.old.max()+1):
            at=np.flatnonzero(pool.old==e)
            y=self.y[:,at]
            active=np.ptp(y,axis=1)>0
            self.changes.append(active)
            self.idx.append(at)
            # One-dimensional teacher uses only its own credit.
            private=[]
            for row in y:
                values=np.unique(row)
                if len(values)==1:
                    private.append(np.zeros((1,len(at))))
                else:
                    private.append((row[None,:]>values[:-1,None]).astype(float))
            # Try all splits by pairs of credit labels. Swapping names is free.
            ys,r=np.unique(y.T,axis=0,return_inverse=True)
            masks=np.array([(0,)+v for v in product((0,1),repeat=len(ys)-1)],dtype=float)
            self.pt.append(private+[masks[:,r.ravel()]])
        self.changes=np.array(self.changes)

    def optimize(self,weights,role):
        labels=np.zeros(len(self.pool.old),int)
        for i,(at,programs) in enumerate(zip(self.idx,self.pt)):
            p=weights[at]
            candidates=programs[role]
            if len(candidates)==1:
                z=candidates[0]
            else:
                y=self.y[:,at] if role==2 else self.y[role:role+1,at]
                left=candidates@p
                right=(1-candidates)@p
                delta=(y-(y@p/p.sum())[:,None])*p
                cross=candidates@delta.T
                effect=(cross**2).sum(1)*p.sum()/np.where(left*right>0,left*right,1)
                z=candidates[np.argmax(effect)]
            labels[at]=z
        return labels

    def codes(self,p,true):
        x=self.optimize(p[0],0)
        z=self.optimize(p[1],1)
        pooled=self.optimize(p.mean(0),2)
        flags=self.changes[self.pool.old]
        kind=[self.pool.w[:,0]>0,x,z,np.where(flags[:,0],x,z),
              np.where(flags[:,1],z,x),pooled]
        kind.extend(self.optimize(true,i) for i in range(3))
        return [self.pool.old*2+a for a in kind]+[np.arange(len(true))]


def forecasts(y,z,weight):
    price=np.bincount(z,weight*y)/np.where((x:=np.bincount(z,weight))>0,x,1.)
    return price[z]


def evaluate(sender,p,offers,fit,validate):
    """Gain over the current large report. One unit per thousand opportunities."""
    ans=[]
    for j in range(2):
        y=sender.y[j]
        q=np.stack([forecasts(y,z,fit[j]) for z in [sender.pool.old]+offers])
        ideal=np.stack([forecasts(y,z,p) for z in [sender.pool.old]+offers])
        loss=(q-y)**2
        ideal_loss=(ideal-y)**2
        scores=500*np.stack([loss@validate[j],loss@p,ideal_loss@p])
        ans.append(scores[:,:1]-scores[:,1:])
    return np.stack(ans)


def draw(rng,p,n,alpha):
    return np.array([rng.multinomial(n,p) for _ in range(2)])+alpha


def simulate(pool,senders,index):
    rng=np.random.default_rng([71256,index])
    prob,source=pool.density(rng)
    seller=draw(rng,prob,512,.25)
    fit=draw(rng,prob,2048,.25)
    valid=draw(rng,prob,1024,0)/1024
    z=[]
    for sender in senders:
        offers=sender.codes(seller,prob)
        q=evaluate(sender,prob,offers,fit,valid)
        z.append(q)
    return np.stack(z),source


def run(work,keys):
    pool=Pool()
    senders=[Sender(pool,b) for b in RESERVES]
    dest=Path(work)/'bit'
    dest.mkdir(exist_ok=True)
    for k in keys:
        gains,source=simulate(pool,senders,k)
        np.savez(dest/f'{k}.npz',gains=gains,source=source,names=DESIGNS)


def load(work,keys):
    v=[]
    for k in keys:
        with np.load(Path(work)/'bit'/f'{k}.npz') as f:
            assert tuple(f['names'])==DESIGNS
            v.append(f['gains'])
    z=np.stack(v)
    assert np.isfinite(z).all()
    assert np.allclose(z[:,2:,0,:,2],0) and np.allclose(z[:,2:,1,:,1],0)
    assert np.min(z[...,2,:])>-1.e-9
    assert np.allclose(z[:,:,0,:,1],z[:,:,0,:,3])
    assert np.allclose(z[:,:,1,:,2],z[:,:,1,:,4])
    assert np.max(z[:,:,0,2,:-1]-z[:,:,0,2,6,None])<1.e-9
    assert np.max(z[:,:,1,2,:-1]-z[:,:,1,2,7,None])<1.e-9
    assert np.max(z[:,:,:,2,:-1].sum(2)-z[:,:,:,2,8,None].sum(2))<1.e-9
    return z


if __name__=='__main__':
    run(sys.argv[1],list(map(int,sys.argv[2:])))
