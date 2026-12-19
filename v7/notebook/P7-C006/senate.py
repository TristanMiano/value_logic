"""Three clients, three schools. Rank, influence and exchange choices."""
import numpy as np
from itertools import combinations

PANELS=np.array(list(combinations(range(26),3)))
EDGES=np.array([[1,-1,0],[0,1,-1],[-1,0,1]])


def grid(slots):
    return np.array([[a,b,slots-a-b] for a in range(slots+1)
                      for b in range(slots+1-a)],float)/slots


def signs(matrix,groups=PANELS):
    # matrix: ... x 3 schools x 26 clients.
    z=np.swapaxes(matrix,-1,-2)[...,groups,:]
    d=z[...,:2]-z[...,2:3]
    a=np.roll(d,-1,axis=-2)
    b=np.roll(d,1,axis=-2)
    det=a[...,0]*b[...,1]-b[...,0]*a[...,1]
    # General position only. Record ties separately.
    span=np.linalg.norm(a,axis=-1)*np.linalg.norm(b,axis=-1)
    scaled=det/np.maximum(span,1.e-12)
    trapped=np.maximum(scaled.min(-1),(-scaled).min(-1))
    votes=((z@EDGES.T)>0).sum(-2)
    pure=(votes.min(-1)>=2)|(votes.max(-1)<=1)
    # When all strict and general position, unique client against
    # the common sign of the other two determinants is the median.
    s=np.sign(det)
    judge=np.argmin(s*s.sum(-1,keepdims=True),axis=-1)
    degenerate=(abs(scaled).min(-1)<1.e-8)
    pairs=np.median(z@EDGES.T,axis=-2)
    return trapped,pure,judge,degenerate,pairs


def choose(X):
    # X: portfolios x portfolios x condition, require same voting side
    # for all conditions. Find the most robust directed triangle.
    m=X.min(-1)
    val=np.minimum(np.minimum(m[:,:,None],m[None,:]),m.T[:,None,:])
    i,j,k=np.unravel_index(np.argmax(val),val.shape)
    return val.max(),[i,k,j]


def edges(x,S,adjustment=.4):
    # x: board sizes x blocks x three schools x clients
    # output: portfolios x portfolios x sizes x clients
    d=S[:,None,:]-S[None,:,:]
    a=np.einsum('ijm,smk->ijsk',d,x.mean(1))
    t=x-x.mean(1,keepdims=True)
    cov=np.einsum('snmk,snlk->smlk',t,t)/len(x[0])
    sd=np.einsum('ijm,smlk,ijl->ijsk',d,cov,d,optimize=True)
    return a-adjustment*np.sqrt(np.maximum(sd,0.))


def search(x,S,adjustment=.4):
    exact,pure,_,_,pairs=signs(x.mean(1))
    ids=np.flatnonzero((exact.min(0)>0.)&(~pure.any(0)))
    v=edges(x,S,adjustment)
    results=[]
    for j in ids:
        # Same supporters across both sizes for every majority.
        m=np.partition(v[:,:,:,PANELS[j]].min(2),1,axis=-1)[:,:,1]
        value,idx=choose(m[...,None])
        results.append((float(value),int(j),idx))
    return sorted(results,reverse=True)
