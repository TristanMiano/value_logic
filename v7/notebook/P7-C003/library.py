"""Guess and avoid histories, private purchases and trainable report appraisals.
P7-C003 · Codex (GPT-6). Never give the learner its task label or optimal bid.
"""
import numpy as np


def questions(seed,samples,d,m=2,kind='uniform'):
    rng=np.random.default_rng(seed)
    if m==2 and kind=='uniform':
        s=rng.uniform(size=(samples,1,d))
        return np.concatenate([s,1-s],axis=1)
    s=rng.gamma(.3,1.,size=(samples,m,d))
    return s/s.sum(axis=1,keepdims=True)


def view(X):
    # X[...,answer,state]. Uniform prior. Zero mass rows are harmless.
    w=X.mean(axis=-1)
    Z=X/np.maximum(w[...,None],1e-16)-1.
    Z=np.where(w[...,None]>0,Z,0.)
    return w,Z


def log(seed,samples,d,n,sign,answers=2):
    X=questions([seed,0],samples,d,answers)
    w,Z=view(X)
    baseline=1/d if sign==1 else (1.-1/d)
    # Integrate out the state and sample the same observable process.
    # The informed policy takes the best guess or safest avoidance action.
    chance=baseline+np.max(Z*sign,axis=-1)/d
    rng=np.random.default_rng([seed,1])
    amount=rng.multinomial(n,w)
    receipts=rng.binomial(amount, np.clip(chance,0.,1.))
    # Records are total gain in each branch per initial inquiry.
    return w,Z,(receipts-amount*baseline)/n


def batches(seeds,d,n,samples=512,answers=2):
    return tuple(np.stack(items) for items in zip(*[
        log(int(s),samples,d,n,(-1)**k,answers)
        for k,s in enumerate(seeds)]))


def sorted_fit(data,branch,ridge=1.e-6):
    w,z,y=data
    A=np.sort(z,axis=-1)*w[...,None]
    if not branch:
        A=A.sum(axis=2,keepdims=True)
        y=y.sum(axis=2,keepdims=True)
    A=A.reshape(len(A),-1,A.shape[-1])
    y=y.reshape(len(y),-1,1)
    H=A.transpose(0,2,1)
    return np.linalg.solve(H@A+ridge*np.eye(A.shape[-1]),H@y)[...,0]


def payoff(model,w,z):
    h=model(z)
    return (h*w).sum(axis=-1)


def inverse(model,X):
    w,z=view(X)
    return payoff(model,w,z)


def ordered(weights):
    def apply(z):
        return np.einsum('...d,kd->k...',np.sort(z,axis=-1),weights)
    return apply


def target(w,z,sign):
    return (w*np.max(sign*z,axis=-1)).sum(axis=-1)/z.shape[-1]


def channel(d,strength):
    return np.full((d,d),(1.-strength)/d)+strength*np.eye(d)


def control(d):
    # Same deviation norm, with a different orientation.
    z=1./(d-1)
    U=channel(d,0)
    direct=channel(d,z)
    avoid=channel(d,-z)
    exact=channel(d,1)
    pair=np.zeros((d,d))
    pair[0,0]=pair[1,1]=1
    pair[0,2:]=pair[1,2:]=.5
    return np.array([U,direct,avoid,exact,pair])


def tests():
    for d in (3,5,6):
        X=control(d)
        w,z=view(X)
        assert np.allclose(w[...,None,:]@z,0.)
        assert np.allclose(X.sum(axis=1),1.)
        T=target(w,z,1)
        R=target(w,z,-1)
        assert np.allclose(T[1:3],R[2:0:-1])
        assert np.isclose(T[3],(d-1)*R[3])
        assert np.isclose(T[4],R[4])
        x=questions(712178,100,d)
        u,v=view(x)
        assert np.allclose(target(u,v,1),target(u,v,-1))
        # Fixed functions recover the orientation exactly.
        data=batches(np.arange(12),d,128)
        u,v,_=data
        ideal=np.stack([np.max(((-1)**j)*v[j],axis=-1)*u[j]/d for j in range(len(u))])
        for local in (False,True):
            h=ordered(sorted_fit((u,v,ideal),local))
            probe=inverse(h,X)
            if local:
                assert np.allclose(probe[0::2], T) and np.allclose(probe[1::2],R)
            else:
                assert np.allclose(probe,(T+R)/2)


if __name__=='__main__':
    tests()
