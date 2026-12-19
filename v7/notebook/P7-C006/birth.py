"""Evolution of a scalar judgment. The only hereditary object is a network.
No test thresholds or private or collective price targets enter training.
"""
import numpy as np
from numba import njit

FEATURES=8
SHARE=.75


@njit(cache=True)
def weather():
    f=np.random.uniform(.12,.28)
    g=np.random.uniform(.3,1.)
    h=np.random.uniform(.03,.97)
    k=np.random.random()
    z=np.random.random()
    if np.random.random()<.12:h=0.
    if k<.22:k=0.
    elif k>.52:k=1.
    else:k=(k-.22)/.3
    return f,g,h,k,z


@njit(cache=True)
def features(env):
    f,g,h,k,z=env
    x=np.empty((4,FEATURES))
    for j in range(4):
        x[j,0]=2*(j//2)-1
        x[j,1]=2*(j%2)-1
        x[j,2]=(f-.2)*12.5
        x[j,3]=(g-.65)/.35
        x[j,4]=2*h-1
        x[j,5]=2*k-1
        x[j,6]=2*z-1
        x[j,7]=1.
    return x


@njit(cache=True)
def prices(dna,x,width,price):
    for j in range(4):
        s=dna[0]*x[j,0]
        for d in range(1,FEATURES):s+=dna[d]*x[j,d]
        for i in range(width):
            p=FEATURES+(FEATURES+1)*i
            u=0.
            for d in range(FEATURES):
                u+=dna[p+d]*x[j,d]
            s+=dna[p+FEATURES]*np.tanh(u)
        price[j]=min(1.,max(0.,s))


@njit(cache=True)
def scope(price,h):
    # Eligibility (use) independent of ability to supply the service oneself.
    s=SHARE*((1-h)*price[1]+h*price[3])
    benefit=h*((1-SHARE)*price[2]+SHARE*price[3])
    costs=0.
    for j in range(4):
        costs+=(h if j>=2 else 1-h)*(SHARE if j%2 else 1-SHARE)*price[j]**2
    return s,benefit,.5*costs


@njit(cache=True)
def returns(f,g,k,z,s):
    return f*(1.+g*(k*s+(1-k)*z))**2


@njit(cache=True)
def edit(v,width,scale):
    # Sparse mutations and occasional changes at every site.
    prob=.12
    if np.random.random()<.15:prob=1.
    for i in range(len(v)):
        if np.random.random()<prob:
            sd=scale
            if i>=FEATURES and (i-FEATURES)%(FEATURES+1)!=FEATURES:
                sd*=4.
            if i>=FEATURES and (i-FEATURES)%(FEATURES+1)==FEATURES:
                sd/=max(1.,np.sqrt(width/4.))
            v[i]+=sd*np.random.normal()


@njit(cache=True)
def evolve(seed,width,pop,batches,snaps,rho):
    assert pop%4==0
    n=FEATURES+(FEATURES+1)*width
    genes=np.empty((pop,n))
    other=genes.copy()
    p=np.empty(4)
    np.random.seed(seed)
    for i in range(pop):
        for d in range(n):
            scale=.05
            if d>=FEATURES:
                scale=.4 if (d-FEATURES)%(FEATURES+1)!=FEATURES else .07/np.sqrt(width)
            genes[i,d]=np.random.normal()*scale
        genes[i,FEATURES-1]+=.15
    # Separate random streams so opportunities coincide across widths.
    np.random.seed(seed+1800000)
    x=np.empty((snaps[-1],batches,5))
    for t in range(len(x)):
        for b in range(batches):
            env=weather()
            for i in range(5):x[t,b,i]=env[i]
    np.random.seed(seed+3600000)
    record=np.empty((len(snaps),pop,n))
    fit=np.empty(pop)
    i=0
    for t in range(snaps[-1]+1):
        if t==snaps[i]:
            record[i]=genes
            i+=1
        if t==snaps[-1]:break
        fit[:]=0.
        # All variants face identical economies against the same incumbent.
        for b in range(batches):
            env=x[t,b]
            f,g,h,k,z=env
            panel=features(env)
            prices(genes[0],panel,width,p)
            ref,_,_=scope(p,h)
            for d in range(pop):
                prices(genes[d],panel,width,p)
                supply,benefit,cost=scope(p,h)
                price=returns(f,g,k,z,(1-rho)*ref+rho*supply)
                fit[d]+=price*benefit-cost
        rank=np.argsort(-fit)
        scale=.045*(1.+t/120.)**(-.4)
        for j in range(pop):
            other[j]=genes[rank[j%(pop//4)]]
            if j>=pop//4:
                a=np.random.random()
                edit(other[j],width,scale*(.22 if a<.3 else 3. if a>.85 else 1.))
        genes,other=other,genes
    return record


@njit(cache=True)
def evaluate(dna,width,environments):
    # Return all bids, and the endogenous material price, change in service,
    # gross service to members and deployment net.
    n=len(environments)
    z=np.empty((len(dna),n,8))
    for b in range(n):
        env=environments[b]
        x=features(env)
        f,g,h,k,a=env
        for i in range(len(dna)):
            p=z[i,b,:4]
            prices(dna[i],x,width,p)
            s,benefit,cost=scope(p,h)
            price=returns(f,g,k,a,s)
            z[i,b,4]=price
            z[i,b,5]=2*g*k*np.sqrt(f*price)*benefit
            z[i,b,6]=s
            z[i,b,7]=price*benefit-cost
    return z


def design(seed,n):
    rng=np.random.default_rng(seed)
    trials=rng.uniform(0.,1.,(n,5))
    trials[:,0]=.12+.16*trials[:,0]
    trials[:,1]=.30+.70*trials[:,1]
    trials[:,2]=.03+.94*trials[:,2]
    trials[trials[:,3]<.22,3]=0.
    trials[trials[:,3]>.52,3]=1.
    return trials
