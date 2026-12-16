"""Gross gain of buying one extra opinion, fixing all single-opinion probabilities."""
from opinion import (np,sys,Path,Book,load,RESERVE,SEEDS,read,threshold,scoring,FEES,ci)
from scipy.optimize import linprog


def edge(z,n,k):
    if n is None:
        return (1+k)*z*z-k*z
    m=n*z
    # Linear interpolation at the nodes j/n.
    sq=z*z+(m-np.floor(m))*(np.ceil(m)-m)/n**2
    return (1+k)*sq-k*z


def lower(a,b,n=None):
    r=1-a-b
    if n is None:
        x=np.sqrt(2)*a
        t=np.clip(x/(x+r),a,1-r) if x+r>0 else 0.
        points=[t]
    else:
        points=np.r_[a,1-r,n*a/np.arange(1,n+1),1-n*r/np.arange(1,n+1)]
        points=np.clip(points,a,1-r)
    def score(t):
        left=t*edge(1-a/t,n,1) if t>0 else 0.
        right=(1-t)*edge(1-r/(1-t),n,0) if t<1 else 0.
        return left+right
    v=min(map(score,points))
    return v if n is None else (n*v-b)/(n-1)


def check():
    g=np.random.default_rng(3782)
    for n in [2,3,4,5,12,20,41]:
        i,j=np.array([(k,l) for k in range(n+1) for l in range(n+1-k)]).T/n
        y=j*(n*(j-i)-1)/(n-1)
        for a,b in list(g.dirichlet(np.ones(3),25)[:,:2])+[(0,0),(.6,.4),(1,0),(0,.5),(0,1)]:
            kw=dict(A_eq=np.stack([i,j,np.ones_like(i)]),b_eq=[a,b,1.])
            z=lower(a,b,n)
            assert np.isclose(linprog(y,**kw).fun,z)
            assert np.isclose(linprog(-y,**kw).fun,-b)
            assert (n*lower(a,b)-b)/(n-1)<=z+1e-10
            assert z<=(n*lower(a,b)-b)/(n-1)+.5/(n*(n-1))+1e-10
    print('Sharp envelope and finite correction checked against 420 linear programs.')


def split(w,a,b,n,ref,choose):
    def data(mask):
        p=w*mask
        mass=p.sum()
        p=p/mass
        x,y=p@a,p@b
        variance=p@(b-y)**2
        cov=p@((b-y)*(a-x))
        bias=p@(b*(1+a-b)/(n-1))
        gross=p@(b*(n*(b-a)-1)/(n-1))
        assert np.isclose(gross,y*(y-x)+variance-cov-bias)
        return [mass,x,y,y*(y-x),variance,-cov,-bias,gross,p@ref]
    return np.array([data(m) for m in [choose,~choose]])


def run(folder):
    b=Book(load(folder),RESERVE)
    acts,bins,base=read(folder)
    rows=[]
    for j,s in enumerate(SEEDS):
        t=b.data(folder,s)
        ks=bins[j,3]
        take=np.searchsorted(np.arange(-200,201)/100,t['gap'])[:,None]<ks
        assert np.allclose(scoring(take,b,t),acts[j,5])
        z=split(b.w/b.total,t['a'],b.count.sum(1)/b.n-t['a'],b.n,t['ref'],take[:,1])
        plans=[(1-t['gap'])/2,-t['loser']]
        dest=[scoring(p[:,None]>np.asarray(FEES),b,t) for p in plans]
        rows.append((z,dest))
    comp,prices=[np.stack(z) for z in zip(*rows)]
    print('rate, a,b, plug,var,-cov,-depletion, peer,ref')
    print(comp.mean(0).round(6))
    print('optimism from gap, from probability')
    print(prices.mean((0,4))[:,:,:3].round(5))
    for j in range(2):
        print('fit minus optimistic',ci((acts[:,5,1,2]-prices[:,j,1,2]).mean(0),digits=6))


if __name__=='__main__':
    if len(sys.argv)==1:
        check()
    else:
        run(sys.argv[1])
