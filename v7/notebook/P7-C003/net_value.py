"""Neural proposal generators. Independent reward and validation histories.

CPU double precision. One tanh hidden layer with all weights learned by
batch Adam; dimension zero denotes an affine least-squares baseline. The
observations for each learner are reused across width and update budgets.
P7-C003 · Codex (GPT-6).
"""
from itertools import product
import numpy as np


def domain(dim, levels):
    return np.array(list(product(np.linspace(0,1,levels),repeat=dim)))


def frequency(X):
    pmf = np.zeros((len(X),X.shape[1]+1))
    pmf[:,0] = 1.
    for p in X.T:
        old = pmf.copy()
        pmf *= 1.-p[:,None]
        pmf[:,1:] += old[:,:-1]*p[:,None]
    return np.cumsum(pmf[:,1:][:,::-1],axis=1)[:,::-1]


def histories(X, laws, seed, examples, audits):
    # Independent Bernoulli trials per prospect. Threshold distributions
    # are used only by the simulator and to evaluate population accuracy.
    truth = np.asarray(laws) @ frequency(X).T
    truth = np.clip(truth,0,1)
    def draw(n,j):
        return np.array([np.random.default_rng([seed,b,j]).binomial(n,t)
                         for b,t in enumerate(truth)],dtype=float)/n
    return truth,draw(examples,0),draw(audits,1)


def init(B,d,w,seed):
    a = np.array([np.random.default_rng([seed,j,w,3]).normal(size=(d+2,w))
                  for j in range(B)])
    a[:,:d]/=np.sqrt(d)
    a[:,d]*=.6
    a[:,d+1]/=np.sqrt(w)
    return a, np.full((B,1),.5)


def output(X, a, c):
    # Last two rows of a store hidden biases and readout weights.
    v = np.tanh(X @ a[:,:-2] + a[:,None,-2])
    return (v @ a[:,-1,:,None])[...,0]+c


def loss_grad(X,Y,a,c,reg):
    v = np.tanh(X @ a[:,:-2] + a[:,None,-2])
    error = (v @ a[:,-1,:,None])[...,0]+c - Y
    loss = .5*(error**2).mean(axis=1)+.5*reg*(a*a).sum(axis=(1,2))
    dedy = error/len(X)
    da = np.empty_like(a)
    residual = dedy[...,None]*a[:,None,-1]*(1.-v*v)
    da[:,:-2] = X.T @ residual
    da[:,-2] = residual.sum(axis=1)
    da[:,-1] = (dedy[:,None,:] @ v)[:,0]
    return loss,da+reg*a,dedy.sum(axis=1,keepdims=True)


def train(X,Y,width,seed,stops=(12,48,192,768),reg=.0001,rate=.03,
          fixed=False,chunk=24):
    B,d=len(Y),X.shape[1]
    X = 2*X-1
    if width==0:
        design=np.column_stack([X,np.ones(len(X))])
        coef=np.linalg.lstsq(design,Y.T,rcond=None)[0]
        return np.clip((design@coef).T[None],0.,1.)
    pred = np.empty((len(stops),*Y.shape))
    a0,c0 = init(B,d,width,seed)
    for j in range(0,B,chunk):
        sl=slice(j,min(B,j+chunk))
        a,c=a0[sl],c0[sl]
        params=(a,c)
        m=[np.zeros_like(u) for u in params]
        s=[np.zeros_like(u) for u in params]
        for k in range(1,stops[-1]+1):
            _,da,dc = loss_grad(X,Y[sl],a,c,reg)
            if fixed:
                da[:,:-1]=0.
            for z,(u,v) in enumerate(zip(params,(da,dc))):
                m[z]=.9*m[z]+.1*v
                s[z]=.999*s[z]+.001*v*v
                u-=rate*(m[z]/(1-.9**k))/(np.sqrt(s[z]/(1-.999**k))+1e-8)
            if k in stops:
                pred[stops.index(k),sl]=output(X,a,c)
    return np.clip(pred,0.,1.)


def center(Y):
    return Y-Y.mean(axis=-1,keepdims=True)


def assess(learned, audit, truth, alpha=.8, bonus=.1):
    # Choose scale by one more round of paid outcome comparisons.
    f,y,t = center(learned),center(audit),center(truth)
    norm = (f*f).mean(axis=-1)
    scale = np.clip((f*y).mean(axis=-1)/np.maximum(norm,1e-15),0,1.75)
    # Conditional and universal increments have respective amplitudes
    # bonus and alpha*bonus times the calibrated prediction.
    core = f*scale[...,None]
    threshold = alpha*(1-alpha)*bonus**2*(core*(y-.5*core)).mean(axis=-1)
    def net(A):
        objective=bonus*t
        return (A*(objective-.5*A)).mean(axis=-1)
    gated = alpha*net(bonus*core)
    general = alpha*net(alpha*bonus*core)-(1-alpha)*.5*((alpha*bonus*core)**2).mean(axis=-1)
    return core,threshold,dict(skill=1.-((f-t)**2).mean(axis=-1)/(t*t).mean(axis=-1),
                   uncalibrated=((learned-truth)**2).mean(axis=-1),
                   raw=((f-t)**2).mean(axis=-1),scale=scale,gated=gated,
                   general=general,actual=gated-general)


def checks():
    X = domain(3,3)
    rng=np.random.default_rng(8539)
    Y=rng.random((3,len(X)))
    a,c=init(3,3,5,4)
    L,da,dc=loss_grad(X,Y,a,c,.0001)
    for u,g in ((a,da),(c,dc)):
        for index in np.ndindex(u.shape):
            old=u[index]
            u[index]=old+1e-6
            hi=loss_grad(X,Y,a,c,.0001)[0].sum()
            u[index]=old-1e-6
            lo=loss_grad(X,Y,a,c,.0001)[0].sum()
            u[index]=old
            assert abs((hi-lo)/2e-6-g[index])<2e-8
    assert np.allclose(frequency(X)[:,0],1-np.prod(1-X,axis=1))
    assert np.allclose(frequency(X)[:,-1],np.prod(X,axis=1))


if __name__=='__main__':
    checks()
