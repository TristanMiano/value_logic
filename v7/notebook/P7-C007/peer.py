"""Direct offers against the discovered rule. Avoid analytic angular gains/price integration."""
import sys
from pathlib import Path
import numpy as np
from support import table


def trial(genomes,seed,lag):
    n=len(genomes)
    rng=np.random.default_rng(seed)
    batches=96
    shape=n,batches
    signs=np.array([1.,-1.,1.,1.])
    mirror=genomes*signs[None,:,None]
    mirror[:,:,3]*=-1
    cut=genomes.copy()
    cut[:,:,3]=0.
    genes=(genomes,mirror,cut)
    previous=[np.broadcast_to(np.tanh(g[:,None,:,0]),(*shape,4)) for g in genes]
    today=np.zeros(shape)
    port=np.zeros(shape)
    sums=np.zeros((9,n))
    def add(j,x):
        sums[j]+=x.sum(1)
    for day in range(40):
        x=rng.uniform(size=shape)
        signal=np.select([x<.275,x<.4125,x<.55,x<.775],[0.,.25,-.25,1.],-1.)
        p=rng.choice([-.75,.75],size=shape)
        port=np.where((rng.uniform(size=shape)<.25)|(day==0),p,port)
        obs=np.stack([np.ones(shape),signal,np.zeros(shape),port],-1)
        weights=[]
        for g,h in zip(genes,previous):
            y=np.concatenate([h,obs],-1)
            weights.append(np.tanh(y@g[:, :,2:].transpose(0,2,1)+g[:,None,:,1]))
        previous=weights
        offer=rng.normal(size=(*shape,4))
        offer[...,1]=0.
        offer/=np.linalg.norm(offer,axis=2,keepdims=True)
        if not lag:
            today=signal
        worth=offer[...,0]+offer[...,2]*today+offer[...,3]*port
        norm=np.sqrt(1+today**2+port**2)
        def decide(w,x):
            return np.where((w*x).sum(2)>=0,1.,-1.)
        votes=[decide(w,offer) for w in weights]
        np.testing.assert_array_equal(votes[0],votes[1])
        for j in (0,1,2):
            # E|u dot v|=||v||/2 on the two-dimensional sphere.
            add(j,2*worth*votes[j]/norm)
        fee=rng.uniform(-1,1,shape)
        quote=np.stack([-fee,np.ones(shape),np.zeros(shape),np.zeros(shape)],-1)
        swap=decide(weights[0],quote)-decide(weights[1],quote)
        add(3,swap!=0)
        add(4,(today-fee)*swap)
        add(5,(signal-fee)*swap)
        add(6,votes[0]!=votes[2])
        add(7,weights[0][...,0]<=0)
        add(8,2*np.abs(worth)/norm)
        today=signal
    return tuple(sums/(40*batches))


if __name__=='__main__':
    src=Path(sys.argv[1])
    rows=[]
    for j,name in enumerate(('bonus','cost','taught')):
        for lag in (0,1):
            with np.load(src/'scratch'/('port_'+name+str(lag)+'.npz')) as f:
                gen=f['pop'][:,-1]
            v,m,c,d,a,b,flip,food,top=trial(gen,5800+2*j+lag,lag)
            rows.append(dict(origin=name,lag=lag,gain=v.mean(),change=(m-v).mean(),
                    memory=(v-c).mean(),different=d.mean(),now=a.mean(),future=b.mean(),
                    votes=flip.mean(),excluded=food.mean(),attainable=top.mean()))
    table(src,'direct_check',rows)
