"""When an inherited preference communicates what a class should unlearn.

P7-C011, Codex (GPT-6). Models of populations, not real people.
"""
from pathlib import Path
from functools import lru_cache
import numpy as np
from scipy.stats import binom
from numba import njit

N = 100  # users sharing each crew
G = 80  # cohorts, 79 transmission steps
M = 40  # settlements
H = 8   # public rehearsals in each of two districts
EARLY = .08
RATE = .16
P = .2
FEE = .0004
NOISE = .0015  # logistic scale in each reproductive contest
STEPS = 1000
K = np.array([2,4,6,10])
X = np.arange(STEPS+1)/STEPS
ROOT = Path(__file__).resolve().parent


def capacity(r, c, x):
    """Gross benefit at x, own best rate, derivative of social benefit, price net."""
    a = r*x
    gross = RATE/r*(c/N*binom.sf(c-1,N,a)+a*binom.cdf(c-2,N-1,a))
    # Remove the focal person in the expectation, including x=0.
    response = RATE/P*(binom.cdf(c-1,N-1,a) +
                         np.divide(c*binom.sf(c,N,a), N*a,
                                   out=np.zeros_like(gross), where=a>0))
    marginal = RATE*binom.cdf(c-1,N-1,a)
    net = gross-P*x*x/2
    return gross,response,marginal,net


@lru_cache(None)
def law(r):
    demand = np.arange(N+1)
    cdf=binom.cdf(demand[None,:],N,r*X[:,None])
    # Fraction served on a hypothetical application by one uniformly sampled owner.
    sample=[]
    for c in K:
        t=np.minimum(1.,c/np.maximum(1,demand))
        sample.append(RATE/P*(demand*t+(N-demand)*np.minimum(1.,c/(demand+1)))/N)
    gross,response,margin,net=np.stack([capacity(r,c,X) for c in K],axis=1)
    assert np.max(abs(gross-P*X*response))<1.e-12
    pmf=np.diff(cdf,axis=1,prepend=0.)
    assert np.max(abs(pmf@np.array(sample).T-response.T))<1.e-12
    return cdf,np.array(sample),net,response


def noise(key):
    rng=np.random.default_rng([211491,key])
    init=rng.integers(0,STEPS+1,M)
    gates=rng.integers(0,2,M)
    u=rng.random((G,M,2,H))
    left=rng.integers(0,M,(G,M))
    right=(left+rng.integers(1,M,(G,M)))%M
    coin=rng.logistic(size=(G,M))*NOISE
    dz=np.rint(rng.standard_normal((G,M))*32).astype(np.int64)
    flip=rng.random((G,M))<.025
    return init,gates,u,left,right,coin,dz,flip


@njit
def train(cdf,signal,net,resp,init,initial,u,left,right,coin,dz,flip,regime,permission,
          active,readback,blind):
    # regime 0,1,2 for static 4, static 6 and a pair with 2 and 10 slots.
    # permission 0,1,2 for locked, open and heritable right.
    # readback 1 takes the adult price from a district picked by slot parity.
    # blind 1 gives exact unilateral response, 2 uses the other capacity.
    genes=init.copy()
    gates=initial.copy()
    path=np.zeros((G,M,12))
    for t in range(G):
        for i in range(M):
            g=genes[i]
            gate=gates[i] if permission==2 else permission
            x=g/STEPS
            a=path[t,i]
            a[0]=x
            a[1]=gate
            for district in range(2):
                k=regime+1 if regime<2 else 3*district
                lab=3-k if blind==2 and regime==2 else k
                v=0.
                if blind==1:
                    v=resp[k,g]
                else:
                    for z in range(H):
                        d=np.searchsorted(cdf[g],u[t,i,district,z])
                        v+=signal[lab,d]/H
                z=int(np.rint(STEPS*v))
                direct=z/STEPS
                gain=P/2*((v-x)**2-(v-direct)**2)*(1-EARLY)
                pay=1 if gate and gain>FEE else 0
                new=z if pay else g
                y=new/STEPS
                netgain=EARLY*net[k,g]+(1-EARLY)*net[k,new]-FEE*pay
                a[2]+=netgain/2
                a[3+district]=y
                a[5+district]=pay
                a[7]+=(netgain-net[k,g])/2
                # Hold the realized other offices' *new* schedules fixed.
                w=resp[k,new]
                private=P/2*((w-x)**2-(w-y)**2)*(1-EARLY)-pay*FEE
                a[8+district]=private
                a[10+district]=v
        if t==G-1:
            break
        fresh=genes.copy()
        next_gate=gates.copy()
        for i in range(M):
            if active:
                j,k=left[t,i],right[t,i]
                a=j if path[t,j,2]+coin[t,i]>=path[t,k,2] else k
            else:
                a=i
            child=genes[a]
            if readback:
                child=int(np.rint(path[t,a,3+(i%2)]*STEPS))
            fresh[i]=abs((child+dz[t,i]+STEPS)%(2*STEPS)-STEPS)
            next_gate[i]=(gates[a]+flip[t,i])%2
        genes=fresh
        gates=next_gate
    return path


def go(data,r,regime=0,permission=1,active=True,readback=0,blind=0):
    return train(*law(r),*data,regime,permission,active,readback,blind)


def short(path):
    return path[-10:,:,:].mean((0,1))


if __name__=="__main__":
    for k in range(2):
        data=noise(k)
        for regime in range(3):
            for permit in range(3):
                print(k,regime,permit,short(go(data,.16,regime,permit)).round(4))
