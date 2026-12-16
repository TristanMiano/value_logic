"""Independent finite checks for compressed programs and population circulation."""
from itertools import product, combinations
from pathlib import Path
import sys
import numpy as np
from numba import njit
from instruction import quantize, pack
from succession import (rules, stationary, transition, path, loss, group, chain,
                        SLOTS, MU, N)
from school import save


def brute(x,limit):
    # Enumerate all set partitions of unordered dates, not just intervals.
    best = np.full(limit,np.inf)
    groups = []
    def recurse(i):
        if i==len(x):
            cost = sum((z-np.mean(leaf))**2 for leaf in groups for z in leaf)
            best[len(groups)-1:] = np.minimum(best[len(groups)-1:],cost)
            return
        for leaf in groups:
            leaf.append(x[i])
            recurse(i+1)
            leaf.pop()
        if len(groups)<limit:
            groups.append([x[i]])
            recurse(i+1)
            groups.pop()
    recurse(0)
    return best


def check():
    rng = np.random.default_rng(416829)
    n = 0
    for length in range(2,8):
        for _ in range(8):
            x = rng.integers(0,11,size=length)/10
            costs = ((quantize(x,5)-x)**2).sum(1)
            assert np.allclose(brute(x,5),costs,atol=2.e-12,rtol=0)
            n += 1
    print("program checks",n)
    for mask in product((-1,1),repeat=5):
        ix = np.arange(1,6)
        base = 60-10*ix
        dx = np.r_[mask,0]
        first = base+dx[:-1]-dx[1:]
        def schedule(gap,sizes):
            a = .50+gap*(ix-3)
            r = np.sqrt(10*sizes*1.e-8)
            return np.stack((a-r,a+r),1).ravel()
        x,y = schedule(.17,first),schedule(.02,base)
        p = .01*(1+(x[None,:]-.50)*(y[:,None]-.50)/np.var(x))
        assert p.min()>0 and np.allclose(p.sum(0),.1) and np.allclose(p.sum(1),.1)
        assert np.allclose(10*p@x,y)
        def costs(t):
            return .5*((quantize(t,9)-t)**2).mean(1)
        assert np.allclose((costs(x)-costs(y))[4:],np.array(mask)*1.e-8,atol=1e-12,rtol=0)
    print("32 prescribed patterns and their information orders checked")


def examples():
    # First case has independent schedules. In the second the coarse price is
    # .25/.50/.75 with conditional high probabilities 4/18, 9/18 and 14/18.
    for label in ("independent","informed"):
        if label=="independent":
            x,y = np.meshgrid((.05,.95),(.10,.50,.90))
        else:
            x = np.concatenate([np.r_[np.full(18-n,.05),np.full(n,.95)] for n in (4,9,14)])
            y = np.repeat([.25,.50,.75],18)
            for v in set(y):
                assert np.isclose(x[y==v].mean(),v)
        x,y = x.reshape(1,-1),y.reshape(1,-1)
        k = float(loss(x,y)[0])
        for h in range(4):
            def cost(z):
                return .005+float(loss(z,pack(z,h)[:,h-1])[0]) if h else np.inf
            sx,sy = cost(x),cost(y)
            a,b = min(k,sx)/.125,min(k,sy)/.125
            for blind in (False,True):
                q = np.arange(SLOTS+1)[None,:]/SLOTS
                i = np.minimum(k*(1-q),sx)/.125 if blind else np.full_like(q,a)
                j = np.minimum(k*q,sy)/.125 if blind else np.full_like(q,b)
                tx,ty = np.minimum(i,1),np.minimum(j,1)
                up,down = transition(tx,ty)
                p = stationary(up,down)
                # Solve for all masses independently using a normalization row.
                matrix = (np.diag((1-up-down)[0])+np.diag(up[0,:-1],1)+np.diag(down[0,1:],-1))
                eq = matrix.T-np.eye(SLOTS+1)
                eq[-1,:] = 1.
                z = np.linalg.solve(eq,np.eye(SLOTS+1)[-1])
                assert np.allclose(p[0],z,atol=2.e-12,rtol=0.)
                yield dict(example=label,k=h,blind=int(blind),K=k,sx=sx if h else "",
                           sy=sy if h else "",tx_half=tx[0,SLOTS//2],ty_half=ty[0,SLOTS//2],
                           share=p[0]@q[0])


@njit
def actual(x,y,r,cx,cy,mode,seed):
    # One independent realization at each start. Uniformly sample offices and
    # sponsors by identity. Track 32 actual slots. 2,048 sweeps burn-in, then 4,096.
    np.random.seed(seed)
    size = 32
    office = np.array([int(i%2==0) for i in range(size)])
    k = np.mean((x-y)**2)/2
    fee_a = np.mean((x-cx)**2)/2+.02*k
    fee_b = np.mean((y-cy)**2)/2+.02*k
    f = np.mean((r-y)**2-(r-x)**2)/2
    total = 0.
    for t in range(6144):
        for _ in range(size):
            j = np.random.randint(size)
            if np.random.random()<.02:
                office[j] = np.random.randint(2)
                continue
            sponsor = np.random.randint(size)
            a,b = office[sponsor],office[j]
            if mode==3:
                prob = np.mean(office)
                w = np.exp(f/k)
                office[j] = int(np.random.random() < prob*w/(prob*w+1-prob))
            elif mode==2:
                d = np.random.randint(len(x))
                price = np.random.random()
                winner = x[d] if a else y[d]
                other = x[d] if b else y[d]
                if (r[d]-price)*int(winner>price) > (r[d]-price)*int(other>price):
                    office[j] = a
            elif mode==4:
                office[j] = a
            else:
                teach = np.random.random()*k
                use = fee_a if a else fee_b
                if mode==0:
                    leave = k*(a!=b)
                else:
                    leave = k*(1-np.mean(office) if a else np.mean(office))
                if teach < min(leave,use):
                    office[j] = a
        if t>=2048:
            total += np.mean(office)
    return total/4096


def simulation(work):
    for key,role in (("power","quiet"),("dc","mid")):
        with np.load(path(work,key,16)) as data:
            x,y,p,q,r = group(dict(data.items()),role)
        _,z = next(rules(x,y,p,q,r,(2,)))
        for j,name in enumerate(("share","hidden","imitate","reproduce","neutral")):
            sample = np.array([actual(x[i],y[i],r[i],p[i,1],q[i,1],j,
                                      32100+1000*(key=="power")+100*j+i) for i in range(N)])
            delta = sample-z[name]
            yield dict(site=key,role=role,mode=name,n=N,sim=sample.mean(),law=z[name].mean(),
                       difference=delta.mean(),se=delta.std(ddof=1)/np.sqrt(N))


if __name__=="__main__":
    check()
    target = Path(sys.argv[2])
    save(target/"succession_cases.csv",examples())
    save(target/"succession_sim.csv",simulation(Path(sys.argv[1])))
