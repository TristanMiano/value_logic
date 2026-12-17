"""How much of a hidden assignment can be recovered from anonymous total bills?

Generate experimental bills exactly once per case. Pass observations, never
the locations of the chosen pair, to the two anonymous estimation routines.
"""
from pathlib import Path
import sys
import numpy as np

N = 6
STEPS = (64,256,1024,4096,16384)
WORLDS = ('ordinary','near','match','balanced','paid','noisy','roles','large','reverse')
TOOLS = ('first','variance','crossfit','random','twinned','unequal','reveal','third','oracle')
SITUATIONS = ('two','three','six','free','same')
H = 1.5
FIELDS = ('cosA','cosB','errA','errB','mean','priority','absB','best','sacrifice')
MAX = np.triu_indices(N,k=1)
MOMENTS = np.arange(N)/(N-1)*2-1
C = (N+1)/(3*(N-1))


def unit(x):
    return x/np.maximum(np.linalg.norm(x,axis=-1,keepdims=True),1.e-12)


def customers(k,kind):
    g = np.random.default_rng([7648,k])
    raw = g.normal(size=(3,N))
    a,b,v = unit(raw-raw.mean(1,keepdims=True))*np.sqrt(N)
    sigma = .25
    if kind=='near':
        b *= .20
    if kind=='match':
        b *= 0.
    if kind=='balanced':
        b = g.permutation([-1.,1.]*(N//2))
        a = b*g.choice([-1.,1.])
    if kind=='paid':
        # More valuable means systematically more controversial.
        a = .6*b+.8*a
    if kind=='noisy':
        sigma = 1.5
    if kind=='large':
        b *= 3
    return a,b,v,sigma


def sample(k,kind,size,repeat=0):
    a,b,v,sigma = customers(k,kind)
    # The stream of orders does not adapt to earlier receipts.
    g = np.random.default_rng([8457,k,repeat])
    rank = g.random((size,N)).argsort(1).argsort(1)
    pair = g.random((size,N)).argsort(1)[:,:3]
    high = np.take_along_axis(rank,pair,1).argsort(1)
    where = np.arange(size)
    low,top = np.sort(np.take_along_axis(rank,pair[:,:2],1),axis=1).T
    i = (rank==top[:,None]).argmax(1)
    j = (rank==low[:,None]).argmax(1)
    i3 = pair[where,high[:,2]]
    j3 = pair[where,high[:,0]]
    signs = g.choice(np.array([-1.,1.]),(size,N))
    tilt = .5*g.choice(np.array([-1.,1.]),size)
    shock = sigma*g.normal(size=size)
    if kind=='roles':
        shock = shock*(1.2+v[i]*.5)**2
    if kind=='reverse':
        # Deliberate confound. The difference of the variances under an
        # orientation swap is -2*(A_i+A_j)*(B_i-B_j).
        mask = (a[i]+a[j])*(b[i]-b[j])
        shock *= np.sqrt(sigma**2+np.abs(mask)-mask)/sigma
    f = a+b
    h = a-b
    base = .5*(f[i]+h[j])
    W = base+shock
    offset = H*(signs[where,i]-signs[where,j])*.5
    tagged = W+offset
    # Vary the weight on the two receipts AFTER the decision.
    share = W+.5*tilt*(f[i]-h[j])
    three = .5*(f[i3]+h[j3])+shock
    data = dict(rank=rank,W=W,Y=tagged,signs=signs,weight=tilt,Z=share,
                V=three,offset=offset,i=i,j=j)
    return data


def lin(x,y,ridge=.0):
    # Partial identifiability: only fit the centered slopes.
    a = x-x.mean(0)
    b = y-y.mean()
    gram = a.T@a
    return np.linalg.pinv(gram+np.eye(len(gram))*ridge,rcond=1.e-9,hermitian=True)@(a.T@b)


def first(rank,W):
    b = lin(MOMENTS[rank]/N,W)
    return np.zeros(N),b


def second(rank,W,independent=False):
    if independent:
        half = len(W)//2
        x,y = rank[:half],rank[half:]
        a1,b1 = moment(x,W[:half],first(y,W[half:])[1])
        a2,b2 = moment(y,W[half:],first(x,W[:half])[1])
        return .5*(a1+a2),.5*(b1+b2)
    return moment(rank,W,first(rank,W)[1])


def moment(rank,W,b):
    # Conditional second moment. Fit pair-sum coefficients using first-stage
    # disputed estimates. Include an intercept and fix the zero of A.
    s = np.sign(rank[:,:,None]-rank[:,None,:])
    x = np.einsum('tij,ij->ti',s,b[:,None]-b[None,:])/(N*(N-1))
    x -= x.mean(1,keepdims=True)
    return lin(x,(W-W.mean())**2,.05),b


def tag(rank,Y,signs,h=H):
    l = MOMENTS[rank]
    A = l*signs
    # Center the empirical second moment against all samples. The
    # population moment is unchanged by subtracting its constant mean.
    square = (Y-Y.mean())**2
    m = A.T@(square-square.mean())/len(Y)
    # The known rank/sign mean of the random offset reduces noise in B.
    X = l/N
    conditional = h*(signs*l).sum(1)/N
    return (m-m.mean())*N*(N-1)/h/C/(N-2),lin(X,Y-conditional)


def twins(rank,Y,reverse,signs,h=H):
    # Repeat the accounts with opposite signs and the same receipts.
    l = MOMENTS[rank]
    y = .5*(Y+reverse)
    square = .5*((Y-y.mean())**2-(reverse-y.mean())**2)
    m = (l*signs).T@square/len(Y)
    return (m-m.mean())*N*(N-1)/h/C/(N-2),first(rank,y)[1]


def shares(rank,Z,weight):
    # With unequal billing, conditional expectation at zero-centered means:
    # (l.B + tilt*l.A)/n. Fit any unknown B offset as a nuisance.
    l = MOMENTS[rank]
    c = lin(np.column_stack([l*weight[:,None]/N,l/N,weight]),Z)
    return c[:N],c[N:2*N]


def logs(i,j,W):
    x,y = np.eye(N)[i],np.eye(N)[j]
    c = lin(.5*np.column_stack([x+y,x-y]),W)
    return c[:N],c[N:]


def larger(rank,V):
    from extremes import rank_weights
    x,y = rank_weights(N,3)
    c = lin(np.column_stack([x[rank],y[rank]]),V)
    return c[:N],c[N:]


def reconstruct(d,k,kind):
    a,b,_,_ = customers(k,kind)
    r,W,Y = d['rank'],d['W'],d['Y']
    half = slice(0,len(r)//2)
    values = [first(r,W),second(r,W),second(r,W,True),
              tag(r,Y,d['signs']),
              twins(r[half],Y[half],(W-d['offset'])[half],d['signs'][half]),
              shares(r,d['Z'],d['weight']),
              logs(d['i'],d['j'],W),larger(r,d['V']),(a,b)]
    res = np.stack(values)
    assert res.shape==(len(TOOLS),2,N)
    assert np.isfinite(res).all()
    return res


def offers(v,method):
    # Probabilities for each item under each use, from the fitted values alone.
    from extremes import rank_weights,optimal
    a,b = v.transpose(1,0,2)
    if method=='two':
        order = b.argsort(kind='stable').argsort(kind='stable')
    elif method=='three':
        order = np.stack([optimal(x,y,3)[0] for x,y in zip(a,b)])
    elif method in ('free','same','six'):
        hi,lo = a+b,a-b
        if method=='same':
            return tuple([np.eye(N)[a.argmax(1)]]*2)
        if method=='free':
            return np.eye(N)[hi.argmax(1)],np.eye(N)[lo.argmax(1)]
        x = hi[:,:,None]+lo[:,None,:]-1.e6*np.eye(N)
        i,j = divmod(x.reshape(len(x),-1).argmax(1),N)
        return np.eye(N)[i],np.eye(N)[j]
    else:
        raise ValueError(method)
    u,v = rank_weights(N,2 if method=='two' else 3)
    return (u+v)[order],(u-v)[order]


def test(v):
    a,b = v[-1]
    score = []
    for rule in SITUATIONS:
        high,low = offers(v,rule)
        morning = high@(a+b)
        evening = low@(a-b)
        x = np.stack([(morning+evening)/2,morning,evening,((high+low)@a)/2,
                      ((high-low)@b)/2],-1)
        assert x[:,0].max()<=x[-1,0]+1.e-7
        score.append(x)
    y = np.stack(score,1)
    facts = np.column_stack([(unit(v)*unit(v[-1])).sum(-1),
                          ((v-v[-1])**2).mean(-1)])
    return y,facts


def simulate(k,kind,steps=STEPS,rep=0):
    d = sample(k,kind,max(steps),rep)
    raw = [reconstruct({f:y[:q] for f,y in d.items()},k,kind) for q in steps]
    money,knowledge = zip(*(test(v) for v in raw))
    return np.stack(money),np.stack(knowledge),raw


def run(work,k):
    scores,facts,raw = zip(*(simulate(k,t) for t in WORLDS))
    path = Path(work)/'bills'
    path.mkdir(exist_ok=True)
    np.savez(path/f'w{k}.npz',scores=scores,facts=facts,raw=raw)


if __name__=='__main__':
    for k in map(int,sys.argv[2:]):
        run(sys.argv[1],k)
