"""Sequential self-distillation through independently trained teaching rewards."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from pathlib import Path
import numpy as np
import sys
from schools import SEEN, STATES, HOPS

NAMES = ['win','lose','space','process','broad','flips','corner','balance',
         'permuted','joint','untrained']
CAP = (1,16)
WIDTH = 16
TAUGHT = 128
SELECTED = (0,1,2,4,8,12)
MEASURE = ('energy','old_loss','scale_loss','same','earn','old_return','ratio',
           'cosine','teach','angle','direct_loss','direct_earn','direct_scale',
           'one_back','preserved','mass')


def trans(x):
    return x.swapaxes(-2,-1)


def panels(folder):
    with np.load(folder/'probe.npz') as h:
        y = h['cash'][:,0]-h['cash'][:,1]
    return y


def coordinates(folder,i,dtype=np.float32):
    with np.load(folder/f'space{i}.npz') as h:
        obs = h['features'].reshape(-1,STATES,WIDTH).astype(np.float64)
        rank = h['ranks'].reshape(-1)
    gram = trans(obs[:,:SEEN])@obs[:,:SEEN]
    # Whiten a second time to remove single-precision eigensolver residuals.
    # Take only the supported span. A missing axis is zero.
    v,q = np.linalg.eigh(gram)
    positive = v>.5
    np.testing.assert_array_equal(positive.sum(1), rank)
    mat = (q*(positive/np.maximum(v,.5)**.5)[:,None,:])@trans(q)
    return (obs@mat).astype(dtype),rank


def sq(x):
    return (x*x).mean(-2)


def prod(x,y):
    return (x*y).mean(-2)


def norm(x):
    return sq(x)**.5


def inner(x):
    return x[:,:SEEN]


def out(x):
    return x[:,SEEN:]


def starter(x,y,m=TAUGHT):
    a = x[:,:m].astype(np.float64)
    w = np.linalg.pinv(a,rcond=1.e-6)@y[:m]
    scale = (np.sum(w*w,axis=1,keepdims=True)/SEEN)**.5
    assert scale.min()>0
    return (w/scale).astype(x.dtype)


def correct(x):
    return x/np.maximum(norm(inner(x)),1.e-30)[:,None,:]


def profit(z,r):
    return .5*prod(np.sign(z),r)


def stats(a,y,b,p,change,t):
    # a, b, p are initial, current and direct restoration. Evaluate on future jobs.
    u,v,r = out(a),out(b),out(p)
    z = y[SEEN:]
    d = norm(u)
    size = norm(v)
    old = prod(v,u)/np.maximum(size*d,1.e-29)
    scale = out(correct(b))
    v0 = prod(np.sign(v),u)/np.abs(u).mean(1)
    return np.stack([sq(inner(b)),sq(u-v),sq(u-scale),.5+.5*prod(np.sign(v),np.sign(u)),
                     profit(v,z),v0,size/d,old,profit(u,z),t+np.zeros_like(v0),
                     sq(u-r),profit(r,z),sq(u-out(correct(p))),change,
                     sq(inner(a)-inner(b)),sq(u)],axis=-1)


def transfer(folder,y):
    first,rank = coordinates(folder,0)
    w = starter(first,y)
    a = first@w
    b,prev = a,first
    trial = []
    minimum = [rank]
    err = []
    for i in range(HOPS+1):
        if i>0:
            now,r = coordinates(folder,i)
            change = sq(inner(b))
            k = trans(inner(now))@inner(prev)
            w = k@w
            c = now@w
            err.append(abs(change-sq(inner(c))-sq(inner(b-c))).max())
            b = c
            p = now@(trans(inner(now))@inner(a))
            t = (k*k).sum((1,2))[:,None]/WIDTH
            prev = now
            minimum.append(r)
        else:
            p = a
            t = rank[:,None]/WIDTH
            change = sq(inner(a))
        if i in SELECTED:
            vals = stats(a,y,b,p,change,t)
            assert np.isfinite(vals).all()
            trial.append(vals.reshape(2,3,len(NAMES),8,12,len(MEASURE)).mean(-2))
    assert max(err)<.0001
    return dict(values=trial,rank=minimum,residual=max(err))


if __name__=='__main__':
    for v in map(int,sys.argv[2:]):
        n,k=divmod(v,1000)
        folder = Path(sys.argv[1])/'chain'/str(n)/str(k)
        np.savez(folder/'carry.npz',**transfer(folder,panels(folder)))
        print(v,flush=True)
