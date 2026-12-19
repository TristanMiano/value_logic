"""One-message market. P7-C006. No encoder or receiver unit has a fixed role."""
import itertools
import numpy as np
from numba import njit

BASIS=np.array([[1.,1.,1.],[1,-1,-1],[-1,1,-1],[-1,-1,1]])*.5
# signed permutations in centered coordinates
PERMS=np.stack([BASIS[list(i)].T@BASIS for i in itertools.permutations(range(4))])
assert np.array_equal(PERMS.mean(0),np.zeros((3,3)))
assert np.all(PERMS@PERMS.transpose(0,2,1)==np.eye(3))


@njit(cache=True)
def steps(E,D,p,seed,prob,stick,steps,lr,teach=0):
    # Separate optimizer for each of two networks. Public records q and the
    # previous arrangement i are all that the encoder sees. Condition D on
    # the known new system and whether its use is guaranteed/possible/excluded.
    # teach 0 = actual delivery, 1 = exact expected feedback for comparison.
    # Random order price on sphere, isotropic. Physical goods value P.T @ q.
    np.random.seed(seed)
    d=E.shape[1]
    h=np.empty(d)
    q=np.empty(3)
    u=np.empty(3)
    e=np.empty(3)
    for t in range(steps):
        old=np.random.randint(24)
        new=np.random.randint(24)
        if np.random.random()<stick:new=0
        cert=np.random.randint(8)
        b=prob
        j=new
        if cert==0:
            b=0.
            j+=24
        elif cert==1:
            b=1.
            j+=48
        real=np.random.random()<b
        if not teach:b=1. if real else 0.
        norm=0.
        for i in range(3):
            q[i]=np.random.normal()
            norm+=q[i]*q[i]
        for i in range(3):q[i]*=np.sqrt(3./norm)
        for i in range(3):
            u[i]=p[old,0,i]*q[0]+p[old,1,i]*q[1]+p[old,2,i]*q[2]
        for k in range(d):
            h[k]=E[old,k,0]*q[0]+E[old,k,1]*q[1]+E[old,k,2]*q[2]
        for i in range(3):
            r=(1-b)*q[i]+b*(p[new,i,0]*u[0]+p[new,i,1]*u[1]+p[new,i,2]*u[2])
            for k in range(d):
                r-=D[j,i,k]*h[k]
            e[i]=r
        for k in range(d):
            dh=0.
            for i in range(3):
                dh+=D[j,i,k]*e[i]
                D[j,i,k]+=lr*e[i]*h[k]
            for i in range(3):
                E[old,k,i]+=lr*dh*q[i]


def initialize(seed,d):
    rng=np.random.default_rng(seed)
    return (.08*rng.normal(size=(24,d,3)),.08*rng.normal(size=(72,3,d)))


def learn(seed,d,prob,stick,teach=0):
    E,D=initialize(seed,d)
    for i,(steps_,lr) in enumerate([(2400,.024),(21600,.024),(96000,.012),
                                    (240000,.004),(120000,.0007)]):
        steps(E,D,PERMS,seed*8+i,prob,stick,steps_,lr,teach)
        assert np.all(np.isfinite(E)) and np.all(np.isfinite(D))
        yield [2400,24000,120000,360000,480000][i],E,D


def law(prob,stick):
    b=np.array([prob,0.,1.])
    mass=np.array([.75,.125,.125])
    q=np.full(24,(1.-stick)/24)
    q[0]+=stick
    A=1-b
    H=np.array([[mass@A**2,stick*mass@(A*b)],[stick*mass@(A*b),mass@b**2]])
    val,vec=np.linalg.eigh(H)
    return b,mass,q,H,val,vec


def predictions(E,D):
    return (D[:,None]@E[None]).reshape(3,24,24,3,3)


def measure(E,D,prob,stick):
    # Exact expectation for continuous prices over every old and new permutation.
    d=E.shape[1]
    b,mass,q,H,val,vec=law(prob,stick)
    v=predictions(E,D)
    I=np.eye(3)[None,None,:,:]
    material=PERMS[:,None]@PERMS.transpose(0,2,1)[None]
    assert material.shape==(24,24,3,3)
    t=(1.-b[:,None,None,None,None])*I+b[:,None,None,None,None]*material
    se=np.sum((v-t)**2,axis=(-2,-1)).mean(-1)@q/3
    # Function subspace of the message over old records.
    A=E.transpose(0,2,1).reshape(72,d)/np.sqrt(24.)
    G=np.tile(np.eye(3),(24,1))/np.sqrt(24.)
    U=PERMS.reshape(72,3)/np.sqrt(24.)
    basis=np.linalg.svd(A,full_matrices=False)[0][:,:d]
    a,beta=G.T@basis,U.T@basis
    old,goods,overlap=np.array([(a*a).sum(),(beta*beta).sum(),(a*beta).sum()])/3
    best=np.repeat(val[::-1],3)[:d].sum()/3
    value=H.trace()-mass@se
    ideal=H[0,0]*old+H[1,1]*goods+2*H[0,1]*overlap
    assert value<=ideal+1.e-8 and ideal<=best+1.e-8
    # Bid in goods space in the new-only context.
    bid=PERMS.transpose(0,2,1)[:,None]@v[2]
    ac=(bid*I).sum((-1,-2)).mean(-1)@q/3
    bc=(bid*PERMS.transpose(0,2,1)[None]).sum((-1,-2)).mean(-1)@q/3
    # Replace the old assignment independently at fixed ultimate value, and
    # vice versa. Half the expected squared change in the order.
    def effect(w):
        return w.var(1).sum((-1,-2))@q/3
    oldeffect=effect(bid@PERMS[None])
    neweffect=effect(bid)
    # Component of the old record outside either class of linear term.
    dist=abs(goods-old)
    pure=old if prob<.5 else goods
    return dict(value=value,best=best,full=H.trace(),gap=best-value,
                old=old,goods=goods,overlap=overlap,dist=dist,pure=pure,
                projected=ideal,history=1-old-goods if d==3 else d/3-old-goods,
                certified=se[2],original=se[1],routine=se[0],
                ac=ac,bc=bc,old_effect=oldeffect,new_effect=neweffect,
                optimal_ac=vec[0,1]*vec[1,1] if d==3 else 0.,
                optimal_bc=vec[1,1]**2 if d==3 else 1.)
