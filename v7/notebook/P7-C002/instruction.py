"""Minimum decision loss with k thresholds and arbitrary assignment, uniform actual prices."""
import numpy as np
from numba import njit


@njit
def quantize(x,limit):
    # Unweighted finite support, keeping repetitions. Return all optima from 1 to limit.
    n = len(x)
    order = np.argsort(x)
    z = x[order]
    s1 = np.zeros(n+1)
    s2 = np.zeros(n+1)
    for i in range(n):
        s1[i+1] = s1[i]+z[i]
        s2[i+1] = s2[i]+z[i]**2
    opt = np.full((limit+1,n+1),np.inf)
    prev = np.zeros((limit+1,n+1),np.int64)
    opt[0,0] = 0.
    for k in range(1,limit+1):
        for j in range(k,n+1):
            for i in range(k-1,j):
                c = opt[k-1,i]+(s2[j]-s2[i])-(s1[j]-s1[i])**2/(j-i)
                if c < opt[k,j]:
                    opt[k,j] = c
                    prev[k,j] = i
    programs = np.ones((limit,n))*np.nan
    for k in range(1,limit+1):
        r,j = min(n,k),n
        while r:
            i = prev[r,j]
            avg = (s1[j]-s1[i])/(j-i)
            for t in range(i,j):
                programs[k-1,order[t]] = avg
            j = i
            r -= 1
        assert abs(np.sum((x-programs[k-1])**2)-opt[min(k,n),n])<1e-8
    return programs


def pack(x,k=8):
    shape = x.shape
    groups = x.reshape(-1,shape[-1])
    ans = np.stack([quantize(u,k) for u in groups])
    return ans.reshape(*shape[:-1],k,shape[-1])


def loss(x,program):
    return .5*np.mean((x[...,None,:]-program)**2,axis=-1)


def thresholds(c,width,seeds,*,read="scores"):
    """Two fully trained evaluators. Predicted marginal returns on each historical test date."""
    from tutors import train, moving
    from tutor_market import private_read, private_days
    seeds = list(seeds)
    z = train(c,width,seeds)
    h = z["score" if read=="scores" else "hidden"]
    idx,_ = private_days(c,seeds)
    readout = private_read(c,h,idx)
    f = np.stack([readout[:,i,:,j] for i,j in enumerate([0,2])],1)
    x = f+np.broadcast_to(c.base.T[None],f.shape)
    # Read the outputs on the entire test block without updating.
    return x[:,:,c.b:].clip(0.,1.)
