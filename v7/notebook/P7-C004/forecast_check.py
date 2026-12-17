"""Compute the forecast in the original sample coordinates for an independent check."""
from forecast import *
from itertools import product,permutations


def brute():
    rng=np.random.default_rng(4103)
    for _ in range(3):
        a=np.linalg.qr(rng.normal(size=(5,28,WIDTH)))[0]
        z=np.einsum('ijk,ljm->ilkm',a,a)[None]
        w=rng.normal(size=(1,WIDTH,7))
        u=a[0]@w[0]
        for m in range(2,5):
            for t in (1,2,3,4):
                for kind in ('repeat','distinct','neighbors'):
                    if kind=='distinct' and t>m:
                        continue
                    bank=tuple(range(1,m+1))
                    ans=[one(w,g) for g in forecast(z,bank,t,kind)]
                    samples=[]
                    for order in product(bank,repeat=t):
                        if kind=='distinct' and len(set(order))<t:
                            continue
                        if kind=='neighbors' and any(h==q for h,q in zip(order[1:],order)):
                            continue
                        v=u
                        for j in order:
                            v=a[j]@(a[j].T@v)
                        samples.append([(v*v).sum(0),(u*v).sum(0)])
                    np.testing.assert_allclose(np.stack(ans)[:,0],np.mean(samples,0),atol=1.e-8)
    # Match the two-school distribution while allowing three-hop divergence.
    for level in (0.,.5,.95):
        r=(1+2*level)/3
        x=[]
        for p in [np.array([.5,.25,.25]),np.array([1/6,5/12,5/12])]:
            assert abs((p*p).sum()-.375)<1.e-10
            k=level**2+(1-level**2)*np.eye(3)
            x.append(sum(p[i]*p[j]*p[l]*r*k[i,j]*k[j,l]
                         for i,j,l in product(range(3),repeat=3)))
        assert abs(x[0]-x[1]-r*(1-level**2)**2/144)<1.e-12


def money():
    g=np.random.default_rng(99401)
    s,f,y=g.uniform(0.,1.8,(3,11,96))
    estimates=decide((s,y),(s,f))
    def field(name):
        return estimates[:,LOSSES.index(name)]
    cost=np.zeros(len(f))
    for h in (np.arange(8192)+.5)*PRICE/8192:
        cost+=(np.where(f>h,h,y)-np.minimum(h,y)).mean(1)/8192
    np.testing.assert_allclose(cost,field('annual'),atol=3.e-5)
    matched=np.take_along_axis(y,np.argsort(f,axis=1)[:,-RESERVE:],axis=1)
    np.testing.assert_allclose(matched.mean(1)-y.mean(1),field('rank'),atol=1.e-8)


if __name__=='__main__':
    brute()
    money()
    print('Original-coordinate paths, three-line construction, prices and capacity pass')
