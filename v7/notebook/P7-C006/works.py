"""Production without a fixed consumption price.

Row i has a menu of K positive output vectors. Inventories multiply policies
from the left. A price vector is a column. The circle never receives the
scalar growth benchmark used to grade it.
"""
from dataclasses import dataclass
from support import np, rms, center
from numba import njit

N,K=9,5
CUT=.30


def quotes(m,v):
    return (m*v[...,None,None,:]).sum(-1)


def greedy(m,v):
    return quotes(m,v).argmax(-1)


def production(m,a):
    return np.take_along_axis(m,a[...,None,None],axis=-2)[...,0,:]


def perron(mat):
    return np.max(abs(np.linalg.eigvals(mat)),axis=-1)


def mark(v):
    return center(np.log(v))


def normalize(x):
    return x/x.mean(-1,keepdims=True)


def circle(m,steps=3000,start=None,tol=1e-12):
    v=np.ones(m.shape[:-2]) if start is None else normalize(start)
    for k in range(steps):
        w=quotes(m,v).max(-1)
        vnext=normalize(w)
        if np.max(abs(vnext-v))<tol:
            return vnext,w.mean(-1)
        v=vnext
    if tol:
        raise RuntimeError('recursion not settled')
    return v,w.mean(-1)


def shop(k):
    g=np.random.default_rng([77016,k])
    # Firms differ in productivity and in which other shops can use them.
    strength=np.exp(g.uniform(-.45,.45,N))
    yields=strength[:,None]*np.exp(g.normal(0,.12,(N,K)))
    weight=g.dirichlet(np.full(N,.12),(N,K))
    # A known, conserved base output of every commodity in each recipe.
    # The rest is stochastic and must be estimated.
    base=np.full_like(weight,.012)
    raw=weight*yields[:,:,None]
    return base,raw


def economy(k):
    base,raw=shop(k)
    # Use a common unit multiplier to keep the underlying benchmark
    # expansive under even the strongest cut. Hidden from pricing rules.
    _,lam=circle(base+raw)
    g=np.random.default_rng([77437,k])
    scale=g.uniform(1.65,2.10)/float(lam)
    return base*scale,raw*scale


@dataclass
class Plant:
    base:np.ndarray
    rate:np.ndarray

    def tech(self):
        return self.base+self.rate

    def fit(self,keys,size,seed):
        # Mean of independent Poisson production counts plus fixed byproduct.
        return self.base+np.stack([np.random.default_rng([seed,k,size]).poisson(
            size*r)/size for k,r in zip(keys,self.rate)])


def plants(keys):
    return Plant(*(np.stack(x) for x in zip(*(economy(k) for k in keys))))


def cut(m,which,drop=CUT):
    mask=1-drop*(np.arange(N)==np.asarray(which)[...,None])
    return m*mask[...,None,None]


@njit(cache=True)
def solve_many(m,base,lam,anchors,beta,tol,cap):
    # Solve protected workshop recursions, with no rescaling until readout.
    # beta=1 means fix the indexed workshop, 0 means no protection.
    prices=np.empty((len(m),len(anchors),N))
    rounds=np.zeros((len(m),len(anchors)),dtype=np.int32)
    for q in range(len(m)):
        for r in range(len(anchors)):
            anchor=anchors[r]
            v=base[q].copy()
            z=np.empty(N)
            for step in range(cap):
                err=0.
                for i in range(N):
                    high=0.
                    for a in range(K):
                        t=0.
                        for j in range(N):
                            t+=m[q,i,a,j]*v[j]
                        high=max(t,high)
                    z[i]=high/lam[q]
                    if i==anchor:
                        z[i]=beta*base[q,i]+(1-beta)*z[i]
                    err=max(err,abs(z[i]-v[i]))
                v,z=z,v
                if err<tol:
                    break
            else:
                raise RuntimeError('stopping problem did not contract')
            prices[q,r]=v
            rounds[q,r]=step+1
    return prices,rounds


def allprices(m,base,lam,tol=1e-11):
    # One common online process, followed by all N possible single anchors.
    v0,_=circle(m)
    vs,it=solve_many(m,base,lam,np.arange(N),1.,tol,30000)
    return np.concatenate([v0[:,None],normalize(vs)],axis=1),it


def policy_scores(m,v):
    x=production(m,greedy(m,v))
    return perron(x)


def grade_policy(m):
    v,lam=circle(m)
    assert np.max(abs(policy_scores(m,v)-lam))<1e-8
    return v,lam,perron(m.mean(-2))



def policy_solve(m,base,lam,beta=1.,tol=1e-10):
    # Howard iteration. Each non-stopped matrix is contractive in a
    # weighted norm when beta > 0 and production only falls from baseline.
    K0=np.eye(N)
    anchored=K0[None]
    stock=beta*base[:,None,:]*anchored
    q=np.broadcast_to(base[:,None,:],stock.shape).copy()
    for it in range(40):
        obj=quotes(m[:,None],q)
        act=obj.argmax(-1)
        op=production(np.broadcast_to(m[:,None],obj.shape+(N,)),act)
        mat=op*(1-beta*anchored[...,None])/lam[:,None,None,None]
        q=np.linalg.solve(K0-mat,stock[...,None])[...,0]
        assert np.min(q)>0
        best=quotes(m[:,None],q).max(-1)
        err=q-stock-(1-beta*anchored)*best/lam[:,None,None]
        if abs(err).max()<tol:
            return normalize(q)
    raise RuntimeError('unstable policy operator')


def scenarios(m,which,drop=CUT,beta=1.):
    base,lam=circle(m)
    new=cut(m,which,drop)
    v,cur=circle(new)
    riders=policy_solve(new,base,lam,beta)
    return np.concatenate((v[:,None],riders),1)


def circulation(m,v,lam):
    # Markov matrix of value shares. Invariant row found by one linear solve.
    x=production(m,greedy(m,v))
    prob=x*v[:,None]/(v*lam[:,None])[:,:,None]
    mat=np.eye(N)-prob.swapaxes(-1,-2)+np.ones((N,N))
    dist=np.linalg.solve(mat,np.ones_like(v)[...,None])[...,0]
    assert np.max(abs((dist[:,None,:]@prob)[:,0]-dist))<1e-9
    return prob,dist
