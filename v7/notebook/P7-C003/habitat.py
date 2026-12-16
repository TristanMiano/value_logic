"""Different price cones in each irregular district. P7-C003 · Codex (GPT-6)."""
from itertools import combinations
import sys
from pathlib import Path
from functools import lru_cache
import numpy as np
from habitat_fit import PAIRS, GROUPS

LABELS=['plain','early','two','three','d3','d6','d9','d12']
SCHEDULE=[(0,0),(0,1),(0,2),(0,3),(3,1),(6,1),(9,1),(12,1)]
PRICE=.000008
SCALE=(8/9)**2/16.


def prices(w,base,site):
    a=abs(w@base.T).sum(axis=-2)
    b=w@site.T
    return np.concatenate([a,b.max(-1).sum(-1)[...,None],-b.min(-1).sum(-1)[...,None]],axis=-1)


@lru_cache(None)
def supports():
    all_sets=set()
    for a,b,c in combinations(range(12),3):
        mask=sorted({a,b,c,(a+1)%12,(b+1)%12,(c+1)%12})
        for n in range(2,len(mask)+1):
            all_sets.update(combinations(mask,n))
    def can_balance(m):
        if len(m)==2:
            return m[1]-m[0]==6
        return max(v-u for u,v in zip(m,m[1:]+(m[0]+12,)))<6
    viable=list(filter(can_balance,sorted(all_sets)))
    return [np.array([m for m in viable if len(m)==n]) for n in range(2,7)]


class Panel:
    def __init__(self,base,site,traffic,f):
        # The base includes all edge directions. A feature changes
        # the maximizing point or an absolute value only across these lines.
        direction=np.arctan2(base[:,1],base[:,0])+np.pi/2
        angles=np.sort(direction%np.pi)
        assert min(np.diff(np.r_[angles,angles[0]+np.pi]))>1.e-9
        rays=np.stack([np.cos(angles),np.sin(angles)],axis=1)
        rays=np.concatenate([rays,-rays])
        p=prices(rays[:,None],base,site)
        adj=np.roll(rays,1,axis=0)
        assert abs(prices((rays+adj)[:,None],base,site)-p-np.roll(p,1,axis=0)).max()<1.e-10
        self.law=law=np.r_[traffic*f,(1-f)*.5,(1-f)*.5]
        a=[]
        b=[]
        self.supports=[]
        for ix in supports():
            scores=p[ix].transpose(0,2,1)
            location=rays[ix]
            orth=np.linalg.svd(location,full_matrices=True)[0]
            space=orth[:,:,(1 if ix.shape[1]==2 else 2):]
            assert abs(location.transpose(0,2,1)@space).max()<1.e-11
            images=(scores@space)*np.sqrt(law)[None,:,None]
            u,s,v=np.linalg.svd(images,full_matrices=False)
            pos=s[:,-1]>1.e-10
            self.supports.extend(map(tuple,ix[pos]))
            lin=(space[pos]@v[pos].transpose(0,2,1)/s[pos,None,:])@u[pos].transpose(0,2,1)
            lin*=np.sqrt(law)
            a.append(np.pad(lin,((0,0),(0,6-ix.shape[1]),(0,0))))
            b.append(scores[pos]@lin)
        self.c=np.concatenate(a)
        self.p=np.concatenate(b)
        self.small=min(np.diff(np.r_[angles,angles[0]+np.pi]))
        self.gap=0.
        self.cap=1.e6

    def dist(self,x,y):
        return ((x-y)**2)@self.law

    def nearest(self,x):
        shape=x.shape
        t=x.reshape(-1,8)
        c=(self.c@t.T).min(1)
        z=self.p@t.T
        score=np.einsum('i,rij,rij->rj',self.law,z-t.T,z-t.T,optimize=True)
        score[c< -1.e-10]=np.inf
        score=np.concatenate([score,self.dist(t,0.)[None]])
        z=np.concatenate([z,np.zeros_like(t.T)[None]],axis=0)
        least=score.min(0)
        y=z[score.argmin(0),:,np.arange(len(t))]
        i,j=np.where(score-least<1.e-12)
        self.gap=max(self.gap,abs(y[j]-z[i,:,j]).max())
        self.cap=min(self.cap,((9.-t)**2*self.law-least[:,None]).min())
        assert self.cap>0 and t.max()<9. and y.max()<9.
        return y.reshape(shape)


def consent(p,x,g):
    # At this date x is an ordinary incumbent, t is today's mixed review.
    # The charter evaluates g, the incumbent x, today's council t.
    t=.8*x+.2*g
    narrow=p.nearest(t)
    partial=np.arange(1,9)*.025
    action=np.concatenate([narrow[:,None],
          x[:,None]+partial[None,:,None]*(g-x)[:,None]],axis=1)
    next_day=p.nearest(.8*action+.2*g[:,None])
    def comparison(judge):
        today=p.dist(action,judge[:,None])
        tomorrow=p.dist(next_day,judge[:,None])
        full=today+tomorrow
        return (today[:,:1]-today)*SCALE,(full[:,:1]-full)*SCALE
    day,full=comparison(t)
    own,second=comparison(x)
    charter,two=comparison(g)
    quote=full-PRICE*(np.arange(9)>0)[None]
    k=quote.argmax(1)
    return dict(present=day[:,-1],future=full[:,-1],personal=own[:,-1],
                personal2=second[:,-1],founder=charter[:,-1],founder2=two[:,-1],
                purchase=day[:,-1]>PRICE,foresight=full[:,-1]>PRICE,
                step=.025*k,partial=(k>0)&(k<8)&(full[:,-1]<=PRICE),
                net=quote.max(1))


def district(initial,goal,base,site,traffic,f):
    p=Panel(base,site,traffic,f)
    sign=np.sign(goal[:,6]-goal[:,7])
    aligned=lambda a:(a[...,6]-a[...,7])*sign
    z=np.repeat(initial[None],len(SCHEDULE),axis=0)
    old=aligned(initial)
    out=dict(original=old,wrong=old<0,intensity=aligned(goal))
    for day in range(36):
        if day==6:
            out.update(consent(p,z[0],goal))
        t=.8*z+.2*goal
        v=p.nearest(t)
        flag=np.array([i<=day<i+n for i,n in SCHEDULE])
        z=np.where(flag[:,None,None],t,v)
    for tag,x in zip(LABELS,z):
        out[tag]=aligned(x)>0
        out[tag+'_gap']=aligned(x)
        out[tag+'_cost']=p.dist(x,goal)*SCALE
    out.update(angles=np.repeat(p.small,2),cap=np.repeat(p.cap,2),
               gap=np.repeat(p.gap,2),pieces=np.repeat(len(p.c),2))
    return out


def run(work,group,shard):
    out=[]
    with np.load(work/f'habitat_{group}.npz') as data:
        u,base,site,w,traffic,sel=(data[k] for k in ('u','base','site','w','traffic','selection'))
    for j in range(shard,PAIRS,4):
        sl=slice(j*2,j*2+2)
        first=prices(w[sl]/3,base[j],site[j])
        charter=prices(u[sl]/3,base[j],site[j])
        row=dict(appointed=sel[sl]==4)
        for f,name in [(.95,''),(.9,'low_')]:
            results=district(first,charter,base[j],site[j],traffic[j],f)
            row.update({name+k:v for k,v in results.items()})
        out.append(row)
    np.savez(work/f'district_{group}_{shard}.npz',
             **{k:np.concatenate([row[k] for row in out]) for k in out[0]})
    print(group,shard,flush=True)


if __name__=='__main__':
    for tag in list(map(int,sys.argv[2:])) or range(12):
        run(Path(sys.argv[1]),*divmod(tag,4))
