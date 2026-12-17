"""Verify the overlap threshold, early optimum and late action decoding independently."""
import numpy as np
from onebit import Sender,Pool,forecasts
from late import tariff,PRICES,PAIRS,group,single


def overlap(L):
    p=Pool(L)
    for a in range(1,L+1):
        y=p.prices(a-1)[0]
        overlap=False
        for i in range(max(p.old)+1):
            live=np.ptp(y[:,p.old==i],axis=1)>0
            overlap=overlap or live.all()
            if a==1:
                assert live[0]==live[1]
        assert overlap==(L>=min(4*a,3*a+2))


def early(p,b):
    s=Sender(p,b)
    prob=p.density(np.random.default_rng(541+b))[0]
    for role in range(3):
        msg=s.optimize(prob,role)
        q=s.y if role==2 else s.y[role:role+1]
        for at in s.idx:
            if len(at)>10:
                continue
            # All partitions of histories, even those splitting identical labels.
            choices=np.arange(2**(len(at)-1))[:,None]>>np.arange(len(at))&1
            menu=np.vstack([msg[at],choices])
            w=prob[at]/prob[at].sum()
            income=0.
            for mask in (menu,1-menu):
                mass=mask@w
                level=mask@(w[:,None]*q[:,at].T)
                income=income+(level**2).sum(1)/np.where(mass>0,mass,1)
            assert income.max()-income[0]<1.e-12


def price(p,b):
    rng=np.random.default_rng(412+b)
    prob=p.density(rng)[0]
    rate=tariff(p,b)
    loss,mass=group(p,prob[None,:],rate)
    y=p.prices(b)[0]
    acts=[(0,0),(0,1),(1,0),(1,1)]
    for trial in range(300):
        i=rng.integers(len(mass[0]))
        j=rng.integers(len(PRICES))
        at=np.flatnonzero(p.old==i)
        val=y[:,at].T-PRICES[j]/20
        price=np.maximum(val,0)
        for h,(a,d) in enumerate(PAIRS,2):
            best=np.maximum(val@acts[a],val@acts[d])
            total=np.average(price.sum(1)-best,weights=prob[at])
            assert abs(loss[0,i,j,h].sum()-total)<1.e-10
    if b>=2:
        assert not single(loss,.0005)[3].any()


if __name__=='__main__':
    for n in range(1,15):
        overlap(n)
    for n in (6,10):
        p=Pool(n)
        for b in range(4):
            early(p,b)
            price(p,b)
    print('Overlap through length 14, private and joint partition optimum in small cells, late prices passed.')
