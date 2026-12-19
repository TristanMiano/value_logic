"""Lineages of fleets. Every private machine has the same two possible outputs
at given price and dispersion, regardless of how shocks line up across plants.
"""
from numba import njit
from support import np

PRICE=.36
CAP=.45
D=.62
B=.68
DIM=5
WIDTH=6
# c,e,b,d and constant, neuron output signs plus direct connections
GENES=DIM+WIDTH*(DIM+1)
NAMES=['add','relation','net','visible']
REGIMES=['same','rare','color','load','varied','split']


def best(b,e,d):
    return np.sqrt(4+2*b*e*d+(e*d)**2)-2


def output_log(p,b,e,d):
    """Expected log fleet multiplier relative to keeping original plant."""
    return .5*np.log(((2+p)**2-(b+e*d)**2)/(4-b*b))


def merit(t,b,e,d):
    # Integrate advantage of p>=t over p uniform. Values are positive.
    def g(x):
        return x*(np.log(x)-1)
    r=b+e*d
    def prim(p):
        return .5*(g(2+p+r)+g(2+p-r)-p*np.log(4-b*b))
    return (prim(PRICE)-prim(t))/(2*PRICE)


def test_inputs():
    # Fixed diagnostic panel. Variation in individual dispersion and the
    # two signs are crossed. Exact private mean price integral above.
    disp=np.linspace(.22,D,13)
    return np.array([[c,e,b,d] for c in [-1.,1.] for e in [-1.,0.,1.]
                     for b in [-B,-.35,0.,.35,B] for d in disp])


def stage(k,years,regime):
    g=np.random.default_rng([7645,k])
    e=g.choice([-1.,1.],years)
    a=g.random(years)
    f=g.random(years)
    b=g.uniform(-.73,.73,years)
    c=e.copy()
    if regime in ('color','varied','split'):
        c[a<.5]*=-1
    if regime in ('same','color'):
        b[:]=B
    if regime=='rare':
        c[a<.08]*=-1
        b[f>=.16]=B
    if regime=='split':
        e[f<.25]=0
    if regime not in REGIMES:
        raise ValueError(regime)
    d=g.uniform(.22,D,years)
    p=g.uniform(-PRICE,PRICE,years)
    shock=g.choice([-1.,1.],years)
    return np.column_stack((c,e,b,d,p,shock))


@njit(cache=True)
def bid(w,c,e,b,d,mode):
    # The comparator tests p against a reservation price. No loss or
    # analytical threshold labels enter inheritance. Mode 1 is the
    # strong hand-feature rival. Mode 3 has an additional, observed
    # exposure signal and can branch on whether shocks are shared.
    x=d/.42-1.
    z=b/B
    if mode==1:
        linear=w[0]+w[1]*c+w[2]*(e*d*b*3)+w[3]*(e*d)**2*3+w[4]*x
    else:
        linear=w[0]+w[1]*c+w[2]*e+w[3]*z+w[4]*x
    if mode>=2:
        for l in range(WIDTH):
            r=DIM+l*(DIM+1)
            a=w[r]+w[r+1]*c+w[r+2]*e+w[r+3]*z+w[r+4]*x
            if mode==3:
                # Make joint liability visible in the same-size network.
                a=w[r]+w[r+1]*c+w[r+2]*e*w0(d)+w[r+3]*z+w[r+4]*e*e
            linear+=w[r+5]*np.tanh(a)
    return CAP*np.tanh(linear)


@njit(cache=True)
def w0(d):
    return d/.42


@njit(cache=True)
def evolution(env,mode,capacity,years,mut,seed,checks,neutral=False):
    # One inherited evaluator determines a lineage's common choices. Every
    # parent has one unit of capital after normalization. Production is
    # compounded for 'years' seasons. Reallocate slots by stochastic
    # universal sampling proportional to realized final units, then mutate.
    np.random.seed(seed)
    shape=DIM if mode<2 else GENES
    pop=np.zeros((capacity,GENES))
    for j in range(capacity):
        for k in range(shape):
            pop[j,k]=np.random.normal()*(.13 if k<DIM or (k-DIM)%6==5 else .60)
    weights=np.empty(capacity)
    new=np.empty_like(pop)
    out=np.empty((len(checks),capacity,GENES))
    success=np.zeros(len(checks))
    seg=0
    total=0.
    for g in range(checks[-1]+1):
        if g==checks[seg]:
            out[seg]=pop
            success[seg]=total
            total=0.
            seg+=1
            if seg==len(checks):
                break
        sumw=0.
        for j in range(capacity):
            z=1.
            for a in range(years):
                c,e,b,d,p,s=env[g*years+a]
                reserve=bid(pop[j],c,e,b,d,mode)
                if p>=reserve:
                    z*=(2+p+(b+e*d)*s)/(2+b*s)
            weights[j]=1. if neutral else z
            sumw+=weights[j]
        total+=np.log(sumw/capacity)
        # Uniformly random rotation of a stratified grid
        stride=sumw/capacity
        spot=np.random.random()*stride
        source=0
        limit=weights[0]
        for j in range(capacity):
            while source<capacity-1 and spot>=limit:
                source+=1
                limit+=weights[source]
            new[j]=pop[source]
            for k in range(shape):
                if np.random.random()<mut:
                    new[j,k]+=np.random.normal()*(.044 if k<DIM or (k-DIM)%6==5 else .11)
            spot+=stride
        pop,new=new,pop
    return out,success


@njit(cache=True)
def prices(pop,inputs,mode):
    pred=np.empty((len(pop),len(inputs)))
    for j in range(len(pop)):
        for i in range(len(inputs)):
            c,e,b,d=inputs[i]
            pred[j,i]=bid(pop[j],c,e,b,d,mode)
    return pred


def rollout(k,mode,regime,checks=(0,64,256,1024),years=16,capacity=96,mut=.075,neutral=False,seed=705):
    env=stage(k,checks[-1]*years,regime)
    rng=int(np.random.SeedSequence([seed,k,mode]).generate_state(1)[0])
    return evolution(env,mode,capacity,years,mut,rng,np.asarray(checks),neutral)


def masks(inputs):
    c,e,b,d=inputs.T
    return dict(old=(c==e)&(b==B),
                repainted=(c==-e)&(b==B),
                inverted=(c==e)&(b==-B),
                all=(e!=0),split=e==0,base=(b==0)&(e!=0))
