"""Contest and lineage challenge. Sampling offspring in proportion to resources.
Run within a population of settlements, each an average of many survey contracts."""
from study import *
from numba import njit


def index():
    s,t=ideal(),ideal(m=0)
    S,T=h(s)-.5*M*s**2,h(t)-F
    return s,t,S,T


@njit(cache=True)
def contest(key,S,T,r,k,founders=2048,generations=600,scale=1.,refresh=0.):
    # Number descended from the active design, with and without the early interest.
    np.random.seed(key)
    ready=founders//2
    erased=0
    ys=np.zeros((generations,4))
    for g in range(generations):
        hold=founders-ready-erased
        a=ready*(k+scale*T)
        b=erased*k
        c=hold*(k+scale*S)
        fresh=(1-r)*a+refresh*b
        lost=a*r+b*(1-refresh)
        assert min(a,b,c,fresh,lost)>=0
        ys[g,:]=np.array([ready/float(founders),erased/float(founders),
                        hold/float(founders),(a+b)/(a+b+c)])
        ready=np.random.binomial(founders,min(fresh/(a+b+c),1.))
        erased=0 if lost==0 else np.random.binomial(founders-ready,min(1.,lost/(lost+c)))
    return ys


def expected(s,t,r,k,stop):
    W,U=k+s,k+t
    rho=(1-r)*U
    # original active lineage, its erased descendants, competing resistant lineage
    active=(rho/W)**stop
    null=(k/W)**stop
    miss=r*U/W*(active-null)/((rho-k)/W) if abs(rho-k)>1.e-10 else r*U/W*stop*(k/W)**(stop-1)
    return np.array([active,miss,1])/(1+active+miss)


@njit(cache=True)
def develop(key,k,r,rate=.15,sigma=.06,pop=384,gens=800,arrival=0,
            f=.05):
    # Same shock stream between rates and transfer rules.
    # Offspring inherits parental starting bid unless copying the adult
    # record of its parent, a reproductive peer or a uniform peer.
    np.random.seed(key)
    ps=np.random.random((pop,2))
    stats=np.empty((gens,9))
    for g in range(gens):
        p=ps[:,0];w=ps[:,1]
        z=np.where((1-w)*p>math.sqrt(2*f/M),p*w,p)
        score=A*(1-(1-Q*p)**N)-.5*(N*p*p+M*z*z)-f*(p!=z)
        merit=k+score
        assert merit.min()>0
        # weighted offspring and two unrelated alternatives
        bins=np.cumsum(merit)
        parent=np.searchsorted(bins,np.random.random(pop)*bins[-1])
        other=np.searchsorted(bins,np.random.random(pop)*bins[-1])
        uniform=np.random.randint(0,pop,pop)
        inherited=np.random.random(pop)<r
        born=np.empty_like(ps)
        for j in range(pop):
            i=parent[j]
            source=i if arrival==0 else (other[j] if arrival==1 else uniform[j])
            born[j,0]=z[source] if inherited[j] else p[i]
            born[j,1]=w[i]
        var=np.random.normal(0.,sigma,(pop,2))
        mask=np.random.random((pop,2))<rate
        edited=(p!=z)
        new=1.-np.abs((born+mask*var)%2.-1.)
        # Separate reproduction, adjustment through copying, mutation.
        stats[g,:]=np.array([p.mean(),w.mean(),z.mean(),edited.mean(),score.mean(),
            p[parent].mean()-p.mean(),born[:,0].mean()-p[parent].mean(),
            new[:,0].mean()-born[:,0].mean(),((1.-w)*p).mean()])
        ps=new
    return stats


def history(keys,cases,stop=800):
    rows=[]
    for k in keys:
        for label,params in cases.items():
            x=develop(k,gens=stop,**params)
            for start in range(0,stop,100):
                z=x[start:start+100].mean(0)
                rows.append(dict(seed=k,arm=label,start=start,**dict(zip(
                  'p w adult pay surplus b c d willingness'.split(),z))))
    return pd.DataFrame(rows)


if __name__=='__main__':
    s,t,S,T=index()
    for k in [10.,17.,30.,60.]:
        print(k,(T-S)/(k+T),contest(5,S,T,.025,k)[-1])
    cases={f'{k}-{i}':dict(k=k,r=r,arrival=i) for k in [10.,17.,30.,60.] for r in [.025] for i in (0,1)}
    d=history(range(6),cases)
    print(d[d.start==700].groupby('arm').mean().round(5).to_string())
