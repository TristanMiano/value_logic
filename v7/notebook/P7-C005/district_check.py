"""Check the projection calculation against direct finite menu searches."""
from district import bargain, bid, H
import numpy as np


def check():
    rng=np.random.default_rng(820055)
    side=np.linspace(-H,H,211)
    s=side[:,None]
    t=side[None,:]
    for k in range(500):
        a,b,c,d=rng.normal(0.,.32 if k%2==0 else .04,size=4)
        if k%5==0:
            b=d=0.
        if k%11==0:
            c,d=a,b
        p=(0.,1.,.5,.3,.91)[k%5] if k%3==0 else rng.uniform()
        base=rng.uniform(-H,H) if k%2 else 0.
        x,y,v=bargain(a,b,c,d,p,base)
        def gain(i,j):
            return (p*((base-i)**2-(s-i)**2)+(1.-p)*(j**2-(t-j)**2))/(4*H)
        numerical=np.minimum(gain(a,b),gain(c,d)).max()
        g=min(bid(i,j,x,y,p)-bid(i,j,base,0.,p) for i,j in ((a,b),(c,d)))
        assert abs(g-v)<1.e-9 and v>=-1.e-10 and abs(x)<=H and abs(y)<=H
        assert numerical<=v+1.e-10 and v-numerical<.01
    print('checked 500 transfer problems against 44521-point searches')


if __name__=='__main__':
    check()
