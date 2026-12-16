"""All distinct-answer panels of two or three. No per-person output for publication."""
from panels import BASE, LEARN, CHECK, RESERVE, load, np, sys
from functools import lru_cache
from itertools import combinations

NCLASS=10


def profile(data):
    # An offline baseline of typical speed and agreement using only 1,000
    # separate images. No reference category needed for this computation.
    w=data['worker'][BASE]
    y=data['label'][BASE]
    ok=y>=0
    count=data['count'][BASE]
    labels=np.stack([(y==j).sum(1) for j in range(NCLASS)],1)
    agree=((np.take_along_axis(labels,y,1)-1)/(count-1)[:,None])[ok]
    key=w[ok]
    num=int(data['worker'].max())+1
    k=np.bincount(key,minlength=num)
    rate=(np.bincount(key,weights=agree,minlength=num)+.9*5)/(k+5)
    rt=data['time'][BASE][ok]
    order=np.argsort(key)
    med=np.full(num,1500.)
    for j,z in enumerate(np.split(rt[order],k.cumsum()[:-1])):
        good=z[z>0]
        if len(good):
            med[j]=np.median(good)
    return med,rate


def properties(data,which,baseline):
    w=data['worker'][which].clip(min=0)
    t=data['time'][which].astype(float)
    tr=data['tr'][which].astype(float)
    median,skill=baseline
    center=median[w]
    timing=np.where(t>0,t,center)
    x=np.stack([np.log(timing/1500),np.log(center/1500),
                np.log(timing/center),(tr-105)/60,(skill[w]-.90)*10],-1)
    one=np.eye(10)[data['label'][which]]
    return np.concatenate([one,x.clip(-3,3)],-1).astype('float32'),timing,timing/center


@lru_cache(maxsize=256)
def combo(n,m):
    return np.asarray(list(combinations(range(n),m)),dtype='int32')


def panels(y,count,m):
    rows=[]
    for i,n in enumerate(count.tolist()):
        p=combo(n,m)
        l=y[i,p]
        ok=l[:,0]!=l[:,1]
        if m==3:
            ok &= (l[:,0]!=l[:,2])&(l[:,1]!=l[:,2])
        if ok.any():
            rows.append(np.column_stack([np.full(ok.sum(),i,dtype='int32'),p[ok]]))
    return np.concatenate(rows,axis=0)


class Cases:
    def __init__(self,data,which,trios=False):
        self.y=data['label'][which]
        self.n=data['count'][which]
        self.gold=data['truth'][which]
        self.x,self.raw,self.rel=properties(data,which,profile(data))
        self.k=np.stack([(self.y==j).sum(1) for j in range(NCLASS)],1)
        self.q=panels(self.y,self.n,2)
        self.groups=np.bincount(self.q[:,0],minlength=len(self.n))
        self.eligible=np.flatnonzero(self.groups)
        if trios:
            self.t=panels(self.y,self.n,3)
            self.tricount=np.bincount(self.t[:,0],minlength=len(self.n))
        self.lines=np.nonzero(self.y>=0)
        self.freq=self.k.mean(0)/self.n.mean()

    def sample(self,rng,n):
        row=rng.choice(self.eligible,n)
        j=self.groups.cumsum()[row]-rng.integers(1,self.groups[row]+1)
        p=self.q[j].copy()
        flip=rng.integers(2,size=n).astype(bool)
        p[flip,1:]=p[flip,1:][:,::-1]
        return p

    def take(self,p):
        i=p[:,0]
        x=self.x[i[:,None],p[:,1:]]
        c=self.y[i[:,None],p[:,1:]]
        mass=self.k[i].copy()
        mass[np.arange(len(p))[:,None],c]-=1
        peer=mass/(self.n[i]-c.shape[1])[:,None]
        reward=np.take_along_axis(peer,c,1)
        key=c==self.gold[i,None]
        return x,c,peer,reward,key

    def singles(self,rng,size):
        i=rng.integers(len(self.n),size=size)
        j=rng.integers(self.n[i])
        return self.take(np.stack([i,j],1))

    def tri_edges(self):
        """Indices and orientations 01,12,02 of each three-way dispute."""
        m=self.y.shape[1]
        a=np.full((len(self.n),m,m),-1,dtype='int32')
        a[tuple(self.q.T)]=np.arange(len(self.q))
        i,u,v,w=self.t.T
        e=np.stack([a[i,u,v],a[i,v,w],a[i,u,w]],1)
        assert e.min()>=0
        return e


def inspection(arr):
    data=Cases(arr,LEARN,True)
    i,j,k=data.q.T
    n=data.n[i]
    _,c,_,rew,_=data.take(data.q)
    w=n-data.k[i,c[:,0]]-data.k[i,c[:,1]]
    assert (np.bincount(i,weights=w,minlength=len(data.n))==3*data.tricount).all()
    e=data.tri_edges()
    assert np.array_equal(w,np.bincount(e.flatten(),minlength=len(data.q)))
    p=data.t
    _,c3,_,r3,_=data.take(p)
    assert np.array_equal(c[e[:,0]],c3[:,:2])
    ratio=(data.n[p[:,0]]-2)/(data.n[p[:,0]]-3)
    assert np.allclose((rew[e[:,0],0]-rew[e[:,0],1])*ratio,r3[:,0]-r3[:,1])
    # Inputs and peer training information are identical under changed ordinary labels.
    cur=Cases(dict(arr,truth=(arr['truth']+1)%10),LEARN)
    for p in [data.sample(np.random.default_rng(32),2048)]:
        assert all(np.array_equal(a,b) for a,b in zip(data.take(p)[:4],cur.take(p)[:4]))
    print('Learning support',len(data.eligible),sum(data.tricount>0),len(data.q),len(data.t))
    print('Panel exclusion, weights, inclination sign and label independence checked.')


if __name__=='__main__':
    inspection(load(sys.argv[1]))
