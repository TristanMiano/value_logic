"""Does successive transfer isolate useful and replicable directions?"""
from carry import *
from prizes import BASIS

FILTER = ('initial','successor','loudest','four','near','recurring','stable4','average',
          'singular','omit','survivor','full','ridge','sign','fortune','balance','now',
          'last','refit','direct','consensus','ridgesum','early','raw')
SPECTRUM = ('top','second','effective','prevalence','forward','later','charge','direct',
            'original','projected','fidelity','guess','variance','one','front','turn')
ORDERS = ('gain','agree','share','size','loss','correlate','direction')
N = len(NAMES)


def normal(x):
    return x/np.maximum(np.sum(x*x,axis=-2,keepdims=True)**.5,1.e-22)


def stats(filter_vector,y,base):
    # Ties split across both choices. Regret here is in price units prior
    # to resetting scale. All labels recomputed for fresh cases only.
    u,v=out(base),out(filter_vector)
    cost = y[SEEN:]
    sign = np.sign(v)
    z = np.sign(u)
    gain = .5*prod(sign,cost)
    other = prod(sign,u)/abs(u).mean(1)
    corr = (normal(v)*normal(u)).sum(1)
    info = [gain,.5+.5*prod(sign,z),other,norm(v),sq(u-v),corr,
            prod(sign,cost)/np.maximum(abs(cost).mean(0),1.e-9)]
    assert len(info)==len(ORDERS)
    return np.stack(info,-1).reshape(len(base),8,12,len(info)).mean(-2)


def data(folder,layer=-1):
    def features(i):
        b,_ = coordinates(folder,i,np.float64)
        return b.reshape(2,3,N,STATES,WIDTH)[1,layer]
    arr = [features(i) for i in range(HOPS+1)]
    with np.load(folder/'probe.npz') as h:
        basis = h['b'][:,0].astype(float)-h['b'][:,1]
    return arr,panels(folder).astype(float),basis


def price(x,y,m=TAUGHT,penalty=0.):
    a=x[:,:m]
    reg=penalty*(m/SEEN)*np.eye(x.shape[2])
    return np.linalg.pinv(trans(a)@a+reg,rcond=1.e-10)@(trans(a)@y[:m])


def standard(x):
    return x/np.maximum(np.sum(inner(x)**2,axis=1,keepdims=True)**.5,1.e-8)


def study(folder):
    arr,y,b=data(folder)
    a=arr[0]
    w=starter(a,y)
    original=a@w
    conditions=dict(initial=original)
    link = np.eye(WIDTH)[None]
    avg = original.copy()
    ridge0 = a@price(a,y,penalty=3.)
    average = correct(ridge0)
    signals = []
    for year in range(1,HOPS+1):
        here = arr[year]
        link = (trans(inner(here))@inner(arr[year-1]))@link
        rough = trans(inner(here))@inner(a)
        signals.append(trans(rough)@rough)
        avg += here@starter(here,y)
        average += correct(here@price(here,y,penalty=3.))
        if year==1:
            conditions['early'] = here@ (link@w)
    last = arr[-1]
    cascade = last@(link@w)
    conditions['successor'] = cascade
    conditions['average'] = avg/len(arr)
    conditions['ridgesum'] = average/len(arr)
    conditions['full'] = a@starter(a,y,SEEN)
    conditions['last'] = last@starter(last,y)
    conditions['ridge'] = correct(ridge0)
    conditions['direct'] = last@(trans(inner(last))@inner(original))
    conditions['loudest'] = a[:,:,-1:]@w[:,-1:]
    conditions['four'] = a[:,:,-4:]@w[:,-4:]
    recurr = np.mean(signals,0)
    _,near = np.linalg.eigh(signals[0])
    _,cohort = np.linalg.eigh(recurr)
    for label,p in [('near',near[:,:,-1:]),('recurring',cohort[:,:,-1:]),
                    ('stable4',cohort[:,:,-4:])]:
        conditions[label] = a@(p@(trans(p)@w))
    conditions['consensus'] = a@(recurr@w)
    conditions['refit'] = correct((a@cohort[:,:,-4:])@price(a@cohort[:,:,-4:],y))
    # Leading input and output singular vectors of the composed transfer.
    u,s,vt=np.linalg.svd(link,full_matrices=False)
    passed = trans(vt[:,:1])@(vt[:,:1]@w)
    first = a@trans(vt[:,:1])
    end = last@u[:,:,:1]
    conditions['singular']=last@(link@passed)
    conditions['omit']=last@(link@(w-passed))
    conditions['survivor']=a@passed
    # Simple competitors. The realized margin is an oracle at decision
    # time. Immediate options and encoded afterstate costs are available.
    for tag,idx in [('sign',[22]),('fortune',[1]),('balance',[27]),('now',range(22,32))]:
        raw = standard(b[None,:,idx].reshape(1,STATES,-1))
        values = raw@price(raw,y)
        conditions[tag]=np.broadcast_to(correct(values),cascade.shape)
    # Raw two-board contrast with a single held fixed penalty, no auxiliary outcomes.
    with np.load(folder/'probe.npz') as h:
        post = h['y']
        fe = np.stack((post==1,post==-1),-1).reshape(len(post),2,-1).astype(float)
        raw=standard((fe[:,0]-fe[:,1])[None])
        values=raw@price(raw,y,penalty=3.)
        conditions['raw']=np.broadcast_to(correct(values),cascade.shape)
    assert set(FILTER)==set(conditions)
    spectra=(s*s)
    power=spectra.sum(1)
    # Relative job contributions of physical outcomes are descriptive.
    def corr(x,z):
        return (trans(normal(out(x)))@normal(out(z)))[:,0]
    causes=corr(end,b[None])
    links=corr(first,b[None])
    scale=abs(corr(first,end))[:,0]
    top=spectra[:,0]/power
    rank=power**2/(spectra*spectra).sum(1)
    var=((vt[:,:1]@w)**2).mean((1,2))/SEEN
    one=abs((vt[:,:1]@near[:,:,-1:])[:,0,0])
    theory=abs((vt[:,:1]@cohort[:,:,-1:])[:,0,0])
    compare=sq(inner(conditions['singular'])).mean(1)/sq(inner(cascade)).mean(1)
    field=[s[:,0],s[:,1],rank,top,scale,compare,var,power/WIDTH,
           abs(links[:,1]),abs(causes[:,1]),abs(causes[:,22]),theory,
           abs(vt[:,0,-1]),one,abs(causes[:,27]),abs(causes[:,16])]
    assert len(field)==len(SPECTRUM)
    scores=np.stack([stats(conditions[name],y,original) for name in FILTER])
    assert np.isfinite(scores).all()
    np.savez(folder/'distill.npz',scores=scores,corr=abs(causes),early=abs(links),
             s=s,profiles=np.stack(field,1))


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        study(Path(sys.argv[1])/'chain'/str(n)/str(k))
        print(v,flush=True)
